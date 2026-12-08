"""Parsing regexes."""

import re
from re import IGNORECASE, Pattern
from types import MappingProxyType

PUBLISHERS_UNAMBIGUOUS: tuple[str, ...] = (
    r"Abrams ComicArts",
    r"BOOM! Studios",
    r"DC(\sComics)?",
    r"Dark Horse Comics",
    r"Drawn & Quarterly",
    r"Dynamite Entertainment",
    r"IDW Publishing",
    r"Icon Comics",
    r"Kodansha",
    r"Oni Press",
    r"Pantheon Books",
    r"SLG Publishing",
    r"SelfMadeHero",
    r"Titan Comics",
)
PUBLISHERS_AMBIGUOUS: tuple[str, ...] = (
    r"(?<!Capt\.\s)(?<!Capt\s)(?<!Captain\s)Marvel",
    r"Heavy Metal",
    r"Epic",
    r"Image",
    r"Mirage",
)

ORIGINAL_FORMAT_PATTERNS: tuple[str, ...] = (
    r"Anthology",
    r"Annual",
    r"Annotation[s]?",
    r"Ashcan",
    r"Box[-\s]Set",
    r"Digital(?:[-\s](?:Chapter|Mobile|Rip))?",
    r"Director[’']?s\sCut",  # noqa: RUF001
    r"FCBD",
    r"Free[-\s]Comic[-\s]Book[-\s]Day",
    r"Giant([-\s]Size(d)?)?",
    r"Graphic[-\s]Novel",
    r"GN",
    r"Hard[-\s]?Cover",
    r"HC",
    r"HD-Upscaled",
    r"Infinity[-\s]Comic",
    r"King[-\s]Size(d)?",
    r"Limited[-\s]Series",
    r"Magazine",
    r"Manga",
    r"Mini[-\s]Series",
    r"Omnibus",
    r"(One|1)[-\s]Shot",
    r"PDF([-\s]Rip)?",
    r"Preview",
    r"Prologue",
    r"Single[-\s]Issue",
    r"Scanlation",
    r"Script",
    r"Sketch",
    r"TPB",
    r"Trade[-\s]Paper[-\s]?Back",
    r"Web([-\s]?(Comic|Rip))?",
)

MONTHS: tuple[str, ...] = (
    r"Jan(uary)?",
    r"Feb(ruary)?",
    r"Mar(ch)?",
    r"Apr(il)?",
    r"May",
    r"Jun(e)?",
    r"Jul(y)?",
    r"Aug(ust)?",
    r"Sep(tember)?",
    r"Oct(ober)?",
    r"Nov(ember)?",
    r"Dec(ember)?",
)

TOKEN_DELIMITER: str = r"/"  # noqa: S105


def re_compile(exp: str, *, parenthify: bool = False) -> Pattern:
    """Compile regex with options."""
    if parenthify:
        exp = r"\(" + exp + r"\)"
    return re.compile(exp, flags=IGNORECASE)


# CLEAN
# The first ":" splits runs, unless it's inside a paren or bracket group, as in
# "(Digital: Empire)", which would leave the delimiter inside the group.
_TOKEN_DIVIDERS_RE = re_compile(r":(?![^(\[]*[)\]])")
_SPACE_EQUIVALENT_RE = re_compile(r"_")
# A name with no space or underscore uses "." as its separator, as scene
# releases do: "Starling.Tales.054.(2018).cbz". There, every dot reads as a
# space but a decimal point: one dot between two numbers, the second of one or
# two digits, as in "500.1". So "404.1987" and "2020.12.31" are split.
HAS_SEPARATOR_RE: Pattern = re_compile(r"[\s_]")
DOT_SEPARATOR_RE: Pattern = re_compile(
    r"(?<!\w)(?<![0-9]\.)[0-9]+\.[0-9]{1,2}(?![0-9]|\.[0-9])|(?P<dot>\.)"
)
_EXTRA_SPACES_RE = re_compile(r"\s\s+")
_LEFT_PAREN_EQUIVALENT_RE = re_compile(r"\[")
_RIGHT_PAREN_EQUIVALENT_RE = re_compile(r"\]")
_DOUBLE_UNDERSCORE_RE = re_compile(r"__(.*)__")
# Open-ended series-year notation "(2022-)" and ranged "(2022-2024)" both
# get normalised to "(2022)" so the dual-year logic in _parse_dates assigns
# the start year as the volume.
_VOLUME_YEAR_RANGE_RE = re_compile(r"\(([12][0-9]{3})-(?:[12][0-9]{3})?\)")
REGEX_SUBS: MappingProxyType[Pattern, tuple[str, int]] = MappingProxyType(
    {
        _DOUBLE_UNDERSCORE_RE: (r"(\1)", 0),
        _TOKEN_DIVIDERS_RE: (TOKEN_DELIMITER, 1),
        _SPACE_EQUIVALENT_RE: (r" ", 0),
        _EXTRA_SPACES_RE: (r" ", 0),
        _LEFT_PAREN_EQUIVALENT_RE: (r"(", 0),
        _RIGHT_PAREN_EQUIVALENT_RE: (r")", 0),
        _VOLUME_YEAR_RANGE_RE: (r"(\1)", 0),
    }
)

### DATES
# Numbers the schema gives a pattern for (year, month, day, volume and the
# counts) use [0-9], not \d, which matches any Unicode digit, such as "٣".
_YEAR_RE_EXP = r"(?P<year>[12][0-9]{3})"
_MONTH_ALPHA_RE_EXP = r"(" + "(?P<alpha_month>" + r"|".join(MONTHS) + r")\.?)"
# Months 1 to 12 and days 1 to 31 only, so "(13-31-2000)" doesn't read a month
# from the middle of "13".
_MONTH_NUMERIC_RE_EXP = r"(?P<month>0?[1-9]|1[0-2])"
_MONTH_RE_EXP = r"(" + _MONTH_ALPHA_RE_EXP + r"|" + _MONTH_NUMERIC_RE_EXP + r")"
_ALPHA_MONTH_RANGE = (
    r"\b"  # noqa: ISC003
    + r"("
    + r"|".join(MONTHS)
    + r")"
    + r"("
    + r"\.?-"
    + r"("
    + r"|".join(MONTHS)
    + r")"
    + r")\b"
)
ALPHA_MONTH_RANGE_RE: Pattern = re_compile(_ALPHA_MONTH_RANGE)

_DAY_RE_EXP = r"(?P<day>(0?[1-9]|[12][0-9]|3[01]))"
_DATE_DELIM = r"[-\s]+"
_MONTH_FIRST_DATE_RE_EXP = (
    r"(\(?\b"
    # Month
    + _MONTH_RE_EXP
    # Day
    + r"("
    + _DATE_DELIM
    + _DAY_RE_EXP
    + r")?"
    # Year
    + r"[,]?"
    + _DATE_DELIM
    + _YEAR_RE_EXP
    + r"\b\)?)"
)
# The optional paren comes before the boundary so "(2020-12-31)" after a space
# takes its "(" with it.
_YEAR_FIRST_DATE_RE_EXP = (
    r"(\(?\b"
    + _YEAR_RE_EXP
    + _DATE_DELIM
    + _MONTH_RE_EXP
    + _DATE_DELIM
    + _DAY_RE_EXP
    + r"\b\)?)"
)
# A year and month with no day reads only alone in parens, as dict2comicfn
# writes it: "(2020-12)". Out of parens, "Justice League 2011 1" is a series
# with a year in its name and an issue, not a date.
_YEAR_MONTH_DATE_RE_EXP = _YEAR_RE_EXP + _DATE_DELIM + _MONTH_RE_EXP
# A month name, with an optional day, alone in parens: "(Dec)" or "(Dec-31)".
# That's what dict2comicfn writes for a month with no year.
_MONTH_ONLY_DATE_RE_EXP = _MONTH_ALPHA_RE_EXP + r"(" + _DATE_DELIM + _DAY_RE_EXP + r")?"
MONTH_ONLY_DATE_RE: Pattern = re_compile(_MONTH_ONLY_DATE_RE_EXP, parenthify=True)

# A day before a month name, alone in parentheses: "(26 Feb 1977)" or
# "(31-Dec-2019)". Out of parentheses, "Starling 12 Jan 2020" is issue 12 and a
# month first date.
_DAY_FIRST_DATE_RE_EXP = (
    _DAY_RE_EXP
    + _DATE_DELIM
    + _MONTH_ALPHA_RE_EXP
    + r"[,]?"
    + _DATE_DELIM
    + _YEAR_RE_EXP
)
DAY_FIRST_DATE_RE: Pattern = re_compile(_DAY_FIRST_DATE_RE_EXP, parenthify=True)

MONTH_FIRST_DATE_RE: Pattern = re_compile(_MONTH_FIRST_DATE_RE_EXP)
YEAR_FIRST_DATE_RE: Pattern = re_compile(_YEAR_FIRST_DATE_RE_EXP)
YEAR_MONTH_DATE_RE: Pattern = re_compile(_YEAR_MONTH_DATE_RE_EXP, parenthify=True)
YEAR_TOKEN_RE: Pattern = re_compile(_YEAR_RE_EXP, parenthify=True)
# The "|$" alternative applies to the whole pattern, not just the delimiter, so
# a year is only taken from the end of a run that another run follows. A
# trailing number on the last run stays an issue, as in "action comics 1024".
# That is deliberate: "(?:\/|$)" would read every such issue as a year.
YEAR_END_RE: Pattern = re_compile(_YEAR_RE_EXP + r"\/|$")
# A bare year right after another bare number, as in "Starling 404 1987": the
# first number is the issue, so the second is the year.
YEAR_AFTER_NUMBER_RE: Pattern = re_compile(
    r"(?<=[0-9]\s)" + _YEAR_RE_EXP + r"(?=[\s/]|$)"
)

# PAREN GROUPS
_OF_PATTERNS = r"|".join(ORIGINAL_FORMAT_PATTERNS)
_ORIGINAL_FORMAT_RE_EXP = r"(?P<original_format>" + _OF_PATTERNS + r")"
# No "/": that's a token delimiter left where an earlier pass popped a field.
_SCAN_INFO_RE_EXP = r"(?P<scan_info>[^()/]*)"
_ORIGINAL_FORMAT_SCAN_INFO_RE_EXP = (
    _ORIGINAL_FORMAT_RE_EXP + r"\s*[\(:-]\s*" + _SCAN_INFO_RE_EXP  # + r")?"
)
# Keep this even though comicfn2dict doesn't use it directly
ORIGINAL_FORMAT_NAKED_RE: Pattern = re_compile(_ORIGINAL_FORMAT_RE_EXP)
ORIGINAL_FORMAT_RE: Pattern = re_compile(_ORIGINAL_FORMAT_RE_EXP, parenthify=True)
ORIGINAL_FORMAT_SCAN_INFO_RE: Pattern = re_compile(
    _ORIGINAL_FORMAT_SCAN_INFO_RE_EXP, parenthify=True
)
ORIGINAL_FORMAT_SCAN_INFO_SEPARATE_RE: Pattern = re_compile(
    r"\(" + _ORIGINAL_FORMAT_RE_EXP + r"\).*\(" + _SCAN_INFO_RE_EXP + r"\)"
)
# Tight variant: format and scan_info in adjacent paren groups separated only
# by whitespace. Tried before the combined-format pattern so compound formats
# like "(digital-mobile) (Empire)" are recognised as format + scan_info
# instead of being split into format=digital, scan_info=mobile.
ORIGINAL_FORMAT_SCAN_INFO_ADJACENT_RE: Pattern = re_compile(
    r"\(" + _ORIGINAL_FORMAT_RE_EXP + r"\)\s+\(" + _SCAN_INFO_RE_EXP + r"\)"
)

# "c2c" takes its own parens with it, so the pop doesn't leave "(/)" behind. A
# paren group right after it is the scan info: "(c2c) (Scanner-DCP)".
SCAN_INFO_SECONDARY_RE: Pattern = re_compile(
    r"\(?\b(?P<secondary_scan_info>c2c)\b\)?(\s*\((?P<scan_info>[^()/]+)\))?"
)

# ISSUE
# The atomic group (?>...) stops the overlapping \w, \d and [.\d] quantifiers
# from retrying every split of a long digit run when what follows the issue
# fails, which is polynomial in the run's length (240 digits took minutes).
# Matches are unchanged: the group's first try is the longest issue, and what
# follows an issue in each regex never matches after a shorter one unless it
# also matches after the longest.
_ISSUE_RE_EXP = r"(?P<issue>(?>-?\w*(½|\d+)[\.\d+]*\w*))"
_ISSUE_COUNT_RE_EXP = r"\(of\s*(?P<issue_count>[0-9]+)\)"
ISSUE_NUMBER_RE: Pattern = re_compile(
    r"(\(?#" + _ISSUE_RE_EXP + r"\)?)" + r"(\W*" + _ISSUE_COUNT_RE_EXP + r")?"
)
ISSUE_WITH_COUNT_RE: Pattern = re_compile(
    r"(\(?" + _ISSUE_RE_EXP + r"\)?" + r"\W*" + _ISSUE_COUNT_RE_EXP + r")"
)
# A count with no parentheses, as in "Starling 01 of 12". These patterns run
# only when the parenthesized "(of 12)" forms don't match. A count of four
# digits would be a year, and a number after a part or book word stays where
# the other passes put it. Parens around the whole count, as in "(1 of 3)", and
# the word "issue" before it go with the match, so neither is left behind.
_BARE_COUNT_RE_EXP = r"\s+of\s+(?P<{}>[0-9]{{1,3}})\b"
_NOT_PART_OR_BOOK = r"(?<!\bpart )(?<!\bpt )(?<!\bpt\. )(?<!\bbook )"
ISSUE_NUMBER_BARE_COUNT_RE: Pattern = re_compile(
    r"(\(?#"
    + _ISSUE_RE_EXP
    + r"\)?"
    + _BARE_COUNT_RE_EXP.format("issue_count")
    + r"\)?)"
)
ISSUE_WITH_BARE_COUNT_RE: Pattern = re_compile(
    r"(\(?(?:\bissue\s+)?"
    + _NOT_PART_OR_BOOK
    + r"(?<![\w.])"
    + _ISSUE_RE_EXP
    + _BARE_COUNT_RE_EXP.format("issue_count")
    + r"\)?)"
)
ISSUE_END_RE: Pattern = re_compile(r"([\/\s]\(?" + _ISSUE_RE_EXP + r"\)?(\/|$))")
ISSUE_BEGIN_RE: Pattern = re_compile(r"((^|\/)\(?" + _ISSUE_RE_EXP + r"\)?[\/|\s])")
# A bare issue right before a " - " title separator, as in
# "Starling Tales 054 - The Long Night". The separator goes with the match, so the
# series and the title become their own tokens.
# A four digit number that could be a year is passed over, so it stays in the
# series in "Free Comic Day 2019 - Starling Tales".
ISSUE_BEFORE_DASH_RE: Pattern = re_compile(
    r"(\s\(?(?![12][0-9]{3}\)?\s)" + _ISSUE_RE_EXP + r"\)?\s+-\s+)"
)
# A number that ends the name after a part word belongs to the title, as in
# "Starling 404 - The Long Night, Part 1".
PART_NUMBER_END_RE: Pattern = re_compile(
    r"\b(?:part|pt\.?)\s*[0-9]+(?:\s+of\s+[0-9]+)?(?=\/|$)"
)
# Letter-only issue tokens explicitly marked with '#' (e.g. "#Omega",
# "#Alpha"). The '#' prefix is required so we don't grab series words.
ISSUE_LETTER_RE: Pattern = re_compile(r"\(?#(?P<issue>[A-Za-z]+)\)?")
# "issue" as an explicit word/hyphen-delimited keyword, e.g. "series-issue-1.pdf"
# or "Series Name Issue 12". The leading [-\s] is consumed to avoid leaving an
# orphan separator in the token.
ISSUE_KEYWORD_RE: Pattern = re_compile(r"[-\s]issue[-\s]+(?P<issue>\d+(?:\.\d+)?)")

# Volume
_VOLUME_COUNT_RE_EXP = r"\(of\s*(?P<volume_count>[0-9]+)\)"
_VOLUME_RE_EXP = (
    r"((?:v(?:ol(?:ume)?)?\.?)\s*(?P<volume>[0-9]+)(\W*"
    + _VOLUME_COUNT_RE_EXP
    + r")?"
    + r")"
)
VOLUME_RE: Pattern = re_compile(_VOLUME_RE_EXP)
VOLUME_BARE_COUNT_RE: Pattern = re_compile(
    r"(\b(?:v(?:ol(?:ume)?)?\.?)\s*(?P<volume>[0-9]+)"
    + _BARE_COUNT_RE_EXP.format("volume_count")
    + r")"
)
VOLUME_WITH_COUNT_RE: Pattern = re_compile(
    r"(\(?" + r"(?P<volume>[0-9]+)" + r"\)?" + r"\W*" + _VOLUME_COUNT_RE_EXP + r")"
)
# Word-number volumes: "Book One" through "Book Twenty". The match for
# the volume captures the word; ComicFilenameParser._normalize_volume
# converts it to a digit string after parsing.
WORD_NUMBERS: tuple[str, ...] = (
    "one",
    "two",
    "three",
    "four",
    "five",
    "six",
    "seven",
    "eight",
    "nine",
    "ten",
    "eleven",
    "twelve",
    "thirteen",
    "fourteen",
    "fifteen",
    "sixteen",
    "seventeen",
    "eighteen",
    "nineteen",
    "twenty",
)
WORD_NUMBER_TO_DIGIT: MappingProxyType[str, str] = MappingProxyType(
    {word: str(index + 1) for index, word in enumerate(WORD_NUMBERS)}
)
BOOK_VOLUME_RE: Pattern = re_compile(
    r"(?P<title>book\s*(?P<volume>[0-9]+|" + r"|".join(WORD_NUMBERS) + r"))\b"
)

# Publisher
_PUBLISHER_UNAMBIGUOUS_RE_EXP = (
    r"(\b(?P<publisher>" + r"|".join(PUBLISHERS_UNAMBIGUOUS) + r")\b)"
)
_PUBLISHER_AMBIGUOUS_RE_EXP = (
    r"(\b(?P<publisher>" + r"|".join(PUBLISHERS_AMBIGUOUS) + r")\b)"
)
PUBLISHER_UNAMBIGUOUS_TOKEN_RE: Pattern = re_compile(
    r"(^|\/)" + _PUBLISHER_UNAMBIGUOUS_RE_EXP + r"($|\/)"
)
PUBLISHER_AMBIGUOUS_TOKEN_RE: Pattern = re_compile(
    r"(^|\/)" + _PUBLISHER_AMBIGUOUS_RE_EXP + r"($|\/)"
)
PUBLISHER_UNAMBIGUOUS_RE: Pattern = re_compile(_PUBLISHER_UNAMBIGUOUS_RE_EXP)
PUBLISHER_UNAMBIGUOUS_PAREN_RE: Pattern = re_compile(
    _PUBLISHER_UNAMBIGUOUS_RE_EXP, parenthify=True
)
PUBLISHER_AMBIGUOUS_PAREN_RE: Pattern = re_compile(
    _PUBLISHER_AMBIGUOUS_RE_EXP, parenthify=True
)
PUBLISHER_AMBIGUOUS_RE = re_compile(_PUBLISHER_AMBIGUOUS_RE_EXP)

# LONG STRINGS
# A run of text, less a leading "(" and a trailing ")". A run of one character
# is a letter or digit: "S #001" has the series "S", but the "&" in
# "#001 (2020) &" is a remainder.
REMAINING_GROUP_RE: Pattern = re_compile(r"^(?:[^\(].*[^\)]|\w)")
# Replace dots between letters with spaces ("Avengers.Hulk" -> "Avengers Hulk",
# "A.X.E." -> "A X E.") without disturbing dots adjacent to spaces or digits
# ("vs. Marvel" stays put, "0.0.1" stays put). Applied iteratively because
# acronyms have overlapping matches: A.X.E -> A X.E -> A X E.
LETTER_DOT_RE: Pattern = re_compile(r"([a-zA-Z])\.([a-zA-Z])")
# After LETTER_DOT_RE flattens an acronym, a trailing dot remains on the last
# letter ("S.H.I.E.L.D." -> "S H I E L D."). Strip dots that follow a single
# letter that's at the start of the value or preceded by whitespace, when the
# dot is followed by whitespace or end-of-string. Multi-letter abbreviations
# like "Dr.", "Inc.", or "vs." are not preceded by a space-bounded single
# letter, so they're left alone.
ACRONYM_TRAIL_DOT_RE: Pattern = re_compile(r"(^|\s)([A-Za-z])\.(\s|$)")

# Strip a trailing "by Author Names" attribution from a series. Requires at
# least three whitespace-delimited tokens after "by" so legitimate names like
# "Step By Bloody Step" (one trailing token), "Werewolf By Night" (one
# trailing token), or "Thor was Raised by Frost Giants" (two trailing tokens)
# stay intact. Three-token trails cover the common comic-credits forms:
# "by First Middle Last", "by Author1 & Author2", "by Author1 and Author2".
BY_AUTHOR_RE: Pattern = re_compile(r"\s+by\s+\S+\s+\S+\s+\S+(?:\s+\S+)*\s*$")

# Either " - " or "word- " is treated as a series/title separator when it
# occurs exactly once in the remaining token. The "word- " variant catches
# filenames where the user typed "Captain America- Reborn" (no space before
# the dash) as a substitute for the canonical "Captain America: Reborn".
# Hyphens inside compound words like "X-Men" don't match because they aren't
# followed by whitespace.
DASH_SEPARATOR_RE: Pattern = re_compile(r"(?:(?<=\w)-\s+|\s+-\s+)(?=\S)")

# One leftover paren group, with one level of nesting for the doubled parens
# that "[(5 covers)]" becomes. Groups are taken one at a time, so the text
# between two of them stays for the series and title. A group can't hold a
# token delimiter, which marks where an earlier pass popped a field, so the
# delimiter never ends up inside a remainder.
REMAINDER_PAREN_GROUPS_RE: Pattern = re_compile(r"\((?:[^/()]|\([^/()]*\))*\)")
# The remainders group as dict2comicfn writes it: in brackets, at the end, with
# no space before it. It matches only that form, so a name with " [5 covers]"
# keeps reading it as a paren group.
WRITTEN_REMAINDERS_RE: Pattern = re_compile(
    r"(?:^|(?<=\S))\[(?P<remainders>[^\[\]]+)\]$"
)
# A leftover paren group whose content is Title Case, alphabetic-only (no
# digits, no commas), used to promote FCBD-style subtitles like
# "Free Comic Book Day 2015 (Avengers)" -> title="Avengers". Only fires when
# it's the sole remaining paren group, which avoids confusing it with
# scan_info releaser groups like "(Shadowcat-Empire)" that follow another
# paren. The (?-i:...) inline group disables IGNORECASE on the leading
# letter so lowercase content like "(repaired)" or "(extras only)" is not
# promoted.
TITLE_PAREN_RE: Pattern = re_compile(
    r"\((?P<title>(?-i:[A-Z])[A-Za-z\s\-']*[A-Za-z])\)\s*$"
)
