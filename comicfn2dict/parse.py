"""Parse comic book archive names using the simple 'parse' parser."""

from __future__ import annotations

import re
from calendar import month_abbr
from pathlib import Path
from pprint import pformat
from sys import maxsize
from typing import TYPE_CHECKING

from comicfn2dict.log import print_log_header
from comicfn2dict.regex import (
    ACRONYM_TRAIL_DOT_RE,
    ALPHA_MONTH_RANGE_RE,
    BOOK_VOLUME_RE,
    BY_AUTHOR_RE,
    DASH_SEPARATOR_RE,
    DAY_FIRST_DATE_RE,
    DOT_SEPARATOR_RE,
    HAS_SEPARATOR_RE,
    ISSUE_BEFORE_DASH_RE,
    ISSUE_BEGIN_RE,
    ISSUE_END_RE,
    ISSUE_KEYWORD_RE,
    ISSUE_LETTER_RE,
    ISSUE_NUMBER_BARE_COUNT_RE,
    ISSUE_NUMBER_RE,
    ISSUE_WITH_BARE_COUNT_RE,
    ISSUE_WITH_COUNT_RE,
    LETTER_DOT_RE,
    MONTH_FIRST_DATE_RE,
    MONTH_ONLY_DATE_RE,
    ORIGINAL_FORMAT_NAKED_RE,
    ORIGINAL_FORMAT_RE,
    ORIGINAL_FORMAT_SCAN_INFO_ADJACENT_RE,
    ORIGINAL_FORMAT_SCAN_INFO_RE,
    ORIGINAL_FORMAT_SCAN_INFO_SEPARATE_RE,
    PART_NUMBER_END_RE,
    PUBLISHER_AMBIGUOUS_PAREN_RE,
    PUBLISHER_AMBIGUOUS_RE,
    PUBLISHER_AMBIGUOUS_TOKEN_RE,
    PUBLISHER_UNAMBIGUOUS_PAREN_RE,
    PUBLISHER_UNAMBIGUOUS_RE,
    PUBLISHER_UNAMBIGUOUS_TOKEN_RE,
    REGEX_SUBS,
    REMAINDER_PAREN_GROUPS_RE,
    REMAINING_GROUP_RE,
    SCAN_INFO_SECONDARY_RE,
    TITLE_PAREN_RE,
    TOKEN_DELIMITER,
    VOLUME_BARE_COUNT_RE,
    VOLUME_RE,
    VOLUME_WITH_COUNT_RE,
    WORD_NUMBER_TO_DIGIT,
    WRITTEN_REMAINDERS_RE,
    YEAR_AFTER_NUMBER_RE,
    YEAR_END_RE,
    YEAR_FIRST_DATE_RE,
    YEAR_MONTH_DATE_RE,
    YEAR_TOKEN_RE,
)
from comicfn2dict.tracked import TrackedText

if TYPE_CHECKING:
    from re import Match, Pattern

_DATE_KEYS: frozenset[str] = frozenset({"year", "month", "day"})
_REMAINING_GROUP_KEYS = ("series", "title")
_HYPHEN_RE = re.compile("-")


def _outer_parens_enclose_all(value: str) -> bool:
    """Whether value is one paren group: value[0]'s match is the final char."""
    if not value.startswith("(") or not value.endswith(")"):
        return False
    depth = 0
    for index, char in enumerate(value):
        if char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
            if depth == 0:
                return index == len(value) - 1
    return False


def _collapse_wrapping_parens(value: str) -> str:
    """
    Drop a redundant outer paren layer wrapping an already-parenthesized group.

    The '[' -> '(' and ']' -> ')' normalization in _clean_dividers rewrites a
    bracketed group that itself wraps a paren group ('[(5 covers)]') into a
    doubled '((5 covers))'. Strip the duplicate outer layer so the remainder
    serializes back to '[(5 covers)]' instead of '[((5 covers))]'. A genuine
    single group like '(4 covers)' has non-paren content and is left untouched.
    """
    while _outer_parens_enclose_all(value):
        inner = value[1:-1]
        if not (inner.startswith("(") and inner.endswith(")")):
            break
        value = inner
    return value


def _dot_separator_to_space(match: Match) -> str:
    """Turn a separator dot into a space and keep a decimal number whole."""
    return " " if match.group("dot") else match.group()


class ComicFilenameParser:
    """Parse a filename metadata into a dict."""

    def path_index(self, key: str, default: int = -1) -> int:
        """Where the key's value starts in the path, recorded when it matched."""
        return self._path_indexes.get(key, default)

    @property
    def _unparsed_path(self) -> str:
        """The text no pass has taken yet. Rewrite it through self._unparsed."""
        return self._unparsed.text

    def _move_path_index(self, old_key: str, new_key: str) -> None:
        """Follow a value that moves from one key to another."""
        if (index := self._path_indexes.pop(old_key, None)) is not None:
            self._path_indexes[new_key] = index

    def _log(self, label: str) -> None:
        if not self._debug:
            return
        print_log_header(label)
        combined = {}
        for key in self.metadata:
            combined[key] = (self.metadata.get(key), self.path_index(key))
        print("  " + self._unparsed_path)  # noqa: T201
        print("  " + pformat(combined))  # noqa: T201

    def _parse_ext(self) -> None:
        """Pop the extension from the pathname."""
        path = Path(self._unparsed_path)
        suffix = path.suffix
        if not suffix:
            return

        ext = suffix.lstrip(".")
        if not ext:
            # Python 3.14+ gives "Name." the suffix ".", which is no extension.
            return
        self.metadata["ext"] = ext
        self._unparsed = self._unparsed[: -len(suffix)]
        self._path_indexes["ext"] = self._unparsed.origin(len(self._unparsed.text)) + 1

    def _parse_written_remainders(self) -> None:
        """
        Pop the remainders group that dict2comicfn writes and keep it whole.

        This runs before _clean_dividers turns brackets into parens, so the
        group reads back exactly as it was written instead of as a title.
        """
        if match := WRITTEN_REMAINDERS_RE.search(self._unparsed_path):
            self._written_remainders = (match.group("remainders"),)
            self._unparsed = self._unparsed[: match.start()]
        self._log("After written remainders")

    def _clean_dividers(self) -> None:
        """Replace non space dividers and clean extra spaces out of string."""
        data = self._unparsed
        if not HAS_SEPARATOR_RE.search(data.text):
            data = data.sub(DOT_SEPARATOR_RE, _dot_separator_to_space)

        # Simple substitutions
        for regex, pair in REGEX_SUBS.items():
            replacement, count = pair
            data = data.sub(regex, replacement, count=count).strip()
        self._unparsed = data
        self._log("After Clean Path")

    def _parse_items_update_metadata(
        self, matches: Match, exclude: str, *, require_all: bool, first_only: bool
    ) -> bool:
        """Update Metadata."""
        matched_metadata = {}
        for key, value in matches.groupdict().items():
            if value == exclude:
                continue
            if not value:
                if require_all:
                    return False
                continue
            matched_metadata[key] = value
            if first_only:
                break
        if not matched_metadata:
            return False
        self.metadata.update(matched_metadata)
        for key in matched_metadata:
            self._path_indexes[key] = self._unparsed.origin(matches.start(key))
        return True

    def _parse_items_pop_tokens(self, regex: Pattern, *, first_only: bool) -> None:
        """Pop tokens from unparsed path."""
        count = 1 if first_only else 0
        marked = self._unparsed.sub(regex, TOKEN_DELIMITER, count=count)
        tokens = (part.strip() for part in marked.split(TOKEN_DELIMITER))
        self._unparsed = TrackedText.join(
            TOKEN_DELIMITER, (token for token in tokens if token.text)
        )

    def _parse_items(
        self,
        regex: Pattern,
        exclude: str = "",
        *,
        require_all: bool = False,
        first_only: bool = False,
        pop: bool = True,
    ) -> None:
        """Parse a value from the data list into metadata and alter the data list."""
        # Match
        matches = regex.search(self._unparsed_path)
        if not matches:
            return

        if not self._parse_items_update_metadata(
            matches, exclude, require_all=require_all, first_only=first_only
        ):
            return

        if pop:
            self._parse_items_pop_tokens(regex, first_only=first_only)

    def _parse_issue_with_count(self) -> None:
        """Parse an issue with no "#" that has a count."""
        # "v1 (of 3)" and "v1 of 3" are volumes with a count, not issue "v1".
        if (match := VOLUME_RE.search(self._unparsed_path)) and match.group(
            "volume_count"
        ):
            self._parse_items(VOLUME_RE)
        elif VOLUME_BARE_COUNT_RE.search(self._unparsed_path):
            self._parse_items(VOLUME_BARE_COUNT_RE)
        self._parse_items(ISSUE_WITH_COUNT_RE)
        if "issue" not in self.metadata:
            self._parse_items(ISSUE_WITH_BARE_COUNT_RE)

    def _parse_issue(self) -> None:
        """Parse Issue."""
        # "#1 of 12" first: ISSUE_NUMBER_RE takes only a parenthesized count
        # and would leave "of 12" behind.
        self._parse_items(ISSUE_NUMBER_BARE_COUNT_RE)
        if "issue" not in self.metadata:
            self._parse_items(ISSUE_NUMBER_RE)
        if "issue" not in self.metadata:
            self._parse_issue_with_count()
        if "issue" not in self.metadata:
            # Letter-only issues like "#Omega" or "#Alpha" — only fires when
            # no digit-bearing issue regex matched.
            self._parse_items(ISSUE_LETTER_RE)
        if "issue" not in self.metadata:
            # "issue" as an explicit keyword, e.g. Sweet Shop "series-issue-1.pdf".
            # When the entire path is hyphen-delimited (no spaces), also convert
            # the remaining hyphens to spaces so the series name round-trips correctly.
            _all_hyphens = " " not in self._unparsed_path
            self._parse_items(ISSUE_KEYWORD_RE, first_only=True)
            if "issue" in self.metadata and _all_hyphens:
                self._unparsed = self._unparsed.sub(_HYPHEN_RE, " ").strip()
        self._log("After Issue")

    def _parse_volume(self) -> None:
        """Parse Volume."""
        if "volume" not in self.metadata:
            # _parse_issue may already have taken a volume with a count. "v1 of
            # 3" goes first: VOLUME_RE would take "v1" and leave "of 3" behind.
            self._parse_items(VOLUME_BARE_COUNT_RE)
        if "volume" not in self.metadata:
            self._parse_items(VOLUME_RE)
        if "volume" not in self.metadata:
            self._parse_items(VOLUME_WITH_COUNT_RE)
        self._log("After Volume")

    def _alpha_month_to_numeric(self) -> None:
        """Translate alpha_month to numeric month."""
        alpha_month: str = self.metadata.pop("alpha_month", "")  # pyright: ignore[reportAssignmentType], # ty: ignore[invalid-assignment]
        if alpha_month:
            alpha_month = alpha_month.capitalize()
            for index, abbr in enumerate(month_abbr[:]):
                if abbr and alpha_month.startswith(abbr):
                    month = f"{index:02d}"
                    self.metadata["month"] = month
                    self._move_path_index("alpha_month", "month")
                    break

    def _parse_dates(self) -> None:
        """Parse date schemes."""
        # Discard second month of alpha month ranges.
        self._unparsed = self._unparsed.sub(ALPHA_MONTH_RANGE_RE, r"\1")

        # Day first date, before the month first pass takes "Feb 1977)" out of
        # "(26 Feb 1977)" and leaves "(26" behind.
        self._parse_items(DAY_FIRST_DATE_RE)
        self._alpha_month_to_numeric()

        # Month first date
        if "month" not in self.metadata:
            self._parse_items(MONTH_FIRST_DATE_RE)
            self._alpha_month_to_numeric()

        # Year first date
        if _DATE_KEYS - self.metadata.keys():
            self._parse_items(YEAR_FIRST_DATE_RE)
            self._alpha_month_to_numeric()

        # "(2020-12)" and "(Dec)", as dict2comicfn writes a date with no day or
        # no year.
        if "month" not in self.metadata:
            self._parse_items(YEAR_MONTH_DATE_RE)
            self._alpha_month_to_numeric()
        if "month" not in self.metadata:
            self._parse_items(MONTH_ONLY_DATE_RE)
            self._alpha_month_to_numeric()

        if "year" not in self.metadata:
            self._parse_items(YEAR_TOKEN_RE, first_only=True)
            if "volume" in self.metadata:
                return
            # A second year will be the real year.
            # Move the first year to volume
            if volume := self.metadata.get("year", ""):
                volume_index = self.path_index("year")
                self._parse_items(YEAR_TOKEN_RE)
                if self.metadata.get("year", "") != volume:
                    self.metadata["volume"] = volume
                    self._path_indexes["volume"] = volume_index
        self._log("After Date")

    def _parse_format_and_scan_info(self) -> None:
        """Format & Scan Info."""
        # Try adjacent "(format) (scan_info)" pairs first so compound formats
        # like "(digital-mobile) (Empire)" don't get split as
        # format=digital + scan_info=mobile by the combined regex.
        self._parse_items(
            ORIGINAL_FORMAT_SCAN_INFO_ADJACENT_RE,
            require_all=True,
        )
        if "original_format" not in self.metadata:
            self._parse_items(
                ORIGINAL_FORMAT_SCAN_INFO_RE,
                require_all=True,
            )
        if "original_format" not in self.metadata:
            self._parse_items(
                ORIGINAL_FORMAT_SCAN_INFO_SEPARATE_RE,
            )
        if "original_format" not in self.metadata:
            # A known format alone in its parens, with no scan info.
            self._parse_items(ORIGINAL_FORMAT_RE)
        # "c2c", and the scan info in a paren group right after it, if any.
        self._parse_items(SCAN_INFO_SECONDARY_RE)
        if (
            scan_info_secondary := self.metadata.pop("secondary_scan_info", "")
        ) and "scan_info" not in self.metadata:
            self.metadata["scan_info"] = scan_info_secondary
            self._move_path_index("secondary_scan_info", "scan_info")
        self._log("After original_format & scan_info")

    def _parse_paren_publisher(self) -> None:
        """Parse a known publisher alone in parens, before it can read as a title."""
        self._parse_items(PUBLISHER_UNAMBIGUOUS_PAREN_RE, first_only=True)
        if "publisher" not in self.metadata:
            self._parse_items(PUBLISHER_AMBIGUOUS_PAREN_RE, first_only=True)
        self._log("After paren publisher")

    def _parse_paren_subtitle(self) -> None:
        """
        Promote a Title Case paren group to a title (FCBD-style subtitle).

        Only fires when there's a single remaining paren group, to avoid
        misclassifying scan_info releaser groups like "(Shadowcat-Empire)"
        that follow another paren.
        """
        if "title" in self.metadata:
            return
        if self._unparsed_path.count("(") != 1:
            return
        match = TITLE_PAREN_RE.search(self._unparsed_path)
        if not match:
            return
        # A group after the format or scan info isn't a title, as in
        # "(Digital) (Empire) (HD)".
        title_index = self._unparsed.origin(match.start("title"))
        if not self._is_before_format_and_scan_info(title_index):
            return
        self._parse_items(TITLE_PAREN_RE, first_only=True)
        self._log("After paren subtitle")

    def _parse_remainder_paren_groups(self) -> None:
        """Pop the leftover paren groups and keep them as one remainder string."""
        groups = REMAINDER_PAREN_GROUPS_RE.findall(self._unparsed_path)
        if groups:
            self._parse_items_pop_tokens(REMAINDER_PAREN_GROUPS_RE, first_only=False)
            remainders = " ".join(_collapse_wrapping_parens(group) for group in groups)
            self.metadata["remainders"] = (remainders,)
        self._log("After parsing remainder paren and bracket groups")

    def _parse_bare_issue(self, *, year_end_matched: bool) -> None:
        """Parse an issue with no "#". The first pass to find one wins."""
        # A number after a part word at the end is the title's, so one before
        # a dashed title is the issue: "Starling 404 - The Long Night, Part 1".
        if PART_NUMBER_END_RE.search(self._unparsed_path):
            self._parse_items(ISSUE_BEFORE_DASH_RE, first_only=True)
        # A number that ends a run of text.
        if "issue" not in self.metadata and not year_end_matched:
            exclude: str = self.metadata.get("year", "")  # pyright: ignore[reportAssignmentType], # ty: ignore[invalid-assignment]
            self._parse_items(ISSUE_END_RE, exclude=exclude)
        # A number between the series and a dashed title. An issue that ends
        # the name wins, so "Starling 92 - House of Tides 001" keeps 001.
        if "issue" not in self.metadata:
            self._parse_items(ISSUE_BEFORE_DASH_RE, first_only=True)
        # A number that starts a run of text.
        if "issue" not in self.metadata:
            self._parse_items(ISSUE_BEGIN_RE)

    def _parse_ends_of_remaining_tokens(self) -> None:
        # Volume left on the end of string tokens
        if "volume" not in self.metadata:
            self._parse_items(BOOK_VOLUME_RE)
            # BOOK_VOLUME_RE accepts word-number volumes ("Book One"); convert
            # them to digit strings so downstream consumers see "1" not "one".
            volume = self.metadata.get("volume", "")
            if isinstance(volume, str) and (
                digit := WORD_NUMBER_TO_DIGIT.get(volume.lower())
            ):
                self.metadata["volume"] = digit
            self._log("After original_format & scan_info")

        # Years left on the end of string tokens
        year_end_matched = False
        if "year" not in self.metadata:
            self._parse_items(YEAR_AFTER_NUMBER_RE, first_only=True)
        if "year" not in self.metadata:
            self._parse_items(YEAR_END_RE, pop=False)
            year_end_matched = "year" in self.metadata
            self._log("After Year on end of token")

        # Issue left on the ends of string tokens
        if "issue" not in self.metadata:
            self._parse_bare_issue(year_end_matched=year_end_matched)
        self._log("After Issue on ends of tokens")

    def _parse_publisher(self) -> None:
        """Parse Publisher."""
        # Pop publisher tokens so they don't end up as titles, but only if
        # other tokens remain — otherwise the publisher IS the series
        # (e.g. "Marvel #001 (2020).cbz").
        if TOKEN_DELIMITER in self._unparsed_path:
            self._parse_items(PUBLISHER_UNAMBIGUOUS_TOKEN_RE, first_only=True)
            if "publisher" not in self.metadata:
                self._parse_items(PUBLISHER_AMBIGUOUS_TOKEN_RE, first_only=True)
        if "publisher" not in self.metadata:
            self._parse_items(PUBLISHER_UNAMBIGUOUS_RE, pop=False, first_only=True)
        if "publisher" not in self.metadata:
            self._parse_items(PUBLISHER_AMBIGUOUS_RE, pop=False, first_only=True)
        self._log("After publisher")

    def _is_before_format_and_scan_info(self, index: int) -> bool:
        """Whether a position in the path is before the format and scan info."""
        return index < self.path_index("original_format", maxsize) and (
            index < self.path_index("scan_info", maxsize)
        )

    def _grouping_operators_strip(self, value: str) -> str:
        """Strip spaces and parens."""
        value = value.strip()
        value = value.strip("()").strip()
        value = value.strip("-").strip()
        value = value.strip(",").strip()
        value = value.strip("'").strip()
        return value.strip('"').strip()

    def _parse_series_and_title_token(
        self, remaining_key_index: int, tokens: list[TrackedText]
    ) -> str:
        """Parse one series or title token."""
        key = _REMAINING_GROUP_KEYS[remaining_key_index]
        if key in self.metadata:
            return ""
        token = tokens.pop(0)
        match = REMAINING_GROUP_RE.search(token.text)
        if not match:
            return token.text
        value = match.group()
        index = token.origin(match.start())
        if key == "title":
            if not self._is_before_format_and_scan_info(index):
                return token.text

            # Parse titles that are really formats as formats. With a format
            # already read, a second one is a remainder.
            if match := ORIGINAL_FORMAT_NAKED_RE.fullmatch(value):
                if "original_format" in self.metadata:
                    return token.text
                self.metadata["original_format"] = match.group()
                self._path_indexes["original_format"] = index
                return ""

        # Acronyms produce overlapping matches (A.X.E. needs two passes)
        while (new := LETTER_DOT_RE.sub(r"\1 \2", value)) != value:
            value = new
        # Drop trailing acronym dot ("A X E." -> "A X E", "S H I E L D." ->
        # "S H I E L D"). Keeps "Dr.", "Inc.", "vs." since those aren't
        # whitespace-bounded single letters.
        value = ACRONYM_TRAIL_DOT_RE.sub(r"\1\2\3", value)
        # Drop "by Author1 (& Author2)" attribution from series names.
        if key == "series":
            value = BY_AUTHOR_RE.sub("", value)
        value = self._grouping_operators_strip(value)
        if value:
            self.metadata[key] = value
            self._path_indexes[key] = index
        return ""

    def _is_series_subtitle(self, subtitle: TrackedText) -> bool:
        """
        Whether the text after a dash or colon is part of the series name.

        It is when it comes before the issue, as in "Starling - Zone #003": an
        issue's own title follows its number. A format word is still read as
        the format, as in "Starling - Annual #001".
        """
        return subtitle.origin(0) < self.path_index(
            "issue"
        ) and not ORIGINAL_FORMAT_NAKED_RE.fullmatch(subtitle.text.strip())

    def _is_colon_between(self, first: TrackedText, second: TrackedText) -> bool:
        """Whether only a colon separates two runs of text in the name."""
        gap = self.path[first.origin(len(first.text)) : second.origin(0)]
        return gap.strip(" _") == ":"

    def _place_subtitle(self, tokens: list[TrackedText]) -> list[TrackedText]:
        """
        Put a subtitle after a dash or colon in the series or in its own token.

        A colon always splits two tokens, and a subtitle before the issue is
        joined back to the series. A single dash separator in the only
        remaining token splits it into series and title, unless the subtitle
        comes before the issue. That catches the common convention where the
        canonical ":" is replaced with " - " (or "word- ") because filesystems
        disallow ":". It is restricted to the single-token case so multi-dash
        co-headlining like "Aquaman - Green Arrow - Deep Target" stays in the
        series and so a later token already destined for the title isn't
        displaced.
        """
        if len(tokens) > 1:
            if self._is_colon_between(
                tokens[0], tokens[1]
            ) and self._is_series_subtitle(tokens[1]):
                return [TrackedText.join(": ", tokens[:2]), *tokens[2:]]
            return tokens
        matches = list(DASH_SEPARATOR_RE.finditer(tokens[0].text))
        if "title" in self.metadata or len(matches) != 1:
            return tokens
        dash = matches[0]
        parts = [tokens[0][: dash.start()], tokens[0][dash.end() :]]
        return tokens if self._is_series_subtitle(parts[1]) else parts

    def _parse_series_and_title(self) -> None:
        """Assign series and title."""
        if not self._unparsed_path:
            return

        tokens = self._place_subtitle(self._unparsed.split(TOKEN_DELIMITER))

        remaining_key_index = 0
        unused_tokens = []
        while tokens and remaining_key_index < len(_REMAINING_GROUP_KEYS):
            unused_token = self._parse_series_and_title_token(
                remaining_key_index, tokens
            )
            if unused_token:
                unused_tokens.append(unused_token)
            remaining_key_index += 1
        # Tokens past the series and title are remainders.
        unused_tokens.extend(token.text for token in tokens)

        self._unparsed = TrackedText.from_source(" ".join(unused_tokens))
        self._log("After Series & Title")

    def _add_remainders(self) -> None:
        """Add Remainders."""
        remainders = []
        for token in self._unparsed_path.split(TOKEN_DELIMITER):
            remainder = token.strip()
            if remainder:
                remainders.append(remainder)

        # Leftover text, then paren groups, then the written remainders group:
        # the order dict2comicfn writes them in.
        remainders += list(self.metadata.get("remainders", []))
        remainders += list(self._written_remainders)
        if remainders:
            self.metadata["remainders"] = tuple(remainders)

    def parse(self) -> dict[str, str | tuple[str, ...]]:
        """Parse the filename with a hierarchy of regexes."""
        self._log("Init")
        self._parse_ext()
        self._parse_written_remainders()
        self._clean_dividers()
        self._parse_issue()
        self._parse_volume()
        self._parse_dates()
        self._parse_format_and_scan_info()
        self._parse_paren_publisher()
        self._parse_paren_subtitle()
        self._parse_remainder_paren_groups()
        self._parse_ends_of_remaining_tokens()
        self._parse_publisher()
        self._parse_series_and_title()

        # Copy volume into issue if it's all we have.
        if "issue" not in self.metadata and "volume" in self.metadata:
            self.metadata["issue"] = self.metadata["volume"]
            self._path_indexes["issue"] = self.path_index("volume")
            self._log("Using volume for issue.")
        self._log("After issue can be volume")

        self._add_remainders()

        return self.metadata

    def __init__(self, path: str | Path, verbose: int = 0) -> None:
        """Initialize."""
        self._debug: bool = verbose > 0
        # munge path
        if isinstance(path, str):
            path = path.strip()
        p_path = Path(path)
        self.path = str(p_path.name).strip()
        self.metadata: dict[str, str | tuple[str, ...]] = {}
        self._unparsed = TrackedText.from_source(self.path)
        self._path_indexes: dict[str, int] = {}
        self._written_remainders: tuple[str, ...] = ()


def comicfn2dict(
    path: str | Path, verbose: int = 0
) -> dict[str, str | tuple[str, ...]]:
    """Simplfily the API."""
    parser = ComicFilenameParser(path, verbose=verbose)
    return parser.parse()
