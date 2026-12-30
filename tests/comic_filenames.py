"""Test filenames with human parsed correct results."""

from types import MappingProxyType

TEST_COMIC_FIELDS = {
    "series": "Long Series Name",
    "issue": "001",
    "year": "2000",
    "original_format": "TPB",
    "scan_info": "Releaser",
    "title": "Title",
    "ext": "cbz",
}
TEST_COMIC_FIELDS_VOL = {
    "series": "Long Series Name",
    "volume": "1",
    "issue": "001",
    "year": "2000",
    "title": "Title",
    "original_format": "TPB",
    "scan_info": "Releaser",
    "ext": "cbz",
}
TEST_COMIC_VOL_ONLY = {
    "series": "Long Series Name",
    "volume": "1",
    "issue": "1",
    "title": "Title",
    "original_format": "TPB",
    "year": "2000",
    "scan_info": "Releaser & Releaser-Releaser",
    "ext": "cbr",
}

# Tests for 0.1.0
FNS = {
    "Night of 1000 Wolves 001 (2013).cbz": {
        "series": "Night of 1000 Wolves",
        "issue": "001",
        "year": "2013",
        "ext": "cbz",
    },
    "19687 Sandman 53.cbz": {
        "series": "19687 Sandman",
        "issue": "53",
        "ext": "cbz",
    },
    "33475 OMAC v3 2.cbr": {
        "series": "33475 OMAC",
        "volume": "3",
        "issue": "2",
        "ext": "cbr",
    },
    "Long Series Name 001 (2000) Title (TPB) (Releaser).cbz": TEST_COMIC_FIELDS,
    "Long Series Name #001 (2000) Title (TPB) (Releaser).cbz": TEST_COMIC_FIELDS,
    "Long Series Name (2000) 001 Title (TPB) (Releaser).cbz": TEST_COMIC_FIELDS,
    "Long Series Name (2000) #001 Title (TPB) (Releaser).cbz": TEST_COMIC_FIELDS,
    "Ultimate Craziness (2019) (Digital) (Friends-of-Bill).cbr": {
        "series": "Ultimate Craziness",
        "year": "2019",
        "ext": "cbr",
        "original_format": "Digital",
        "scan_info": "Friends-of-Bill",
    },
    "Jimmy Stocks Love Chain (2005) (digital) (The Magicians-Empire).cbr": {
        "series": "Jimmy Stocks Love Chain",
        "year": "2005",
        "ext": "cbr",
        "original_format": "digital",
        "scan_info": "The Magicians-Empire",
    },
    "Arkenstone Vol. 01 - The Smell of Burnt Toast (2020) (digital) (My-brother).cbr": {
        "series": "Arkenstone",
        "volume": "01",
        "issue": "01",
        "year": "2020",
        "ext": "cbr",
        "scan_info": "My-brother",
        "title": "The Smell of Burnt Toast",
        "original_format": "digital",
    },
    "The_Arkenstone_v03_(2002)_(Digital)_(DR_&amp;_Quenya-Elves).cbr": {
        "series": "The Arkenstone",
        "volume": "03",
        "issue": "03",
        "year": "2002",
        "ext": "cbr",
        "scan_info": "DR &amp; Quenya-Elves",
        "original_format": "Digital",
    },
    "Kartalk v01 001 - Fear the Brakes (2004) (digital) (Son of Ultron-EMpire).cbr": {
        "series": "Kartalk",
        "volume": "01",
        "issue": "001",
        "year": "2004",
        "ext": "cbr",
        "original_format": "digital",
        "scan_info": "Son of Ultron-EMpire",
        "title": "Fear the Brakes",
    },
    "Kartalk Library Edition v01 (1992) (digital) (Son of Ultron-Empire).cbr": {
        "series": "Kartalk Library Edition",
        "volume": "01",
        "issue": "01",
        "year": "1992",
        "ext": "cbr",
        "original_format": "digital",
        "scan_info": "Son of Ultron-Empire",
    },
    "Kind of Deadly v02 - Last Bullet (2006) (Digital) (Zone-Empire).cbr": {
        "series": "Kind of Deadly",
        "volume": "02",
        "issue": "02",
        "year": "2006",
        "ext": "cbr",
        "original_format": "Digital",
        "scan_info": "Zone-Empire",
        "title": "Last Bullet",
    },
    # 0.3.0: a single " - " in the series text is now promoted to a
    # series/title separator.
    "Jeremy John - Not A Title (2017) (digital-Minutement).cbz": {
        "series": "Jeremy John",
        "title": "Not A Title",
        "year": "2017",
        "ext": "cbz",
        "original_format": "digital",
        "scan_info": "Minutement",
    },
    "Jeremy John 001 (2006) (digital (Minutemen-Faessla).cbz": {
        "series": "Jeremy John",
        "issue": "001",
        "year": "2006",
        "ext": "cbz",
        "scan_info": "Minutemen-Faessla",
        "original_format": "digital",
    },
    "Jeremy John 003 (2007) (4 covers) (digital) (Minutemen-Faessla).cbz": {
        "series": "Jeremy John",
        "issue": "003",
        "year": "2007",
        "ext": "cbz",
        "scan_info": "Minutemen-Faessla",
        "original_format": "digital",
        "remainders": ("(4 covers)",),
    },
    "Jeremy John v01 - Uninterested! (2007) (Digital) (Asgard-Empire).cbr": {
        "series": "Jeremy John",
        "volume": "01",
        "issue": "01",
        "year": "2007",
        "ext": "cbr",
        "original_format": "Digital",
        "scan_info": "Asgard-Empire",
        "title": "Uninterested!",
    },
    "King of Skittles 01 (of 05) (2020) (digital) (Son of Ultron-Empire).cbr": {
        "series": "King of Skittles",
        "issue": "01",
        "issue_count": "05",
        "year": "2020",
        "ext": "cbr",
        "original_format": "digital",
        "scan_info": "Son of Ultron-Empire",
    },
    "Darkwad 011 (2019) (Digital) (Zone-Empire).cbr": {
        "series": "Darkwad",
        "issue": "011",
        "year": "2019",
        "ext": "cbr",
        "original_format": "Digital",
        "scan_info": "Zone-Empire",
    },
    "Darkwad by Carlos Zemo v01 - Knuckle Fight (2009) (Digital) (Zone-Empire).cbr": {
        "series": "Darkwad by Carlos Zemo",
        "volume": "01",
        "issue": "01",
        "year": "2009",
        "ext": "cbr",
        "title": "Knuckle Fight",
        "original_format": "Digital",
        "scan_info": "Zone-Empire",
    },
    "The Walking Dead #002 (2003).cbz": {
        "series": "The Walking Dead",
        "issue": "002",
        "year": "2003",
        "ext": "cbz",
    },
    "The Walking Dead #3.cbz": {
        "series": "The Walking Dead",
        "issue": "3",
        "ext": "cbz",
    },
    "The Walking Dead 4.cbz": {
        "series": "The Walking Dead",
        "issue": "4",
        "ext": "cbz",
    },
    "A Fractional Comic 1.1.cbz": {
        "series": "A Fractional Comic",
        "issue": "1.1",
        "ext": "cbz",
    },
    "A Fractional Comic 8.54.cbz": {
        "series": "A Fractional Comic",
        "issue": "8.54",
        "ext": "cbz",
    },
    "Earth X #½.cbz": {
        "series": "Earth X",
        "issue": "½",
        "ext": "cbz",
    },
    "Avengers #001½.cbz": {
        "series": "Avengers",
        "issue": "001½",
        "ext": "cbz",
    },
    "The Amazing Spider-Man #78.BEY.cbz": {
        "series": "The Amazing Spider-Man",
        "issue": "78.BEY",
        "ext": "cbz",
    },
    "The Amazing Spider-Man #54.LR.cbz": {
        "series": "The Amazing Spider-Man",
        "issue": "54.LR",
        "ext": "cbz",
    },
    "Wolverine & the X-Men #27AU.cbz": {
        "series": "Wolverine & the X-Men",
        "issue": "27AU",
        "ext": "cbz",
    },
    "Fantastic Four #5AU.cbz": {
        "series": "Fantastic Four",
        "issue": "5AU",
        "ext": "cbz",
    },
}

# Tests for 0.2.0
FNS.update(
    {
        # 0.3.0: a single " - " in the series text is now promoted to a
        # series/title separator (filenames replace ":" with "-" because of
        # filesystem constraints, so this re-aligns with canonical metadata).
        "Bardude - The Last Thing I Remember.cbz": {
            "series": "Bardude",
            "title": "The Last Thing I Remember",
            "ext": "cbz",
        },
        "Drunkguy - The Man Without Fear - 01.cbz": {
            "series": "Drunkguy - The Man Without Fear",
            "issue": "01",
            "ext": "cbz",
        },
        # BIG Change. title after token. more stripping.
        "'Batman - Superman - World's Finest 022 (2024) (Webrip) (The Last Kryptonian-DCP).cbz": {
            "ext": "cbz",
            "issue": "022",
            "original_format": "Webrip",
            "series": "Batman - Superman - World's Finest",
            "scan_info": "The Last Kryptonian-DCP",
            "year": "2024",
        },
        # Issue number starting with a letter requested in https://github.com/comictagger/comictagger/issues/543
        #   word characters now allowed to lead issue numbers only if preceded by a # marker
        "batman #B01 title.cbz": {
            "ext": "cbz",
            "issue": "B01",
            "series": "batman",
            "title": "title",
        },
        "Monster_Island_v1_#2__repaired__c2c.cbz": {
            "ext": "cbz",
            "issue": "2",
            "series": "Monster Island",
            "volume": "1",
            "scan_info": "c2c",
            "remainders": ("(repaired)",),
        },
        # A lone - left between fields is a remainder, not a series or title.
        " X-Men-V1-#067.cbr": {
            "ext": "cbr",
            "issue": "067",
            "series": "X-Men",
            "volume": "1",
            "remainders": ("-",),
        },
        "Aquaman - Green Arrow - Deep Target #01 (of 07) (2021).cbr": {
            "ext": "cbr",
            "issue": "01",
            "series": "Aquaman - Green Arrow - Deep Target",
            "year": "2021",
            "issue_count": "07",
        },
        # CT only separates this into a title if the '-' is attached to the previous word eg 'aquaman- Green Arrow'. @bpepple opened a ticket for this https://github.com/ajslater/comicfn2dict/issues/1 already
        # A single " - " before the issue stays in the series.
        "Batman_-_Superman_#020_(2021).cbr": {
            "ext": "cbr",
            "issue": "020",
            "series": "Batman - Superman",
            "year": "2021",
        },
        # Publishers like to re-print some of their annuals using this format for the year
        "Batman '89 (2021) .cbr": {
            "ext": "cbr",
            "series": "Batman '89",
            "year": "2021",
        },
        # This made the parser in CT much more complicated. It's understandable that this isn't parsed on the first few iterations of this project
        "Star Wars - War of the Bounty Hunters - IG-88 (2021).cbz": {
            "ext": "cbz",
            "series": "Star Wars - War of the Bounty Hunters - IG-88",
            "year": "2021",
        },  # The addition of the '#1' turns this into the same as 'Aquaman - Green Arrow - Deep Target' above
        "Star Wars - War of the Bounty Hunters - IG-88 #1 (2021).cbz": {
            "ext": "cbz",
            "issue": "1",
            "series": "Star Wars - War of the Bounty Hunters - IG-88",
            "year": "2021",
        },
        # 0.3.0: single " - " now promoted to series/title separator.
        "Free Comic Book Day - Avengers.Hulk (2021).cbz": {
            "ext": "cbz",
            "series": "Free Comic Book Day",
            "title": "Avengers Hulk",
            "year": "2021",
        },
        # CT assumes the volume is also the issue number if it can't find an issue number
        # 0.3.0: "by Author" attribution stripped from series (3+ trailing tokens).
        "Avengers By Brian Michael Bendis volume 03 (2013).cbz": {
            "ext": "cbz",
            "issue": "03",
            "series": "Avengers",
            "volume": "03",
            "year": "2013",
        },
        # CT catches the year
        "Marvel Previews #002 (January 2022).cbr": {
            "ext": "cbr",
            "issue": "002",
            "series": "Marvel Previews",
            "publisher": "Marvel",
            "month": "01",
            "year": "2022",
        },
        "Test Numeric Year #2 2001-02-24.cbz": {
            "ext": "cbz",
            "issue": "2",
            "series": "Test Numeric Year",
            "year": "2001",
            "month": "02",
            "day": "24",
        },
        "Test Month First Date 02-24-2001.cbz": {
            "ext": "cbz",
            "series": "Test Month First Date",
            "year": "2001",
            "month": "02",
            "day": "24",
        },
        # CT notices that this is a full date, CT doesn't actually return the month or day though just removes it
        "X-Men, 2021-08-04 (#02).cbz": {
            "ext": "cbz",
            "issue": "02",
            "series": "X-Men",
            "year": "2021",
            "month": "08",
            "day": "04",
        },
        # 4 digit issue number
        #   should this be an issue number if year DONE?.
        "action comics 1024.cbz": {
            "ext": "cbz",
            "issue": "1024",
            "series": "action comics",
        },
        # This is a contrived test case. I've never seen this I just wanted to handle it with my parser
        "Cory Doctorow's Futuristic Tales of the Here and Now #0.0.1 (2007).cbz": {
            "ext": "cbz",
            "issue": "0.0.1",
            "series": "Cory Doctorow's Futuristic Tales of the Here and Now",
            "year": "2007",
        },
        # CT treats ':' the same as '-' but here the ':' is attached to 'Now' which CT sees as a title separation.
        # Here a subtitle before the issue stays in the series.
        "Cory Doctorow's Futuristic Tales of the Here and Now: Anda's Game #001 (2007).cbz": {
            "ext": "cbz",
            "issue": "001",
            "series": "Cory Doctorow's Futuristic Tales of the Here and Now: Anda's Game",
            "year": "2007",
        },
        # If a title ends in a year, it's not an issue (and is a year if no year)
        "Blade Runner Free Comic Book Day 2021 (2021).cbr": {
            "ext": "cbr",
            "series": "Blade Runner Free Comic Book Day 2021",
            "year": "2021",
        },
        # If a year occurs after another year,  and no volume, do volume / year
        "Super Strange Yarns (1957) #92 (1969).cbz": {
            "ext": "cbz",
            "issue": "92",
            "series": "Super Strange Yarns",
            "volume": "1957",
            "year": "1969",
        },
        # CT checks for the following '(of 06)' after the '03' and marks it as the volume
        "Elephantmen 2259 #008 - Simple Truth 03 (of 06) (2021).cbr": {
            "ext": "cbr",
            "issue": "008",
            "series": "Elephantmen 2259",
            "title": "Simple Truth",
            "volume": "03",
            "year": "2021",
            "volume_count": "06",
        },
        # CT treats book like 'v' but also adds it as the title (matches ComicVine for this particular series)
        "Bloodshot Book 03 (2020).cbr": {
            "ext": "cbr",
            "issue": "03",
            "series": "Bloodshot",
            "title": "Book 03",
            "volume": "03",
            "year": "2020",
        },
        # c2c aka "cover to cover" is fairly common and CT moves it to scan_info/remainder
        "Marvel Two In One V1 #090  c2c.cbr": {
            "ext": "cbr",
            "issue": "090",
            "series": "Marvel Two In One",
            "publisher": "Marvel",
            "volume": "1",
            "scan_info": "c2c",
        },
        # CT treats '[]' as equivalent to '()', catches DC as a publisher and 'Sep-Oct 1951' as dates and removes them. CT doesn't catch the digital though so that could be better but I blame whoever made this atrocious filename
        "Wonder Woman #49 DC Sep-Oct 1951 digital [downsized, lightened, 4 missing story pages restored] (Shadowcat-Empire).cbz": {
            "ext": "cbz",
            "issue": "49",
            "series": "Wonder Woman",
            "original_format": "digital",
            "publisher": "DC",
            "year": "1951",
            "month": "09",
            "remainders": (
                "(downsized, lightened, 4 missing story pages restored) (Shadowcat-Empire)",
            ),
        },
        "Captain Science #001 (1950) The Beginning - nothing.cbz": {
            "ext": "cbz",
            "issue": "001",
            "title": "The Beginning - nothing",
            "series": "Captain Science",
            "year": "1950",
        },
        "Captain Science #001-cix-cbi.cbr": {
            "ext": "cbr",
            "issue": "001",
            "series": "Captain Science",
            "title": "cix-cbi",
        },
        (
            "Long Series Name v1 (2000) #001 Title (TPB) (Releaser).cbz"
        ): TEST_COMIC_FIELDS_VOL,
        "Long Series Name 001 (2000) (TPB-Releaser) Title.cbz": {
            "series": "Long Series Name",
            "issue": "001",
            "year": "2000",
            "original_format": "TPB",
            "scan_info": "Releaser",
            "remainders": ("Title",),
            "ext": "cbz",
        },
        (
            "Long Series Name Vol 1 "
            "(2000) (TPB) (Releaser & Releaser-Releaser) Title.cbr"
        ): {
            "series": "Long Series Name",
            "volume": "1",
            "issue": "1",
            "remainders": ("Title",),
            "original_format": "TPB",
            "year": "2000",
            "scan_info": "Releaser & Releaser-Releaser",
            "ext": "cbr",
        },
        "Ex Machina 050 (2 Covers) (2010) (Digital) (Zone-Empire).cbz": {
            "ext": "cbz",
            "issue": "050",
            "original_format": "Digital",
            "scan_info": "Zone-Empire",
            "series": "Ex Machina",
            "year": "2010",
            "remainders": ("(2 Covers)",),
        },
        # A paren group wrapped in brackets must not pick up a redundant second
        # layer of parens from the [ ] -> ( ) normalization: [(5 covers)] should
        # round-trip as [(5 covers)], not [((5 covers))].
        (
            "Conan the Barbarian #001 (2025) Scourge of the Serpent "
            "(Digital) (Mephisto-Empire)[(5 covers)].cbz"
        ): {
            "series": "Conan the Barbarian",
            "issue": "001",
            "year": "2025",
            "title": "Scourge of the Serpent",
            "original_format": "Digital",
            "scan_info": "Mephisto-Empire",
            "remainders": ("(5 covers)",),
            "ext": "cbz",
        },
        "The Sensational Spider-Man v1 #-1 (1997).cbz": {
            "ext": "cbz",
            "volume": "1",
            "year": "1997",
            "series": "The Sensational Spider-Man",
            "issue": "-1",
        },
    }
)

# Tests for 0.2.6 - corpus-derived edge cases. Filenames here are fictional;
# they exercise structural patterns observed in real comic libraries without
# naming any specific real-world series.
FNS.update(
    {
        # Acronyms with dots: spaces between letters, trailing dot stripped.
        # A single " - " before the issue stays in the series.
        "Z.O.O. - Wandering Heroes #001 (2022).cbz": {
            "ext": "cbz",
            "issue": "001",
            "year": "2022",
            "series": "Z O O - Wandering Heroes",
        },
        # "vs." preserved instead of becoming "vs  "
        "Knights Vs. Wizards #001 (2012).cbz": {
            "ext": "cbz",
            "issue": "001",
            "year": "2012",
            "series": "Knights Vs. Wizards",
        },
        # Acronym mid-series with a dash subtitle before the issue.
        "Detective and the F.O.E. - Tales of the Storm #001 (2022).cbz": {
            "ext": "cbz",
            "issue": "001",
            "year": "2022",
            "series": "Detective and the F O E - Tales of the Storm",
        },
        # Standalone publisher token IS the series; don't strip it. (Mirage is
        # in PUBLISHERS_AMBIGUOUS so the publisher detection still fires.)
        "Mirage #001 (2020).cbz": {
            "ext": "cbz",
            "issue": "001",
            "year": "2020",
            "publisher": "Mirage",
            "series": "Mirage",
        },
        # Year-numbered annual: year stays in series, no separate year.
        "Phantom Annual 1995 #001.cbz": {
            "ext": "cbz",
            "issue": "001",
            "series": "Phantom Annual 1995",
        },
        # Issue number begins with # so a 4-digit value is a valid issue
        # even when it equals the year.
        "Birthday Bash #1999 (1999).cbz": {
            "ext": "cbz",
            "issue": "1999",
            "year": "1999",
            "series": "Birthday Bash",
        },
        # Open-ended series-year notation "(2022-)" populates volume start.
        # The single " - " before the issue stays in the series.
        "Cosmic Battles - Hermit (2022-) #001 (2023).cbz": {
            "ext": "cbz",
            "issue": "001",
            "volume": "2022",
            "year": "2023",
            "series": "Cosmic Battles - Hermit",
        },
        # Ranged series years "(2020-2024)" use the start year as volume.
        "Some Series (2020-2024) #001 (2024).cbz": {
            "ext": "cbz",
            "issue": "001",
            "volume": "2020",
            "year": "2024",
            "series": "Some Series",
        },
        # Subtitle in parens before issue is preserved as a remainder.
        "Quagmire (or how to fix everything) #001 (2023).cbz": {
            "ext": "cbz",
            "issue": "001",
            "year": "2023",
            "series": "Quagmire",
            "remainders": ("(or how to fix everything)",),
        },
        # FCBD-style "Series YYYY (Crossover)": Title-Case paren promoted to
        # title when it's the only remaining paren group.
        "Festival Showcase 2001 (Hidden Realm) #001 (2001).cbz": {
            "ext": "cbz",
            "issue": "001",
            "year": "2001",
            "series": "Festival Showcase 2001",
            "title": "Hidden Realm",
        },
        # Multi-word Title-Case paren with hyphens promotes too.
        "Founder Showcase 2003 (Lost Continent) #001 (2003).cbz": {
            "ext": "cbz",
            "issue": "001",
            "year": "2003",
            "series": "Founder Showcase 2003",
            "title": "Lost Continent",
        },
        # Lowercase content in parens stays as remainder (not Title Case).
        "Some Series (extras only) #001 (2024).cbz": {
            "ext": "cbz",
            "issue": "001",
            "year": "2024",
            "series": "Some Series",
            "remainders": ("(extras only)",),
        },
        # Explanatory paren without issue/year stays as remainder.
        "Complete Sentinels (extras only).cbz": {
            "ext": "cbz",
            "series": "Complete Sentinels",
            "remainders": ("(extras only)",),
        },
        # Seven-figure issue numbers (some publishers run anniversary stunts).
        "Phantom #1000000 (1998).cbz": {
            "ext": "cbz",
            "issue": "1000000",
            "year": "1998",
            "series": "Phantom",
        },
        # Dotted issue suffixes (e.g. point-issue numbering: .LR / .MU / .HU).
        "The Astonishing Bat-Knight #050.LR (2020).cbz": {
            "ext": "cbz",
            "issue": "050.LR",
            "year": "2020",
            "series": "The Astonishing Bat-Knight",
        },
        # Lowercase series name.
        "neoworld #001 (2006).cbz": {
            "ext": "cbz",
            "issue": "001",
            "year": "2006",
            "series": "neoworld",
        },
        # Leetspeak / numbers inside series name.
        "n3twrk22 #001 (2023).cbz": {
            "ext": "cbz",
            "issue": "001",
            "year": "2023",
            "series": "n3twrk22",
        },
        # All-numeric series.
        "451 (1999) #001.cbz": {
            "ext": "cbz",
            "issue": "001",
            "year": "1999",
            "series": "451",
        },
        # Apostrophes preserved; the " - " before the issue stays in the series.
        "Demon's Wrath - Crimson Five #002 (2022).cbz": {
            "ext": "cbz",
            "issue": "002",
            "year": "2022",
            "series": "Demon's Wrath - Crimson Five",
        },
        # Page-count or duplicate marker after year stays as remainder.
        "Phantom #080 (2019) (1).cbz": {
            "ext": "cbz",
            "issue": "080",
            "year": "2019",
            "series": "Phantom",
            "remainders": ("(1)",),
        },
        # Ampersand in series.
        "Phantom & the Void #27AU.cbz": {
            "ext": "cbz",
            "issue": "27AU",
            "series": "Phantom & the Void",
        },
        # Plus sign in series.
        "The Pure + The Fallen #001 (2014).cbz": {
            "ext": "cbz",
            "issue": "001",
            "year": "2014",
            "series": "The Pure + The Fallen",
        },
        # Unicode en-dash (U+2013) is preserved and is no separator; the regular
        # " - " before the issue stays in the series.
        "Twilight Crisis - Worlds Without a Hero League – Phantom #001 (2023).cbz": {  # noqa: RUF001
            "ext": "cbz",
            "issue": "001",
            "year": "2023",
            "series": "Twilight Crisis - Worlds Without a Hero League – Phantom",  # noqa: RUF001
        },
        # Ellipsis is preserved; the " - " before the issue stays in the series.
        "Cosmo Town - That Was Then… Special #001 (2022).cbz": {
            "ext": "cbz",
            "issue": "001",
            "year": "2022",
            "series": "Cosmo Town - That Was Then… Special",
        },
        # Symbol-substituted profanity in series.
        "The Lady Who F#&%ed Up Space #001 (2020).cbz": {
            "ext": "cbz",
            "issue": "001",
            "year": "2020",
            "series": "The Lady Who F#&%ed Up Space",
        },
        # A one-character series or title.
        "a.cbz": {
            "ext": "cbz",
            "series": "a",
        },
        "S #001.cbz": {
            "ext": "cbz",
            "issue": "001",
            "series": "S",
        },
        "S: T #001.cbz": {
            "ext": "cbz",
            "issue": "001",
            "series": "S: T",
        },
        # A one-character run that isn't a letter or digit is a remainder.
        "Series Name #001 (2020) &.cbz": {
            "ext": "cbz",
            "issue": "001",
            "year": "2020",
            "series": "Series Name",
            "remainders": ("&",),
        },
        "! #001.cbz": {
            "ext": "cbz",
            "issue": "001",
            "remainders": ("!",),
        },
        # Pure-numeric stem.
        "97.cbz": {
            "ext": "cbz",
            "series": "97",
        },
        # Hyphenated single-word stem (no issue/year).
        "case-test.cbz": {
            "ext": "cbz",
            "series": "case-test",
        },
        # Letter-only issue identifier with explicit '#' marker.
        "Crimson Saga #Omega (2022).cbz": {
            "ext": "cbz",
            "issue": "Omega",
            "year": "2022",
            "series": "Crimson Saga",
        },
        "Realm X #X (2000).cbz": {
            "ext": "cbz",
            "issue": "X",
            "year": "2000",
            "series": "Realm X",
        },
    }
)

# Tests for 0.3.0 - new heuristics for word-number volumes, "by Author"
# attribution stripping, and single-dash title separation.
FNS.update(
    {
        # Word-number volume "Book One" -> volume="1" (digit-normalised),
        # title="Book One", series stripped of the volume token. Issue is
        # backfilled from volume when no issue is detected.
        "Brick Walker's Beanbag Book One.cbz": {
            "ext": "cbz",
            "series": "Brick Walker's Beanbag",
            "title": "Book One",
            "volume": "1",
            "issue": "1",
        },
        # Higher word-number volumes resolve correctly too.
        "Some Anthology Book Twelve (2024).cbz": {
            "ext": "cbz",
            "year": "2024",
            "series": "Some Anthology",
            "title": "Book Twelve",
            "volume": "12",
            "issue": "12",
        },
        # Digit "Book NN" still works alongside the new word-number support.
        "Boundwater Book 03 (2020).cbr": {
            "ext": "cbr",
            "year": "2020",
            "series": "Boundwater",
            "title": "Book 03",
            "volume": "03",
            "issue": "03",
        },
        # "by Author1 & Author2" attribution (3 trailing tokens including the
        # ampersand) is stripped from the series.
        "Quietwater by Lattice & Galway #011.cbz": {
            "ext": "cbz",
            "issue": "011",
            "series": "Quietwater",
        },
        # "By Author1 Middle Last" (3 trailing tokens, capitalised "By") also
        # strips.
        "Champions By Carla Donahue Jones volume 03 (2013).cbz": {
            "ext": "cbz",
            "issue": "03",
            "series": "Champions",
            "volume": "03",
            "year": "2013",
        },
        # "by Author1 and Author2" with the literal "and" connector strips
        # because there are 3 trailing tokens after "by".
        "Fable Tales by Glass and Hammer #001 (2015).cbz": {
            "ext": "cbz",
            "issue": "001",
            "year": "2015",
            "series": "Fable Tales",
        },
        # Two trailing tokens (no connector) is intentionally left alone so
        # legitimate series like "Step By Bloody Step" (single trailing
        # token) and ambiguous "Story by First Last" (two trailing tokens)
        # aren't stripped.
        "Story by First Last #001 (2024).cbz": {
            "ext": "cbz",
            "issue": "001",
            "year": "2024",
            "series": "Story by First Last",
        },
        # Series whose name legitimately contains "by" (as a non-attribution
        # word) with one trailing token is preserved.
        "Watchman By Moonlight #001 (2023).cbz": {
            "ext": "cbz",
            "issue": "001",
            "year": "2023",
            "series": "Watchman By Moonlight",
        },
        # Multi-dash co-headlining stays intact (more than one " - " keeps the
        # whole phrase as the series).
        "Sea King - Bow Hunter - Deep Object #001 (2021).cbr": {
            "ext": "cbr",
            "issue": "001",
            "year": "2021",
            "series": "Sea King - Bow Hunter - Deep Object",
        },
        # Single " - " before the issue: the subtitle is part of the series.
        "Hidden Atlas - The Cartographer #001 (2024).cbz": {
            "ext": "cbz",
            "issue": "001",
            "year": "2024",
            "series": "Hidden Atlas - The Cartographer",
        },
        # "word- " (no space before the dash) is the same separator, so before
        # the issue it stays in the series, as written.
        "Knight Hour- Repealed #001 (2009).cbz": {
            "ext": "cbz",
            "issue": "001",
            "year": "2009",
            "series": "Knight Hour- Repealed",
        },
        # Mixed dash forms: a "word- " plus a separate " - " counts as TWO
        # separators, so the whole phrase stays in the series.
        "Murky Realm- The Roster - Hidden Brigade #001 (2009).cbz": {
            "ext": "cbz",
            "issue": "001",
            "year": "2009",
            "series": "Murky Realm- The Roster - Hidden Brigade",
        },
        # Hyphens inside compound words (no whitespace adjacent) never split.
        "Fox-Hare #001 (2010).cbz": {
            "ext": "cbz",
            "issue": "001",
            "year": "2010",
            "series": "Fox-Hare",
        },
        # Sweet Shop PDF file.
        "radiant-black-issue-1.pdf": {
            "ext": "pdf",
            "issue": "1",
            "series": "radiant black",
        },
        "criminal-issue-1.pdf": {
            "ext": "pdf",
            "issue": "1",
            "series": "criminal",
        },
        # Runs of text left after the series and title are remainders.
        "Long Series Name 001 (2000) Title (TPB) (Releaser) Extra.cbz": {
            **TEST_COMIC_FIELDS,
            "remainders": ("Extra",),
        },
        "Long Series Name 001 (2000) (TPB-Releaser) Out: Of Place.cbz": {
            "series": "Long Series Name",
            "issue": "001",
            "year": "2000",
            "original_format": "TPB",
            "scan_info": "Releaser",
            "remainders": ("Out Of Place",),
            "ext": "cbz",
        },
    }
)

# Tests for 1.1.0 - names dict2comicfn writes, and the review fixes.
FNS.update(
    {
        # "c2c" takes its parens with it, so no "(/)" is left as a remainder,
        # and a group right after it is the scan info.
        "X-Men 001 (1991) (c2c).cbz": {
            "series": "X-Men",
            "issue": "001",
            "year": "1991",
            "scan_info": "c2c",
            "ext": "cbz",
        },
        "Amazing Spider-Man 001 (1963) (c2c) (Scanner-DCP).cbr": {
            "series": "Amazing Spider-Man",
            "issue": "001",
            "year": "1963",
            "scan_info": "Scanner-DCP",
            "ext": "cbr",
        },
        # A ":" inside a group doesn't split runs, and scan info may have a
        # space after its separator.
        "Series 001 (2020) (Digital: Empire).cbz": {
            "series": "Series",
            "issue": "001",
            "year": "2020",
            "original_format": "Digital",
            "scan_info": "Empire",
            "ext": "cbz",
        },
        "Series #001 (2020) (Digital - Empire).cbz": {
            "series": "Series",
            "issue": "001",
            "year": "2020",
            "original_format": "Digital",
            "scan_info": "Empire",
            "ext": "cbz",
        },
        # Leftover paren groups on both sides of popped fields are joined.
        "Series (4 covers) #001 (2020) (repaired).cbz": {
            "series": "Series",
            "issue": "001",
            "year": "2020",
            "remainders": ("(4 covers) (repaired)",),
            "ext": "cbz",
        },
        # Leftover paren groups are taken one at a time, so the text between
        # them is still the series and title.
        "(4 covers) Series Name (repaired) #001 (2020).cbz": {
            "series": "Series Name",
            "issue": "001",
            "year": "2020",
            "remainders": ("(4 covers) (repaired)",),
            "ext": "cbz",
        },
        "Series Name #001 (4 covers) Title (repaired) (2020).cbz": {
            "series": "Series Name",
            "issue": "001",
            "year": "2020",
            "title": "Title",
            "remainders": ("(4 covers) (repaired)",),
            "ext": "cbz",
        },
        # A nested paren group is one remainder.
        "Series Name #001 (2020) (extras (covers only)).cbz": {
            "series": "Series Name",
            "issue": "001",
            "year": "2020",
            "remainders": ("(extras (covers only))",),
            "ext": "cbz",
        },
        # A known format or publisher alone in parens isn't a title.
        "Batman 001 (2020) (Digital).cbz": {
            "series": "Batman",
            "issue": "001",
            "year": "2020",
            "original_format": "Digital",
            "ext": "cbz",
        },
        "Batman 001 (2020) (digital).cbz": {
            "series": "Batman",
            "issue": "001",
            "year": "2020",
            "original_format": "digital",
            "ext": "cbz",
        },
        "Batman 001 (2020) (DC).cbz": {
            "series": "Batman",
            "issue": "001",
            "year": "2020",
            "publisher": "DC",
            "ext": "cbz",
        },
        # The subtitle pass still promotes a Title Case group that isn't one.
        "Free Comic Book Day 2015 (Avengers).cbz": {
            "series": "Free Comic Book Day",
            "issue": "2015",
            "title": "Avengers",
            "ext": "cbz",
        },
        # Months are 1 to 12 and days 1 to 31; anything else isn't a date.
        "Series (13-31-2000).cbz": {
            "series": "Series",
            "remainders": ("(13-31-2000)",),
            "ext": "cbz",
        },
        "Series (0-31-2000).cbz": {
            "series": "Series",
            "remainders": ("(0-31-2000)",),
            "ext": "cbz",
        },
        "Series (2000-13-31).cbz": {
            "series": "Series",
            "remainders": ("(2000-13-31)",),
            "ext": "cbz",
        },
        # A year-first date needs no day.
        "Series Name (2000-3).cbz": {
            "series": "Series Name",
            "year": "2000",
            "month": "3",
            "ext": "cbz",
        },
        # Out of parens, a year and a number are a series with a year in its
        # name and an issue, not a year and a month.
        "Justice League 2011 1 (2011).cbz": {
            "series": "Justice League 2011",
            "issue": "1",
            "year": "2011",
            "ext": "cbz",
        },
        "Batman 2016 12.cbz": {
            "series": "Batman 2016",
            "issue": "12",
            "ext": "cbz",
        },
        # A year-first date after another field takes its "(" with it.
        "Test Numeric Year #002 (2001-02-24).cbz": {
            "series": "Test Numeric Year",
            "issue": "002",
            "year": "2001",
            "month": "02",
            "day": "24",
            "ext": "cbz",
        },
        # A volume with a count is a volume, not issue "v1".
        "Series v1 (of 003).cbz": {
            "series": "Series",
            "volume": "1",
            "volume_count": "003",
            "issue": "1",
            "ext": "cbz",
        },
        # A trailing dot is no extension, on every Python version.
        "Series Name.": {"series": "Series Name."},
        # A trailing four-digit number with no run after it is an issue.
        "Series Name 2013.cbz": {
            "series": "Series Name",
            "issue": "2013",
            "ext": "cbz",
        },
        # A bracket group after a space is a paren group, not the written
        # remainders group.
        "Series #001 (2020) [(5 covers)].cbz": {
            "series": "Series",
            "issue": "001",
            "year": "2020",
            "remainders": ("(5 covers)",),
            "ext": "cbz",
        },
        # A run left after a preset title is a remainder.
        "Brick Walker's Beanbag Book One: Extra.cbz": {
            "series": "Brick Walker's Beanbag",
            "volume": "1",
            "issue": "1",
            "title": "Book One",
            "remainders": ("Extra",),
            "ext": "cbz",
        },
        # Only ASCII digits are numbers where the schema has a [0-9] pattern.
        "Series #1 v٣.cbz": {
            "series": "Series",
            "issue": "1",
            "title": "v٣",
            "ext": "cbz",
        },
        "Series 1 (of ٣).cbz": {
            "series": "Series",
            "issue": "1",
            "remainders": ("(of ٣)",),
            "ext": "cbz",
        },
    }
)

# A bare issue between the series and a " - " title. Fictional names.
FNS.update(
    {
        "Starling Tales 054 - The Long Night (2018).cbz": {
            "series": "Starling Tales",
            "issue": "054",
            "title": "The Long Night",
            "year": "2018",
            "ext": "cbz",
        },
        "Starling Tales 54 - The Long Night.cbz": {
            "series": "Starling Tales",
            "issue": "54",
            "title": "The Long Night",
            "ext": "cbz",
        },
        "Starling Tales 054 - The Long Night (2018) (Digital) (Zone-Empire).cbr": {
            "series": "Starling Tales",
            "issue": "054",
            "title": "The Long Night",
            "year": "2018",
            "original_format": "Digital",
            "scan_info": "Zone-Empire",
            "ext": "cbr",
        },
        # The first dash that follows an issue splits; an earlier one stays in
        # the series.
        "Sky Pirates - Captain Vale 001 - Part One (2017).cbz": {
            "series": "Sky Pirates - Captain Vale",
            "issue": "001",
            "title": "Part One",
            "year": "2017",
            "ext": "cbz",
        },
        # An issue that ends the name still wins over one before the dash.
        "Starling 92 - House of Tides 001 (2022).cbz": {
            "series": "Starling 92 - House of Tides",
            "issue": "001",
            "year": "2022",
            "ext": "cbz",
        },
        # A year-like number before the dash stays in the series.
        "Free Comic Day 2019 - Starling Tales.cbz": {
            "series": "Free Comic Day 2019",
            "title": "Starling Tales",
            "ext": "cbz",
        },
    }
)

# Follow-ups to the bare issue before a " - " title. Fictional names.
FNS.update(
    {
        # A series that starts with a number keeps it: the number before the
        # dash is the issue.
        "100 Starlings 045 - The Long Night (2003).cbz": {
            "series": "100 Starlings",
            "issue": "045",
            "title": "The Long Night",
            "year": "2003",
            "ext": "cbz",
        },
        # A year-like number is passed over for an issue at a later dash.
        "Free Comic Day 2019 - Starling Tales 01 - Start Here.cbz": {
            "series": "Free Comic Day 2019 - Starling Tales",
            "issue": "01",
            "title": "Start Here",
            "ext": "cbz",
        },
        # A number after "Part" or "Pt." that ends the name is the title's.
        "Starling 404 - The Long Night, Part 1 (1987).cbz": {
            "series": "Starling",
            "issue": "404",
            "title": "The Long Night, Part 1",
            "year": "1987",
            "ext": "cbz",
        },
        "Starling 141 - Days of Tides Pt. 1 of 2 (1981) (Digital) (Zone-Empire).cbr": {
            "series": "Starling",
            "issue": "141",
            "title": "Days of Tides Pt. 1 of 2",
            "year": "1981",
            "original_format": "Digital",
            "scan_info": "Zone-Empire",
            "ext": "cbr",
        },
        # With no number before the dash, the part number is still the issue,
        # and the text before it is the series.
        "Starling - The Long Night Part 2 (2020).cbz": {
            "series": "Starling - The Long Night Part",
            "issue": "2",
            "year": "2020",
            "ext": "cbz",
        },
        # "Chapter" is not a part word, so the number that ends the name wins.
        "Starling 03 - Chapter 12.cbz": {
            "series": "Starling 03 - Chapter",
            "issue": "12",
            "ext": "cbz",
        },
    }
)

# A count with no parentheses. Fictional names.
FNS.update(
    {
        "Starling 01 of 12 (1986).cbz": {
            "series": "Starling",
            "issue": "01",
            "issue_count": "12",
            "year": "1986",
            "ext": "cbz",
        },
        "Starling #1 of 12 (1986).cbz": {
            "series": "Starling",
            "issue": "1",
            "issue_count": "12",
            "year": "1986",
            "ext": "cbz",
        },
        "Starling 1 of 12.cbz": {
            "series": "Starling",
            "issue": "1",
            "issue_count": "12",
            "ext": "cbz",
        },
        # "of" in the series stays there.
        "Hall of Starlings 01 of 08 (2005) (Digital) (Zone-Empire).cbz": {
            "series": "Hall of Starlings",
            "issue": "01",
            "issue_count": "08",
            "year": "2005",
            "original_format": "Digital",
            "scan_info": "Zone-Empire",
            "ext": "cbz",
        },
        "Starling 01 of 12 - The Long Night (1986).cbz": {
            "series": "Starling",
            "issue": "01",
            "issue_count": "12",
            "title": "The Long Night",
            "year": "1986",
            "ext": "cbz",
        },
        "Starling v1 01 of 12 (1986).cbz": {
            "series": "Starling",
            "volume": "1",
            "issue": "01",
            "issue_count": "12",
            "year": "1986",
            "ext": "cbz",
        },
        "Starling v1 of 3 (1986).cbz": {
            "series": "Starling",
            "volume": "1",
            "volume_count": "3",
            "issue": "1",
            "year": "1986",
            "ext": "cbz",
        },
        "Starling Vol. 1 of 3 (1986).cbz": {
            "series": "Starling",
            "volume": "1",
            "volume_count": "3",
            "issue": "1",
            "year": "1986",
            "ext": "cbz",
        },
        # A part number stays in the title.
        "Starling 404 - The Long Night, Part 1 of 3 (1987).cbz": {
            "series": "Starling",
            "issue": "404",
            "title": "The Long Night, Part 1 of 3",
            "year": "1987",
            "ext": "cbz",
        },
        # Parens around the whole count go with it.
        "Starling (1 of 3) (2020).cbz": {
            "series": "Starling",
            "issue": "1",
            "issue_count": "3",
            "year": "2020",
            "ext": "cbz",
        },
        "Starling (#1 of 3) (2020).cbz": {
            "series": "Starling",
            "issue": "1",
            "issue_count": "3",
            "year": "2020",
            "ext": "cbz",
        },
        # A volume count when there's also a "#" issue.
        "Starling v1 of 3 #2 (1986).cbz": {
            "series": "Starling",
            "volume": "1",
            "volume_count": "3",
            "issue": "2",
            "year": "1986",
            "ext": "cbz",
        },
        # The word "issue" goes with the issue, not the series.
        "Starling Issue 1 of 3.cbz": {
            "series": "Starling",
            "issue": "1",
            "issue_count": "3",
            "ext": "cbz",
        },
        # "book" inside a word isn't the word "Book".
        "Starling Sketchbook 1 of 2 (2020).cbz": {
            "series": "Starling Sketchbook",
            "issue": "1",
            "issue_count": "2",
            "year": "2020",
            "ext": "cbz",
        },
    }
)

# A paren group after the format or scan info isn't a title. Fictional names.
FNS.update(
    {
        "Starling 054 (2018) (digital) (Son of Ultron-Empire) (HD).cbz": {
            "series": "Starling",
            "issue": "054",
            "year": "2018",
            "original_format": "digital",
            "scan_info": "Son of Ultron-Empire",
            "remainders": ("(HD)",),
            "ext": "cbz",
        },
        "Starling 054 (2018) (Webrip) (Kryptonian-DCP) (Variant).cbz": {
            "series": "Starling",
            "issue": "054",
            "year": "2018",
            "original_format": "Webrip",
            "scan_info": "Kryptonian-DCP",
            "remainders": ("(Variant)",),
            "ext": "cbz",
        },
        # The group's text also appears in the series.
        "Empire Starling 001 (2020) (Digital) (Zone-Empire) (Empire).cbz": {
            "series": "Empire Starling",
            "issue": "001",
            "year": "2020",
            "original_format": "Digital",
            "scan_info": "Zone-Empire",
            "remainders": ("(Empire)",),
            "ext": "cbz",
        },
        # A group before the format is still a title.
        "Starling 001 (2020) (Long Night) (Digital).cbz": {
            "series": "Starling",
            "issue": "001",
            "year": "2020",
            "title": "Long Night",
            "original_format": "Digital",
            "ext": "cbz",
        },
    }
)

# Field positions when a field's text repeats or isn't in the name as written.
# Fictional names.
_REPEAT_FIELDS = {
    "issue": "001",
    "year": "2020",
    "original_format": "Digital",
    "ext": "cbz",
}
FNS.update(
    {
        # The series and the scan info are the same text.
        "Empire #001 Long Night (2020) (Digital) (Empire).cbz": {
            **_REPEAT_FIELDS,
            "series": "Empire",
            "title": "Long Night",
            "scan_info": "Empire",
        },
        # The format is also a word in the series.
        "Digital Starling #001 Long Night (2020) (Digital).cbz": {
            **_REPEAT_FIELDS,
            "series": "Digital Starling",
            "title": "Long Night",
        },
        # The scan info is inside a word of the series.
        "Empires #001 Long Night (2020) (Digital) (Empire).cbz": {
            **_REPEAT_FIELDS,
            "series": "Empires",
            "title": "Long Night",
            "scan_info": "Empire",
        },
        # The title is written with underscores, so its text isn't in the name.
        "Starling_#001_Long_Night_(2020)_(Digital)_(Empire).cbz": {
            **_REPEAT_FIELDS,
            "series": "Starling",
            "title": "Long Night",
            "scan_info": "Empire",
        },
        # The series, title and scan info are all the same text.
        "Empire #001 Empire (2020) (Digital) (Empire).cbz": {
            **_REPEAT_FIELDS,
            "series": "Empire",
            "title": "Empire",
            "scan_info": "Empire",
        },
        # The title starts with the format.
        "Starling #001 Digital Dawn (2020) (Digital) (Empire).cbz": {
            **_REPEAT_FIELDS,
            "series": "Starling",
            "title": "Digital Dawn",
            "scan_info": "Empire",
        },
        # A run after the scan info is still a remainder.
        "Starling #001 (2020) (Digital) (Empire) Long Night.cbz": {
            **_REPEAT_FIELDS,
            "series": "Starling",
            "scan_info": "Empire",
            "remainders": ("Long Night",),
        },
        # A paren title whose text repeats in the series or scan info.
        "Empire 001 (2020) (Long Night) (Digital) (Empire).cbz": {
            **_REPEAT_FIELDS,
            "series": "Empire",
            "title": "Long Night",
            "scan_info": "Empire",
        },
        "Digital Starling 001 (2020) (Long Night) (Digital).cbz": {
            **_REPEAT_FIELDS,
            "series": "Digital Starling",
            "title": "Long Night",
        },
        "Empires Fall 001 (2020) (Long Night) (Digital) (Empire).cbz": {
            **_REPEAT_FIELDS,
            "series": "Empires Fall",
            "title": "Long Night",
            "scan_info": "Empire",
        },
        "Starling 001 (2020) (Zone) (Digital) (Zone-Empire).cbz": {
            **_REPEAT_FIELDS,
            "series": "Starling",
            "title": "Zone",
            "scan_info": "Zone-Empire",
        },
        # A subtitle before the volume, issue and date stays in the series,
        # however the month is written.
        "Starling - Zone v2 #003 (2020-12-31).cbz": {
            "series": "Starling - Zone",
            "volume": "2",
            "issue": "003",
            "year": "2020",
            "month": "12",
            "day": "31",
            "ext": "cbz",
        },
        "Starling - Zone v2 #003 (Dec 2020).cbz": {
            "series": "Starling - Zone",
            "volume": "2",
            "issue": "003",
            "year": "2020",
            "month": "12",
            "ext": "cbz",
        },
        # A day before a month name, in parentheses, is a date. The day isn't
        # left behind as the issue.
        "Starling Prog 0001 (26 Feb 1977).cbz": {
            "series": "Starling Prog",
            "issue": "0001",
            "year": "1977",
            "month": "02",
            "day": "26",
            "ext": "cbz",
        },
        "Starling 054 (31-Dec-2019) (Digital) (Zone-Empire).cbz": {
            "series": "Starling",
            "issue": "054",
            "year": "2019",
            "month": "12",
            "day": "31",
            "original_format": "Digital",
            "scan_info": "Zone-Empire",
            "ext": "cbz",
        },
        "Starling #054 (1 January, 2020).cbz": {
            "series": "Starling",
            "issue": "054",
            "year": "2020",
            "month": "01",
            "day": "1",
            "ext": "cbz",
        },
        # Out of parentheses, the number before the month stays the issue.
        "Starling 12 Jan 2020.cbz": {
            "series": "Starling",
            "issue": "12",
            "year": "2020",
            "month": "01",
            "ext": "cbz",
        },
    }
)

# Names that use dots as separators. Fictional names.
FNS.update(
    {
        "Starling.054.cbz": {
            "series": "Starling",
            "issue": "054",
            "ext": "cbz",
        },
        "Starling.054.(2018).cbz": {
            "series": "Starling",
            "issue": "054",
            "year": "2018",
            "ext": "cbz",
        },
        "The.Long.Night.100.2012.Digital.cbz": {
            "series": "The Long Night",
            "issue": "100",
            "year": "2012",
            "original_format": "Digital",
            "ext": "cbz",
        },
        "Starling.Tales.054.-.The.Long.Night.(2018).(Digital).(Zone-Empire).cbz": {
            "series": "Starling Tales",
            "issue": "054",
            "title": "The Long Night",
            "year": "2018",
            "original_format": "Digital",
            "scan_info": "Zone-Empire",
            "ext": "cbz",
        },
        "Z.O.O.Wandering.Heroes.001.(2022).cbz": {
            "series": "Z O O Wandering Heroes",
            "issue": "001",
            "year": "2022",
            "ext": "cbz",
        },
        # A decimal issue stays whole.
        "Starling.500.1.(2018).cbz": {
            "series": "Starling",
            "issue": "500.1",
            "year": "2018",
            "ext": "cbz",
        },
        # A dot after a volume, and the dots in a date, are separators.
        "Starling.v2.5.cbz": {
            "series": "Starling",
            "volume": "2",
            "issue": "5",
            "ext": "cbz",
        },
        "Starling.2020.12.31.cbz": {
            "series": "Starling",
            "year": "2020",
            "month": "12",
            "day": "31",
            "ext": "cbz",
        },
        # A name with no dot to split reads as before.
        "Starling#500.1.cbz": {
            "series": "Starling",
            "issue": "500.1",
            "ext": "cbz",
        },
        # A suffix issue can't be told from a word, so it isn't an issue here.
        "Starling.019.HU.(2019).cbz": {
            "series": "Starling 019 HU",
            "year": "2019",
            "ext": "cbz",
        },
        # A name with a space or an underscore keeps its dots.
        "Starling.Tales.054 (2018).cbz": {
            "series": "Starling Tales.054",
            "year": "2018",
            "ext": "cbz",
        },
        "Starling_Tales.054.cbz": {
            "series": "Starling Tales.054",
            "ext": "cbz",
        },
    }
)

# A bare year right after a bare number. Fictional names.
FNS.update(
    {
        "Starling 404 1987.cbz": {
            "series": "Starling",
            "issue": "404",
            "year": "1987",
            "ext": "cbz",
        },
        "Starling.404.1987.cbz": {
            "series": "Starling",
            "issue": "404",
            "year": "1987",
            "ext": "cbz",
        },
        "Starling 404 1987 (Digital).cbz": {
            "series": "Starling",
            "issue": "404",
            "year": "1987",
            "original_format": "Digital",
            "ext": "cbz",
        },
        # A year-like number alone is still the issue.
        "Starling 1987.cbz": {
            "series": "Starling",
            "issue": "1987",
            "ext": "cbz",
        },
        # A parenthesized year wins, so the bare numbers stay as they were.
        "Starling 2099 404 (1987).cbz": {
            "series": "Starling 2099",
            "issue": "404",
            "year": "1987",
            "ext": "cbz",
        },
    }
)

# A subtitle before the issue is part of the series. Fictional names.
FNS.update(
    {
        "Starling - Zone #002 (2027).cbz": {
            "series": "Starling - Zone",
            "issue": "002",
            "year": "2027",
            "ext": "cbz",
        },
        "Starling: Zone #002 (2027).cbz": {
            "series": "Starling: Zone",
            "issue": "002",
            "year": "2027",
            "ext": "cbz",
        },
        "Starling - Zone 002 (2027).cbz": {
            "series": "Starling - Zone",
            "issue": "002",
            "year": "2027",
            "ext": "cbz",
        },
        # However the colon is spaced, it is written back as ": ".
        "Starling_:_Zone_#002.cbz": {
            "series": "Starling: Zone",
            "issue": "002",
            "ext": "cbz",
        },
        # Only the first colon ever split, so later ones stay too.
        "Starling: Zone: Deep #002.cbz": {
            "series": "Starling: Zone: Deep",
            "issue": "002",
            "ext": "cbz",
        },
        # A subtitle after the issue is still the title.
        "Starling #002 - Zone (2027).cbz": {
            "series": "Starling",
            "issue": "002",
            "title": "Zone",
            "year": "2027",
            "ext": "cbz",
        },
        # The title slot is free for the text after the issue.
        "Starling: Zone #002 - The Long Night (2027).cbz": {
            "series": "Starling: Zone",
            "issue": "002",
            "title": "The Long Night",
            "year": "2027",
            "ext": "cbz",
        },
        "Starling: Zone #002 (Long Night).cbz": {
            "series": "Starling: Zone",
            "issue": "002",
            "title": "Long Night",
            "ext": "cbz",
        },
        # With no issue, the subtitle is the title, as before.
        "Starling - Zone (2027).cbz": {
            "series": "Starling",
            "title": "Zone",
            "year": "2027",
            "ext": "cbz",
        },
        "Starling: Zone (2027).cbz": {
            "series": "Starling",
            "title": "Zone",
            "year": "2027",
            "ext": "cbz",
        },
        # A volume alone doesn't count as the issue here.
        "Starling - Zone v2 (2027).cbz": {
            "series": "Starling",
            "volume": "2",
            "issue": "2",
            "title": "Zone",
            "year": "2027",
            "ext": "cbz",
        },
        # A format word before the issue is still the format.
        "Starling - Annual #002 (2027).cbz": {
            "series": "Starling",
            "issue": "002",
            "year": "2027",
            "original_format": "Annual",
            "ext": "cbz",
        },
        "Starling: Annual #002 (2027).cbz": {
            "series": "Starling",
            "issue": "002",
            "year": "2027",
            "original_format": "Annual",
            "ext": "cbz",
        },
        # A format word after the issue is the format, or a remainder when the
        # name already has one. It is never the title.
        "Starling: Zone #002 (2027) HC.cbz": {
            "series": "Starling: Zone",
            "issue": "002",
            "year": "2027",
            "original_format": "HC",
            "ext": "cbz",
        },
        "Starling #002 (2027) GN (Graphic Novel).cbz": {
            "series": "Starling",
            "issue": "002",
            "year": "2027",
            "original_format": "Graphic Novel",
            "remainders": ("GN",),
            "ext": "cbz",
        },
        "Starling: Zone #002 (2027) GN (Digital) (Empire).cbz": {
            "series": "Starling: Zone",
            "issue": "002",
            "year": "2027",
            "original_format": "Digital",
            "scan_info": "Empire",
            "remainders": ("GN",),
            "ext": "cbz",
        },
    }
)

# first_key, first_val = NEW.popitem() for testing
# FNS[first_key] = first_val for testing
PARSE_FNS = MappingProxyType(FNS)

SERIALIZE_FNS = MappingProxyType(
    {
        "Long Series Name #001 (2000) Title (TPB) (Releaser).cbz": TEST_COMIC_FIELDS,
        (
            "Long Series Name v1 #001 "
            "(2000) Title (TPB) (Releaser & Releaser-Releaser).cbr"
        ): TEST_COMIC_VOL_ONLY,
        "Series Name (2000-12-31).cbz": {
            "series": "Series Name",
            "year": "2000",
            "month": "12",
            "day": "31",
            "ext": "cbz",
        },
        "Series Name (2000-12).cbz": {
            "series": "Series Name",
            "year": "2000",
            "month": "12",
            "ext": "cbz",
        },
        "Series Name (Dec-31).cbz": {
            "series": "Series Name",
            "month": "12",
            "day": "31",
            "ext": "cbz",
        },
        # A day without a month is dropped, so it doesn't read back as a month.
        "Series Name (2000).cbz": {
            "series": "Series Name",
            "year": "2000",
            "day": "3",
            "ext": "cbz",
        },
        # Counts are padded on the left, as parsed strings.
        "King of Skittles #001 (of 005) (2020) (digital) (Son of Ultron-Empire).cbr": {
            "series": "King of Skittles",
            "issue": "01",
            "issue_count": "05",
            "year": "2020",
            "ext": "cbr",
            "original_format": "digital",
            "scan_info": "Son of Ultron-Empire",
        },
        # A single str remainder is written whole, not as its characters.
        "Series Name[foo bar].cbz": {
            "series": "Series Name",
            "remainders": "foo bar",
            "ext": "cbz",
        },
        # A parenthesized remainder serializes inside brackets without doubling
        # the parens.
        (
            "Conan the Barbarian #001 (2025) Scourge of the Serpent "
            "(Digital) (Mephisto-Empire)[(5 covers)].cbz"
        ): {
            "series": "Conan the Barbarian",
            "issue": "001",
            "year": "2025",
            "title": "Scourge of the Serpent",
            "original_format": "Digital",
            "scan_info": "Mephisto-Empire",
            "remainders": ("(5 covers)",),
            "ext": "cbz",
        },
    }
)

# Names as dict2comicfn writes them, which read back to a dict that writes the
# same name again.
ROUND_TRIP_FNS: tuple[str, ...] = (
    "Long Series Name #001 (2000) Title (TPB) (Releaser).cbz",
    "Series Name (2000-12-31).cbz",
    "Series Name (2000-12).cbz",
    "Series Name (Dec-31).cbz",
    "Series Name (2000).cbz",
    "King of Skittles #001 (of 005) (2020) (digital) (Son of Ultron-Empire).cbr",
    "Series Name[foo bar].cbz",
    (
        "Conan the Barbarian #001 (2025) Scourge of the Serpent "
        "(Digital) (Mephisto-Empire)[(5 covers)].cbz"
    ),
    "Series Name #001 (2020-12).cbz",
    "Series Name #001 (Dec-31).cbz",
    "Series Name #001 (Dec).cbz",
    "Series Name #001 (2020-6-1).cbz",
    "Series Name #002 (2001-02-24).cbz",
    "Series Name #001 (2020-12-31) Title.cbz",
    "Series Name #001 (2020) (Digital).cbz",
    "Series Name #001 (2020) (DC).cbz",
    "Series Name #001 (2020) (DC) (Digital) (Empire).cbz",
    "Series Name #001 (2020) (c2c).cbz",
    "X-Men #001 (1991) (c2c).cbz",
    "Series Name #001[Extra].cbz",
    "Series Name #001 (2020) Title (TPB) (Releaser)[Out Of Place].cbz",
    "Series Name v1 (of 003) #001.cbz",
    "Series Name #-001.cbz",
    "Series Name #Omega.cbz",
    "Series Name #000½.cbz",
    "[a].cbz",
    "S #001.cbz",
)

# Dicts in the form comicfn2dict returns them (padded issues, tuple
# remainders), which dict2comicfn writes to a name that reads back the same.
ROUND_TRIP_MDS: tuple[dict, ...] = (
    TEST_COMIC_FIELDS,
    TEST_COMIC_FIELDS_VOL,
    {
        "series": "Series Name",
        "issue": "001",
        "year": "2020",
        "month": "12",
        "ext": "cbz",
    },
    {
        "series": "Series Name",
        "issue": "001",
        "year": "2020",
        "month": "12",
        "day": "31",
        "title": "Title",
        "ext": "cbz",
    },
    {"series": "Series Name", "month": "12", "day": "31", "ext": "cbz"},
    {"series": "Series Name", "month": "01", "ext": "cbz"},
    {
        "series": "Series Name",
        "issue": "001",
        "year": "2020",
        "publisher": "DC",
        "original_format": "Digital",
        "scan_info": "Empire",
        "ext": "cbz",
    },
    {
        "series": "Series Name",
        "issue": "001",
        "year": "2020",
        "original_format": "Digital",
        "ext": "cbz",
    },
    {"series": "Series Name", "issue": "001", "publisher": "Marvel", "ext": "cbz"},
    {
        "series": "Amazing Spider-Man",
        "issue": "001",
        "year": "1963",
        "scan_info": "c2c",
        "ext": "cbr",
    },
    {
        "series": "Series Name",
        "volume": "1",
        "volume_count": "003",
        "issue": "001",
        "issue_count": "012",
        "ext": "cbz",
    },
    {"series": "Series Name", "issue": "-001", "ext": "cbz"},
    {"series": "Series Name", "issue": "Omega", "ext": "cbz"},
    {"series": "Series Name", "issue": "001", "remainders": ("Extra",), "ext": "cbz"},
    {**TEST_COMIC_FIELDS, "remainders": ("Out Of Place",)},
    SERIALIZE_FNS[
        (
            "Conan the Barbarian #001 (2025) Scourge of the Serpent "
            "(Digital) (Mephisto-Empire)[(5 covers)].cbz"
        )
    ],
)
