# stories.py — Friday 4 December 2026 world news, REFRESHED 4 Dec 2026 (WITA).
# Refresh of the morning draft (commit 759378a). Every date was re-checked
# against its primary source: the morning draft's "4 Dec" labels were mostly
# wrong — it had copied 4 Dec roundup listings as event dates. This refresh
# labels each story with the date it happened or was first reported.
# Honest count at ~02:00 UTC on 4 Dec: only 5 of 36 stories are truly 4 Dec
# (the day has barely begun in UTC); the rest are 3 Dec (25) and 2 Dec (6).
# Nothing is dated before 2 Dec 2026. No story is labelled 4 Dec unless its
# event, observance, release or first report falls on 4 Dec 2026.
# Four stories from the morning draft were dated before 2 Dec and are gone:
# Mexico 6.8 quake (30 Nov), Myanmar bus crash (29 Nov), Mauritania boat
# capsizing (1 Dec), UN Lebanon report (1 Dec).
# Sources: BBC, Reuters, AP, UN/WMO, FIDE/Chess.com, InvestingLive,
# TradingView, AFAD, NDRRMA, PTI, ADB, national authorities as named.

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
    "headline": "ASIA HOLDS UP AS WALL ST WOBBLES",
    "summary": (
        "Nikkei +0.4%, Kospi +0.9%, ASX +0.7% at Friday's open; "
        "S&P futures -0.3%; US jobs data due today."
    ),
    "date": "4 Dec",
    "source": "InvestingLive / TradingView",
}

TOP = [
    {
        "tag": "UKRAINE",
        "headline": "UKRAINE HITS BACK WITH 918 DRONES",
        "summary": "Kyiv launches hundreds of drones; Moscow says 918 shot down.",
        "date": "3 Dec",
        "source": "Reuters",
    },
    {
        "tag": "CLIMATE",
        "headline": "STRONGEST EL NINO EVER TO PEAK",
        "summary": "The UN says the strongest El Nino on record peaks in Dec-Jan.",
        "date": "3 Dec",
        "source": "UN/WMO",
    },
    {
        "tag": "DIPLOMACY",
        "headline": "UAE QUITS SUDAN PEACE QUAD",
        "summary": "The UAE quits the Sudan mediation group at once, citing differences.",
        "date": "3 Dec",
        "source": "Reuters",
    },
    {
        "tag": "MIDDLE EAST",
        "headline": "SYRIA NAVY CHIEF KILLED IN SAUDI",
        "summary": "Naval chief among 4 officers killed at a Saudi base; "
                   "Houthis blamed, Riyadh cites accident.",
        "date": "3 Dec",
        "source": "BBC / AP",
    },
]

# 30 more stories. Headlines kept to one line (<=48 chars) so the dense grid
# stays legible: tag line, one headline line, one date+source line.
BRIEF = [
    ("INDIA", "Parliament passes women's reservation bills", "3 Dec", "Jagran Josh"),
    ("UN / AFRICA", "UN seeks $2.8bn to fight hunger in Africa", "2 Dec", "UN"),
    ("TURKEY", "Magnitude 5.5 quake strikes Corum province", "3 Dec", "AFAD"),
    ("NEPAL", "Flood toll now 5,366; 3,915 missing declared dead", "3 Dec", "Disaster authority"),
    ("NBA", "Kings fire coach Christie after 2-19 start", "3 Dec", "ESPN"),
    ("ECONOMY", "US jobs report due today as markets wait", "4 Dec", "Reuters"),
    ("BANGLADESH", "ADB approves $350m for Bangladesh schools", "2 Dec", "ADB"),
    ("NEPAL", "Nepal unveils Kathmandu Vision 2040 plan", "2 Dec", "Himalayan Times"),
    ("WEST BANK", "Settlers burn churches; Pope condemns attacks", "3 Dec", "AP / Vatican"),
    ("GERMANY", "Berlin summons envoy, sends missiles to Kyiv", "3 Dec", "Reuters"),
    ("RUSSIA", "Moscow summons French, British envoys", "3 Dec", "Reuters"),
    ("CANADA", "Carney abandons 2030 climate target", "3 Dec", "Reuters"),
    ("ETHIOPIA", "Ethiopia backs Abiy to become president", "3 Dec", "Reuters"),
    ("CHINA", "China to regulate human-robot relationships", "2 Dec", "Reuters / BBC"),
    ("NORWAY", "Ruling party to axe Nobel committee chief", "2 Dec", "Reuters"),
    ("USA", "House passes Epstein files bill 419-4", "3 Dec", "AP"),
    ("USA", "Supreme Court split over assault-rifle bans", "3 Dec", "BBC"),
    ("USA", "JFK Airport opens $4.2bn Terminal 6", "3 Dec", "AP"),
    ("USA", "Jobless claims 181,000, lowest since 1969", "3 Dec", "Labor Dept"),
    ("ECONOMY", "10-year yield above 5%; Fed hike priced in", "3 Dec", "Reuters"),
    ("WALL ST", "Dow 51,157 (-0.2%); Nasdaq +0.34%", "3 Dec", "Yahoo Finance"),
    ("CYBER", "NSA urges post-quantum shift; cyber shares +12%", "3 Dec", "NSA / Yahoo"),
    ("SWEDEN", "Modi congratulates Kristersson on re-election", "2 Dec", "PIB"),
    ("USA", "Senate sees path to shutdown deal", "3 Dec", "Reuters"),
    ("SPACE", "Europa Clipper swings past Earth to Jupiter", "3 Dec", "NASA / BBC"),
    ("CULTURE", "DuVernay's 'The 14th' hits Netflix today", "4 Dec", "AP"),
    ("CHESS", "Gukesh draws Game 7; Sindarov leads 4.5-2.5", "3 Dec", "FIDE / Chess.com"),
    ("SPORT", "Narang elected IOA president unopposed", "3 Dec", "PTI"),
    ("FOOTBALL", "Man Utd lose at Newcastle; Arsenal draw", "3 Dec", "BBC"),
    ("FORMULA 1", "Abu Dhabi finale: practice opens today", "4 Dec", "F1"),
]

TICKER = (
    "ALSO TODAY: Doncic scores 45 as Lakers edge Pelicans 129-123  |  "
    "Sajan Prakash sets 100m medley national record in Beijing"
)

TOTAL_STORIES = 2 + len(TOP) + len(BRIEF)  # 36
