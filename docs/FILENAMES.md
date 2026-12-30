# Filename Format

comicfn2dict writes comic filenames in one form and reads them in many. This
page defines the form that `dict2comicfn()` writes as a grammar, then lists the
conventions that `comicfn2dict()` recognises when it reads. The
[Metadata Schema](schema/comicfn2dict.schema.md) defines the dict that both
functions use. The package ships it as
`comicfn2dict/schemas/comicfn2dict.schema.json`.

## Writing filenames

The grammar uses the EBNF notation of the
[XML specification](https://www.w3.org/TR/xml/#sec-notation):

- `Symbol ::= expression` defines a symbol.
- `"text"` is a literal, `#xN` is the character with hex code `N`, and `[0-9]`
  or `[^/]` is a character class or its complement.
- `A?` is optional, `A*` is zero or more, `A+` is one or more, and `A | B` is
  either.
- `/* ... */` is a comment. Here it names the metadata key that a symbol writes.
- `[ wfc: Name ]` names a constraint that the productions can't express. Each is
  defined under [Constraints](#constraints).

```text
[1]  Filename       ::= Basename Extension?
[2]  Basename       ::= Fields? Remainders?
[3]  Fields         ::= Series? (S? Volume (S? VolumeCount)?)?
                        (S? Issue (S? IssueCount)?)? (S? Date)? (S? Title)?
                        (S? Publisher)? (S? OriginalFormat)? (S? ScanInfo)?
                        [ wfc: Field Separation ]
[4]  Series         ::= Text                          /* series */
[5]  Volume         ::= "v" Digit+                    /* volume */
[6]  VolumeCount    ::= Count                         /* volume_count */
[7]  Issue          ::= "#" "-"? Digit Digit Digit Char*
                      | "#" Text                      /* issue */
                        [ wfc: Issue Padding ]
[8]  IssueCount     ::= Count                         /* issue_count */
[9]  Date           ::= "(" DateValue ")"
[10] DateValue      ::= Year ("-" Month ("-" Day)?)?  /* year, month, day */
                      | MonthName ("-" Day)?          /* month, day */
                      | Text                          /* date */
                        [ wfc: Month Range ]
[11] Year           ::= [12] Digit Digit Digit
[12] Month          ::= "0"? [1-9] | "1" [0-2]
[13] Day            ::= "0"? [1-9] | [12] Digit | "3" [01]
[14] MonthName      ::= "Jan" | "Feb" | "Mar" | "Apr" | "May" | "Jun"
                      | "Jul" | "Aug" | "Sep" | "Oct" | "Nov" | "Dec"
[15] Title          ::= Text                          /* title */
[16] Publisher      ::= "(" Text ")"                  /* publisher */
[17] OriginalFormat ::= "(" Text ")"                  /* original_format */
[18] ScanInfo       ::= "(" Text ")"                  /* scan_info */
[19] Remainders     ::= "[" Text (S Text)* "]"        /* remainders */
[20] Extension      ::= "." Text                      /* ext */
[21] Count          ::= "(of " Digit Digit Digit+ ")"
                        [ wfc: Count Padding ]
[22] Text           ::= Char+
[23] Char           ::= [^/#x0]
[24] Digit          ::= [0-9]
[25] S              ::= #x20
```

`Text` is any run of characters a filename can hold. `dict2comicfn()` writes
each value as it is, so keeping `/` out of the values is up to the caller.
`comicfn2dict()` never returns a value that holds one.

The grammar describes what `dict2comicfn()` writes from a dict that matches the
[Metadata Schema](schema/comicfn2dict.schema.md). From one that doesn't, it
writes most values as they are, but leaves out a month that isn't a number from
1 to 12. See [Month Range](#constraints).

Read as a parser, this grammar is ambiguous. `Text` can hold spaces,
parentheses, `#` and `-`, so a filename can split into fields more than one way.
The grammar says how `dict2comicfn()` writes;
[Reading filenames](#reading-filenames) says how `comicfn2dict()` reads.

### Fields

- **Fields** come in a fixed order: series, volume, volume count, issue, issue
  count, date, title, publisher, original format, scan info.
- **VolumeCount** and **IssueCount** are written only after their volume or
  issue. Alone, `(of 3)` would read back as a remainder.
- **Date** is the `date` key when it is set and not empty. Otherwise it's built
  from `year`, `month` and `day`, joined with `-`. A day without a month is left
  out, because it would read back as a month.
- **Remainders** joins the `remainders` strings with spaces, inside one pair of
  square brackets. A single string is written as it is. Several strings read
  back as one.
- **Extension** is the `ext` key, or `cbz` when the key is missing or empty.
  It's left off when `dict2comicfn()` is called with `ext=False`.

### Constraints

**Field Separation:** one space separates adjacent fields, and none comes before
the first. Each field is trimmed of surrounding whitespace. A field whose key is
missing or empty is left out, with its space. `Remainders` and `Extension`
follow the last field with no space.

**Issue Padding:** the issue is padded on the left with zeros until it starts
with three digits. An issue that already does is written as it is: `1` becomes
`#001`, `1.5` becomes `#001.5`, `27AU` becomes `#027AU`, `½` becomes `#000½` and
`1024` stays `#1024`. A sign stays in front of the padding, so `-1` becomes
`#-001`. An issue with no digit and no `½` isn't padded, so `Omega` becomes
`#Omega`.

**Month Range:** a month that isn't a number from 1 to 12 is left out, with its
day, so `13`, `0` and `Dec` write no month. The year is still written. With no
year, a month from 1 to 12 is written as its name, so `12` becomes `Dec` and `1`
becomes `Jan`. A month that follows a year is written as it is, so `6` and `06`
both stay as they are.

**Count Padding:** a count shorter than three digits is padded on the left with
zeros to three, whether it's a string or an int: `"5"`, `"05"` and `5` are all
written `(of 005)`.

### Examples

```python
from comicfn2dict import dict2comicfn

dict2comicfn(
    {
        "series": "Long Series Name",
        "volume": "1",
        "issue": "1",
        "year": "2000",
        "title": "Title",
        "original_format": "TPB",
        "scan_info": "Releaser & Releaser-Releaser",
        "ext": "cbr",
    }
)
# 'Long Series Name v1 #001 (2000) Title (TPB) (Releaser & Releaser-Releaser).cbr'

dict2comicfn({"series": "Series Name", "year": "2000", "month": "12", "day": "31"})
# 'Series Name (2000-12-31).cbz'

dict2comicfn({"series": "Series Name", "month": "12", "day": "31"})
# 'Series Name (Dec-31).cbz'

dict2comicfn(
    {
        "series": "Conan the Barbarian",
        "issue": "001",
        "year": "2025",
        "title": "Scourge of the Serpent",
        "original_format": "Digital",
        "scan_info": "Mephisto-Empire",
        "remainders": ("(5 covers)",),
    }
)
# 'Conan the Barbarian #001 (2025) Scourge of the Serpent (Digital) (Mephisto-Empire)[(5 covers)].cbz'
```

## Reading filenames

`comicfn2dict()` reads far more than the written form. It works in passes. Each
pass is a regular expression that takes the part of the name it recognises, and
the text left at the end becomes the series, title and remainders. A name can
often match these conventions more than one way, and the order of the passes
decides. So the reader has no grammar. These are the conventions it recognises,
with examples from its test cases. Each result lists only the keys that the
example is about.

### Separators

The last suffix is the extension, unless it's a lone `.`. `_` reads as a space,
and runs of spaces collapse to one. `[` and `]` read as `(` and `)`, except in
the remainders group that `dict2comicfn()` writes (see
[Remainders](#remainders)), and `__text__` reads as `(text)`. The first `:`
outside a parenthesized or bracketed group splits the name into separate runs of
text, so `(Digital: Empire)` stays one group. A subtitle after it may still be
part of the series (see [Series and title](#series-and-title)).

A name with no space and no `_` uses `.` as its separator, so each `.` reads as
a space. A decimal number stays whole: one dot between two numbers, the second
of one or two digits, as in `500.1`. The dots in `404.1987` and `2020.12.31` are
separators. A suffix issue such as `019.HU` can't be told from two words, so in
such a name it isn't read as an issue. A name that has a space or `_` keeps its
dots.

| Filename                                                                            | Reads                                                                       |
| ----------------------------------------------------------------------------------- | --------------------------------------------------------------------------- |
| `Batman_-_Superman_#020_(2021).cbr`                                                 | `series: Batman - Superman`, `ext: cbr`                                     |
| `Monster_Island_v1_#2__repaired__c2c.cbz`                                           | `series: Monster Island`, `remainders: ("(repaired)",)`                     |
| `Cory Doctorow's Futuristic Tales of the Here and Now: Anda's Game #001 (2007).cbz` | `series: Cory Doctorow's Futuristic Tales of the Here and Now: Anda's Game` |
| `Series Name.`                                                                      | `series: Series Name.`                                                      |
| `Starling.Tales.054.-.The.Long.Night.(2018).(Digital).(Zone-Empire).cbz`            | `series: Starling Tales`, `issue: 054`, `title: The Long Night`             |
| `Starling.500.1.(2018).cbz`                                                         | `series: Starling`, `issue: 500.1`                                          |
| `Starling.Tales.054 (2018).cbz`                                                     | `series: Starling Tales.054`                                                |

### Issue

The issue is a number after `#`, which may carry a decimal, a fraction, a sign
or a suffix. A `#` before letters gives a letter issue. Without a `#`, the issue
is the first of these to match: a number before `(of N)`, a number after the
word `issue`, a number that ends a run of text, a number right before a dash
that starts the title, and a number that starts a run of text. That dash has a
space on each side. A number before it is passed over when it could be a year.
When the name ends in `Part N` or `Pt. N`, that number belongs to the title, and
the number before the dash is the issue. A count may also go without
parentheses, as in `#1 of 12` or `01 of 12`, when it has one to three digits and
doesn't follow `Part`, `Pt.` or `Book`.

| Filename                                                                  | Reads                                         |
| ------------------------------------------------------------------------- | --------------------------------------------- |
| `The Walking Dead #002 (2003).cbz`                                        | `issue: 002`                                  |
| `Earth X #½.cbz`                                                          | `issue: ½`                                    |
| `The Sensational Spider-Man v1 #-1 (1997).cbz`                            | `issue: -1`                                   |
| `The Amazing Spider-Man #54.LR.cbz`                                       | `issue: 54.LR`                                |
| `Crimson Saga #Omega (2022).cbz`                                          | `issue: Omega`                                |
| `King of Skittles 01 (of 05) (2020) (digital) (Son of Ultron-Empire).cbr` | `issue: 01`, `issue_count: 05`                |
| `Starling 01 of 12 (1986).cbz`                                            | `issue: 01`, `issue_count: 12`                |
| `radiant-black-issue-1.pdf`                                               | `series: radiant black`, `issue: 1`           |
| `A Fractional Comic 8.54.cbz`                                             | `issue: 8.54`                                 |
| `Starling Tales 054 - The Long Night (2018).cbz`                          | `issue: 054`                                  |
| `100 Starlings 045 - The Long Night (2003).cbz`                           | `series: 100 Starlings`, `issue: 045`         |
| `Starling 404 - The Long Night, Part 1 (1987).cbz`                        | `issue: 404`, `title: The Long Night, Part 1` |

### Volume

The volume follows `v`, `Vol.` or `Volume`, and an `(of N)` or `of N` right
after it is the volume count, so `v1 (of 3)` is a volume even with no issue.
Without a `v`, the volume comes before `(of N)` once the name has an issue, or
is the number in `Book N`, where `N` may be a word from `One` to `Twenty`. When
a name holds two parenthesized years, the first is the volume. A year range such
as `(2022-)` or `(2020-2024)` reads as its first year. With no issue, the volume
is also the issue.

| Filename                                                                  | Reads                                          |
| ------------------------------------------------------------------------- | ---------------------------------------------- |
| `33475 OMAC v3 2.cbr`                                                     | `volume: 3`, `issue: 2`                        |
| `Kartalk Library Edition v01 (1992) (digital) (Son of Ultron-Empire).cbr` | `volume: 01`, `issue: 01`                      |
| `Elephantmen 2259 #008 - Simple Truth 03 (of 06) (2021).cbr`              | `volume: 03`, `volume_count: 06`, `issue: 008` |
| `Series v1 (of 003).cbz`                                                  | `volume: 1`, `volume_count: 003`, `issue: 1`   |
| `Starling v1 of 3 (1986).cbz`                                             | `volume: 1`, `volume_count: 3`, `issue: 1`     |
| `Brick Walker's Beanbag Book One.cbz`                                     | `volume: 1`, `title: Book One`                 |
| `Super Strange Yarns (1957) #92 (1969).cbz`                               | `volume: 1957`, `year: 1969`                   |
| `Cosmic Battles - Hermit (2022-) #001 (2023).cbz`                         | `volume: 2022`, `year: 2023`                   |

### Date

The year is four digits starting with `1` or `2`: in parentheses, in a date, or
ending a run of text when another run follows it. A number that ends the last
run is an issue, not a year, as in `action comics 1024`. When no other year is
found, such a number right after another bare number is the year, and the number
before it is the issue, as in `Starling 404 1987`.

A date reads in these forms, with or without parentheses unless noted:

- Year first, with a day: `YYYY-MM-DD`, as in `2001-02-24` or `(2020-12-31)`.
- A year and month alone in parentheses: `(YYYY-MM)`, as in `(2020-12)`. Out of
  parentheses, `Justice League 2011 1` is a series and an issue.
- Month first, with an optional day: `MM-DD-YYYY` or `Mon DD, YYYY`, as in
  `02-24-2001` or `(January 2022)`.
- Day first, with a month name, alone in parentheses: `(DD Mon YYYY)`, as in
  `(26 Feb 1977)` or `(31-Dec-2019)`. Out of parentheses, `Starling 12 Jan 2020`
  is issue `12` and a month first date.
- A month name alone in parentheses, with an optional day: `(Mon)` or
  `(Mon-DD)`, as in `(Dec)` or `(Dec-31)`.

The parts are separated by `-` or spaces. A month is a number from 1 to 12 or a
name, full or abbreviated, and a day is a number from 1 to 31. A group with any
other number, such as `(13-31-2000)`, isn't a date. Of a month range such as
`Sep-Oct`, only the first month is kept.

| Filename                                                                                                                 | Reads                                                   |
| ------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------- |
| `Night of 1000 Wolves 001 (2013).cbz`                                                                                    | `year: 2013`                                            |
| `Marvel Previews #002 (January 2022).cbr`                                                                                | `year: 2022`, `month: 01`                               |
| `Test Numeric Year #2 2001-02-24.cbz`                                                                                    | `year: 2001`, `month: 02`, `day: 24`                    |
| `Test Month First Date 02-24-2001.cbz`                                                                                   | `year: 2001`, `month: 02`, `day: 24`                    |
| `Series Name #001 (2020-12).cbz`                                                                                         | `year: 2020`, `month: 12`                               |
| `Series Name (2000-3).cbz`                                                                                               | `year: 2000`, `month: 3`                                |
| `Series Name #001 (Dec-31).cbz`                                                                                          | `month: 12`, `day: 31`                                  |
| `Starling Prog 0001 (26 Feb 1977).cbz`                                                                                   | `issue: 0001`, `year: 1977`, `month: 02`, `day: 26`     |
| `Series (13-31-2000).cbz`                                                                                                | `remainders: ("(13-31-2000)",)`                         |
| `Justice League 2011 1 (2011).cbz`                                                                                       | `series: Justice League 2011`, `issue: 1`, `year: 2011` |
| `Series Name 2013.cbz`                                                                                                   | `series: Series Name`, `issue: 2013`                    |
| `Starling 404 1987.cbz`                                                                                                  | `series: Starling`, `issue: 404`, `year: 1987`          |
| `Wonder Woman #49 DC Sep-Oct 1951 digital [downsized, lightened, 4 missing story pages restored] (Shadowcat-Empire).cbz` | `year: 1951`, `month: 09`                               |

### Original format and scan info

An original format is one of a list of known formats, such as `TPB`, `Digital`
or `HC`, in parentheses on its own or with the scan info. The scan info is the
parenthesized group after the format, or the text after a `-` or `:` inside the
format's group, with or without spaces around it: `(Digital-Empire)`,
`(Digital - Empire)` and `(Digital: Empire)` all give `scan_info: Empire`. A
parenthesized group right after `(c2c)` is the scan info. A bare `c2c` is scan
info when there is no other.

| Filename                                                    | Reads                                                |
| ----------------------------------------------------------- | ---------------------------------------------------- |
| `Darkwad 011 (2019) (Digital) (Zone-Empire).cbr`            | `original_format: Digital`, `scan_info: Zone-Empire` |
| `Jeremy John - Not A Title (2017) (digital-Minutement).cbz` | `original_format: digital`, `scan_info: Minutement`  |
| `Marvel Two In One V1 #090  c2c.cbr`                        | `scan_info: c2c`                                     |
| `Batman 001 (2020) (Digital).cbz`                           | `original_format: Digital`                           |
| `Series 001 (2020) (Digital: Empire).cbz`                   | `original_format: Digital`, `scan_info: Empire`      |
| `Series #001 (2020) (Digital - Empire).cbz`                 | `original_format: Digital`, `scan_info: Empire`      |
| `X-Men 001 (1991) (c2c).cbz`                                | `scan_info: c2c`                                     |
| `Amazing Spider-Man 001 (1963) (c2c) (Scanner-DCP).cbr`     | `scan_info: Scanner-DCP`                             |

### Series and title

The series is the first run of text left after the other passes, even one letter
or digit long. The title is the next run, when it comes before the original
format and scan info. A run of one character that is not a letter or digit is a
remainder.

The first colon marks a subtitle, and so does a single dash followed by a space
when only one run is left. A subtitle that comes before the issue is part of the
series, with a dash kept as written and a colon written `: `. After the issue,
or with no issue, the subtitle is the title. A volume alone does not count as
the issue. A format word before the issue, such as `Annual`, is the original
format instead. Two or more such dashes stay in the series. When the issue is
read from before a dash, that dash is the split: the text before the issue is
the series, earlier dashes included, and the text after it is the title.

A lone parenthesized group in Title Case is a title, unless it's a known format
or publisher or it comes after the original format or scan info. A lowercase one
is a remainder. So a lone scan info group with no format before it, such as
`(Empire)` in `Series #001 (2020) (Empire)`, reads as a title: nothing in the
name tells a scanner from a subtitle such as the one in
`Free Comic Book Day 2015 (Avengers)`.

`dict2comicfn()` writes one space between the series and the title, so a title
reads back only when an issue, volume, year or month comes between them. A dict
with only `series: Bardude` and `title: The Last Thing I Remember` is written
`Bardude The Last Thing I Remember.cbz`, which reads as one series.

Dots between letters become spaces, and an acronym loses its trailing dot. A
trailing credit of three or more words after `by` is dropped from the series.

| Filename                                                 | Reads                                                   |
| -------------------------------------------------------- | ------------------------------------------------------- |
| `Long Series Name 001 (2000) Title (TPB) (Releaser).cbz` | `series: Long Series Name`, `title: Title`              |
| `Empire #001 Long Night (2020) (Digital) (Empire).cbz`   | `series: Empire`, `title: Long Night`                   |
| `Starling - Zone v2 #003 (2020-12-31).cbz`               | `series: Starling - Zone`                               |
| `Starling: Zone #002 (2027).cbz`                         | `series: Starling: Zone`                                |
| `Starling #002 - Zone (2027).cbz`                        | `series: Starling`, `title: Zone`                       |
| `Starling - Zone (2027).cbz`                             | `series: Starling`, `title: Zone`                       |
| `Starling - Annual #002 (2027).cbz`                      | `series: Starling`, `original_format: Annual`           |
| `Bardude - The Last Thing I Remember.cbz`                | `series: Bardude`, `title: The Last Thing I Remember`   |
| `Knight Hour- Repealed #001 (2009).cbz`                  | `series: Knight Hour- Repealed`                         |
| `Sea King - Bow Hunter - Deep Object #001 (2021).cbr`    | `series: Sea King - Bow Hunter - Deep Object`           |
| `Sky Pirates - Captain Vale 001 - Part One (2017).cbz`   | `series: Sky Pirates - Captain Vale`, `title: Part One` |
| `Festival Showcase 2001 (Hidden Realm) #001 (2001).cbz`  | `series: Festival Showcase 2001`, `title: Hidden Realm` |
| `Free Comic Book Day - Avengers.Hulk (2021).cbz`         | `series: Free Comic Book Day`, `title: Avengers Hulk`   |
| `Free Comic Book Day 2015 (Avengers).cbz`                | `series: Free Comic Book Day`, `title: Avengers`        |
| `Z.O.O. - Wandering Heroes #001 (2022).cbz`              | `series: Z O O - Wandering Heroes`                      |
| `Avengers By Brian Michael Bendis volume 03 (2013).cbz`  | `series: Avengers`                                      |
| `Watchman By Moonlight #001 (2023).cbz`                  | `series: Watchman By Moonlight`                         |
| `S: T #001.cbz`                                          | `series: S: T`                                          |

### Publisher

A publisher is one of a list of known names, such as `DC`, `Marvel` or `Image`.
A publisher alone in parentheses, or standing as its own run of text beside
other runs, is taken out of the name. Otherwise it stays in the series as well.

| Filename                                                                                                                 | Reads                                          |
| ------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------- |
| `Wonder Woman #49 DC Sep-Oct 1951 digital [downsized, lightened, 4 missing story pages restored] (Shadowcat-Empire).cbz` | `publisher: DC`, `series: Wonder Woman`        |
| `Marvel Previews #002 (January 2022).cbr`                                                                                | `publisher: Marvel`, `series: Marvel Previews` |
| `Mirage #001 (2020).cbz`                                                                                                 | `publisher: Mirage`, `series: Mirage`          |
| `Batman 001 (2020) (DC).cbz`                                                                                             | `publisher: DC`, `series: Batman`              |

### Remainders

Runs of text that no pass took stay together as one remainder: a run that is out
of place for a title, such as one after the scan info, and any runs left once
the series and title are taken. Parenthesized groups that no pass took follow as
another, joined with spaces; they are taken one at a time, so the text between
two of them is still the series or title. Neither holds the `/` that the parser
uses inside to mark where it took a field.

A bracketed group at the very end of the name, right after the last field with
no space before it, is the remainders group that `dict2comicfn()` writes. It
reads back last, as one remainder, exactly as written. Any other bracketed group
reads as a parenthesized one, so ` [5 covers]` gives `(5 covers)`. Since
`dict2comicfn()` writes several remainders as one group, they read back as one
string.

| Filename                                                              | Reads                                                           |
| --------------------------------------------------------------------- | --------------------------------------------------------------- |
| `Jeremy John 003 (2007) (4 covers) (digital) (Minutemen-Faessla).cbz` | `remainders: ("(4 covers)",)`                                   |
| `Quagmire (or how to fix everything) #001 (2023).cbz`                 | `remainders: ("(or how to fix everything)",)`                   |
| `(4 covers) Series Name (repaired) #001 (2020).cbz`                   | `series: Series Name`, `remainders: ("(4 covers) (repaired)",)` |
| `Long Series Name 001 (2000) (TPB-Releaser) Title.cbz`                | `remainders: ("Title",)`                                        |
| `Long Series Name 001 (2000) Title (TPB) (Releaser) Extra.cbz`        | `title: Title`, `remainders: ("Extra",)`                        |
| `Long Series Name 001 (2000) (TPB-Releaser) Out: Of Place.cbz`        | `remainders: ("Out Of Place",)`                                 |
| `Series (4 covers) #001 (2020) (repaired).cbz`                        | `remainders: ("(4 covers) (repaired)",)`                        |
| `Series #001 (2020) [(5 covers)].cbz`                                 | `remainders: ("(5 covers)",)`                                   |
| `Series #001 (2020) (Digital) (Empire) (HD).cbz`                      | `remainders: ("(HD)",)`                                         |
| `Brick Walker's Beanbag Book One: Extra.cbz`                          | `title: Book One`, `remainders: ("Extra",)`                     |
| `Series Name #001 (2020) Title (TPB) (Releaser)[Out Of Place].cbz`    | `title: Title`, `remainders: ("Out Of Place",)`                 |
