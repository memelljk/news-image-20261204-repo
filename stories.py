# stories.py — Friday 4 December 2026 world news, EVENING REVISION (round 2).
# Built on the afternoon refresh (commit cf571ae). That refresh claimed 19/36
# stories truly dated 4 Dec — re-verification against primary sources found
# three dating errors and one unverified figure, all corrected here:
#  - Baltic Leader DROPPED: Reuters reported it 1 Dec; the attack was 11 Nov.
#  - Iran UN case re-dated to 3 Dec: the UNSC meeting + statement were Thursday.
#  - Jurong silo blast DROPPED: blast was 3 Dec 03:05 SGT, death confirmed 4 Dec
#    (ambiguous dating — replaced by cleaner items).
#  - Hegseth denial DROPPED: Trump denied the report on Thursday 3 Dec.
#  - Rodriguez prisoner pledge DROPPED as 4 Dec: announced Tuesday 1 Dec
#    (AFP); replaced by Gonzalez's actual return, which happened 4 Dec.
#  - Kyiv lead corrected: 13 killed in Kyiv on 2-3 Dec (verified); the
#    "33+ across Ukraine" figure was unverified and is removed.
#  - Markets updated to Friday's closes: Nikkei -2.7% to 59,944.73 (below
#    60,000), Kospi -5.01% to 5,241.55, Hang Seng -1.17%, Shanghai -1.24%;
#    trigger was the WSJ report that OpenAI's Q4 revenue missed its target.
# Honest count at ~09:20 UTC on 4 Dec: 4 Dec: 28, 3 Dec: 7, 2 Dec: 1.
# Nothing is dated before 2 Dec 2026. No story is labelled 4 Dec unless its
# event, announcement, release or first report falls on 4 Dec 2026.
# Items scheduled later today (US jobs 13:30 GMT, Bolton sentencing 14:30
# GMT, chess Game 9 14:00 UTC, F1 practice from 09:30 UTC) are worded as
# happening/due today, with no invented outcome.
# Sources: BBC, Reuters, AP, KCNA, RBI, FIDE, F1, ANI, UBS, WSJ, RTTNews,
# Business Times, Labor Dept, ESA, UN, as named per story.

LEAD = {
    "tag": "TOP STORY  |  UKRAINE  |  KYIV",
    "headline": "KYIV MARKS DAY OF MOURNING",
    "summary": (
        "Flags at half-mast as Kyiv mourns 13 killed in the capital on 2-3 Dec; "
        "entertainment banned citywide, candles pile up at the mall."
    ),
    "date": "4 Dec",
    "source": "BBC / Kyiv officials",
}

MARKETS = {
    "tag": "MARKETS",
    "headline": "ASIA TUMBLES ON AI FEARS",
    "summary": (
        "Nikkei -2.7% below 60,000, Kospi -5.0% as WSJ reports OpenAI revenue "
        "short; Bitcoin below $52,000, a two-year low; US jobs due 13:30 GMT."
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
# Order: 22 stories from 4 Dec, then 7 from 3 Dec, then 1 from 2 Dec.
BRIEF = [
    # ---- 4 December 2026 (22) ----
    ("PHILIPPINES", "Duterte takes stand, calls trial politicised", "4 Dec", "Reuters"),
    ("VENEZUELA", "Gonzalez returns after two years in exile", "4 Dec", "BBC"),
    ("TECH", "WSJ: OpenAI Q4 revenue falls short", "4 Dec", "WSJ / Reuters"),
    ("ECONOMY", "Billionaires hit record high, UBS says", "4 Dec", "UBS / BBC"),
    ("CANADA", "Carney abandons 2030 climate target", "4 Dec", "BBC"),
    ("AUSTRALIA", "Woolworths faked discounts, court rules", "4 Dec", "BBC"),
    ("USA", "NYC to ban fast e-bikes after deaths", "4 Dec", "BBC"),
    ("USA", "Ex-NASA man stole moon rover wheel", "4 Dec", "BBC"),
    ("UK", "US 'concerned' over BBC streaming fee", "4 Dec", "BBC"),
    ("UK", "Russell Brand lodges appeal over verdict", "4 Dec", "BBC"),
    ("EUROPE", "Citi sees STOXX 600 at 730 by end-2027", "4 Dec", "Reuters"),
    ("EUROPE", "Europe opens steady ahead of US jobs", "4 Dec", "Reuters"),
    ("GOLD", "Gold slips 1.7% to $3,670 an ounce", "4 Dec", "RTTNews"),
    ("CHINA", "China to regulate human-robot romance", "4 Dec", "BBC"),
    ("MUSIC", "Sam Fender track is Radio 1 song of year", "4 Dec", "BBC"),
    ("AUSTRALIA", "Murdoch nephew quits after rape remarks", "4 Dec", "BBC"),
    ("SINGAPORE", "StarHub sells Ensign stake for S$330m", "4 Dec", "Business Times"),
    ("AUSTRALIA", "Sydney hits 40C; fire bans in force", "4 Dec", "Reuters"),
    ("CULTURE", "DuVernay's 'The 14th' hits Netflix today", "4 Dec", "AP"),
    ("USA", "Bolton due to be sentenced; 5 years sought", "4 Dec", "AP"),
    ("CHESS", "Game 9 today: Sindarov leads Gukesh 5-3", "4 Dec", "FIDE"),
    ("FORMULA 1", "Abu Dhabi finale: practice opens today", "4 Dec", "F1"),
    # ---- 3 December 2026 (7) ----
    ("USA", "Trump signs permitting overhaul bill", "3 Dec", "AP"),
    ("USA", "House passes Epstein files bill 419-4", "3 Dec", "AP"),
    ("UKRAINE", "Ukraine hits back with 918 drones", "3 Dec", "Reuters"),
    ("TECH", "Huang admits Nvidia chips smuggled to China", "3 Dec", "Reuters"),
    ("ECONOMY", "Jobless claims 181,000, lowest since 1969", "3 Dec", "Labor Dept"),
    ("IRAN", "Iran takes US blockade case to the UN", "3 Dec", "ANI"),
    ("GAZA", "Floods wreck 2,800 Gaza shelters", "3 Dec", "UN"),
    # ---- 2 December 2026 (1) ----
    ("SPACE", "Gaia maps 9,600 exoplanets, 23 black holes", "2 Dec", "ESA"),
]

TICKER = (
    "ALSO TODAY: Doncic scores 45 as Lakers edge Pelicans 129-123  |  "
    "Sajan Prakash sets 100m medley national record in Beijing"
)

TOTAL_STORIES = 2 + len(TOP) + len(BRIEF)  # 36
