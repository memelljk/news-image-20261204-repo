# stories.py — Friday 4 December 2026 world news, AFTERNOON REFRESH 4 Dec 2026.
# Built on the morning refresh (commit 545fe44). The morning edition had only
# 5 of 36 stories truly dated 4 Dec — the day was 2 hours old in UTC. This
# refresh replaces 2-3 Dec stories with events that happened, were announced
# or were first reported on 4 Dec 2026 (Europe's day + Asia's Friday session
# + US items due today), each checked against its primary source.
# Honest count at ~09:15 UTC on 4 Dec: 4 Dec: 19, 3 Dec: 13, 2 Dec: 4.
# Nothing is dated before 2 Dec 2026. No story is labelled 4 Dec unless its
# event, announcement, release or first report falls on 4 Dec 2026.
# Items scheduled later today (US jobs 13:30 GMT, Bolton sentencing 14:30
# GMT, chess Game 9 14:00 UTC, F1 practice from 09:30 UTC) are worded as
# happening/due today, with no invented outcome.
# Sources: BBC, Reuters, AP, KCNA, RBI, FIDE, F1, ANI, Al Jazeera, UN,
# Straits Times, Business Times, ESA, Labor Dept, as named per story.

LEAD = {
    "tag": "TOP STORY  |  UKRAINE  |  KYIV",
    "headline": "KYIV MARKS DAY OF MOURNING",
    "summary": (
        "Flags at half-mast as Kyiv mourns 13 killed in the capital on 2-3 Dec; "
        "33+ killed across Ukraine in three days of daylight strikes."
    ),
    "date": "4 Dec",
    "source": "BBC / Kyiv officials",
}

MARKETS = {
    "tag": "MARKETS",
    "headline": "ASIA TUMBLES AS BITCOIN SINKS",
    "summary": (
        "Nikkei -2.7%, Kospi -3.1% as AI doubts return; Bitcoin below $52,000, "
        "a two-year low; US jobs due 13:30 GMT."
    ),
    "date": "4 Dec",
    "source": "Reuters",
}

TOP = [
    {
        "tag": "INDIA",
        "headline": "RBI HIKES RATES BY 50 POINTS",
        "summary": "Repo rate up to 6% in a surprise half-point move to fight inflation.",
        "date": "4 Dec",
        "source": "RBI",
    },
    {
        "tag": "HONG KONG",
        "headline": "ABBY CHOI: TRIO GUILTY, JAILED FOR LIFE",
        "summary": "Jury convicts ex-husband and in-laws of 2023 murder; judge calls it 'slaughter'.",
        "date": "4 Dec",
        "source": "Reuters",
    },
    {
        "tag": "USA",
        "headline": "US JOBS DUE TODAY: 90,000 EXPECTED",
        "summary": "Payrolls seen cooling from 165,000; jobless rate forecast steady at 4.1%.",
        "date": "4 Dec",
        "source": "Reuters",
    },
    {
        "tag": "NORTH KOREA",
        "headline": "KIM RIDES HOME BY TRAIN AT DAWN",
        "summary": "Kim Jong Un back in Pyongyang after first state visit to China and Xi talks.",
        "date": "4 Dec",
        "source": "KCNA",
    },
]

# 30 more stories. Headlines kept to one line (<=48 chars) so the dense grid
# stays legible: tag line, one headline line, one date+source line.
# Order: 13 stories from 4 Dec, then 13 from 3 Dec, then 4 from 2 Dec.
BRIEF = [
    # ---- 4 December 2026 (13) ----
    ("IRAN", "Iran takes US blockade case to the UN", "4 Dec", "ANI"),
    ("USA", "Bolton due to be sentenced; 5 years sought", "4 Dec", "AP"),
    ("CHESS", "Game 9 today: Sindarov leads Gukesh 5-3", "4 Dec", "FIDE"),
    ("FORMULA 1", "Abu Dhabi finale: practice opens today", "4 Dec", "F1"),
    ("PHILIPPINES", "Sara Duterte takes the stand at trial", "4 Dec", "Business Times"),
    ("SINGAPORE", "Jurong silo blast kills one worker", "4 Dec", "Straits Times"),
    ("SINGAPORE", "StarHub sells Ensign stake for S$330m", "4 Dec", "Business Times"),
    ("AUSTRALIA", "Sydney heatwave tops 40C; fire bans", "4 Dec", "BOM"),
    ("CULTURE", "DuVernay's 'The 14th' hits Netflix today", "4 Dec", "AP"),
    ("SHIPPING", "Russian ship Baltic Leader believed sunk", "4 Dec", "Reuters"),
    ("VENEZUELA", "Rodriguez vows prisoners freed by year-end", "4 Dec", "Al Jazeera"),
    ("USA", "Trump rejects report he will sack Hegseth", "4 Dec", "Reuters"),
    ("GAZA", "Floods worsen Gaza crisis, UN warns", "4 Dec", "UN"),
    # ---- 3 December 2026 (13) ----
    ("VENEZUELA", "Gonzalez ends two years in exile, returns", "3 Dec", "AP / BBC"),
    ("GAZA", "500 Gaza troops could deploy in 60 days", "3 Dec", "US general"),
    ("USA", "Trump signs permitting overhaul bill", "3 Dec", "AP"),
    ("TECH", "Huang admits Nvidia chips smuggled to China", "3 Dec", "Reuters"),
    ("GOLF", "Tiger shoots 77, last in comeback round", "3 Dec", "Reuters"),
    ("UKRAINE", "Ukraine hits back with 918 drones", "3 Dec", "Reuters"),
    ("CLIMATE", "Strongest El Nino ever to peak", "3 Dec", "UN/WMO"),
    ("DIPLOMACY", "UAE quits Sudan peace Quad", "3 Dec", "Reuters"),
    ("MIDDLE EAST", "Syria navy chief killed in Saudi", "3 Dec", "BBC / AP"),
    ("USA", "House passes Epstein files bill 419-4", "3 Dec", "AP"),
    ("USA", "Supreme Court split over rifle bans", "3 Dec", "BBC"),
    ("ECONOMY", "Jobless claims 181,000, lowest since 1969", "3 Dec", "Labor Dept"),
    ("CYBER", "NSA urges post-quantum shift; shares +12%", "3 Dec", "NSA / Yahoo"),
    # ---- 2 December 2026 (4) ----
    ("SPACE", "Gaia maps 9,600 exoplanets, 23 black holes", "2 Dec", "ESA"),
    ("UN / AFRICA", "UN seeks $2.8bn to fight hunger in Africa", "2 Dec", "UN"),
    ("BANGLADESH", "ADB approves $350m for Bangladesh schools", "2 Dec", "ADB"),
    ("CHINA", "Tencent shifts Nvidia budget to local chips", "2 Dec", "Reuters"),
]

TICKER = (
    "ALSO TODAY: Doncic scores 45 as Lakers edge Pelicans 129-123  |  "
    "Sajan Prakash sets 100m medley national record in Beijing"
)

TOTAL_STORIES = 2 + len(TOP) + len(BRIEF)  # 36
