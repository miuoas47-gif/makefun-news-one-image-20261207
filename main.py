#!/usr/bin/env python3
"""Today's News in One Image: Monday 7 December 2026, in a single page.

Entrypoint for the make.fun bounty
"u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202".

Renders one self-contained HTML page (index.html) that sums up the day's
news as a single newspaper front page. No network, no clock, no randomness:
the stories below were compiled from reporting published 6-7 December 2026
(AP, Reuters, The New York Times, The Wall Street Journal, BBC, NPR,
Formula1.com and others) and are fixed in this file, so every run produces
byte-identical output.

Usage: python3 main.py        (no arguments)
Output: $MAKEFUN_OUTPUT_DIR/index.html   (default: /output/index.html)
Exit code: 0 on success.
"""

import html
import os
import sys

DATE_LINE = "Monday 7 December 2026"
EDITION = "The Day in One Page"

# One-sentence verdict on the day, printed under the masthead.
DAY_IN_ONE_LINE = (
    "A strike in Gaza, a farewell in Washington and a last-lap win in Abu Dhabi "
    "\u2014 a day of endings: a military chief, a 50-year career, and a racing season."
)

# ---------------------------------------------------------------------------
# The news. Every item below was verified against reporting published
# 6-7 December 2026. Nothing here is invented.
# ---------------------------------------------------------------------------

LEAD = [
    {
        "kicker": "GAZA \u00b7 THE TOP STORY",
        "headline": "Israel kills Hamas military chief in overnight Gaza strike",
        "body": (
            "An Israeli airstrike before dawn on Sunday hit an apartment in a "
            "residential tower in Gaza City, killing Nafiz Subaih, 52, the head "
            "of Hamas\u2019s military wing, along with three other commanders. "
            "Six Palestinians were killed in total, including two children, and "
            "12 wounded, according to Gaza\u2019s Health Ministry. Subaih was the "
            "fifth commander to lead the wing since the war began in October "
            "2023. Hamas confirmed the deaths. The strike came as Israel\u2019s "
            "opposition leader Gadi Eisenkot faced a midnight deadline to "
            "announce a coalition to replace Benjamin Netanyahu\u2019s government, "
            "and as the Trump administration\u2019s Board of Peace presses a plan "
            "for Hamas to disarm and Israeli forces to withdraw."
        ),
        "source": "AP \u00b7 Reuters \u00b7 NPR",
    },
    {
        "kicker": "WASHINGTON \u00b7 POLITICS",
        "headline": "Schumer will not seek re-election in 2028, ending a near half-century in Congress",
        "body": (
            "Senate Democratic leader Chuck Schumer, 76, will not seek another "
            "term in 2028, his office confirmed after The New York Times first "
            "reported the decision from an interview with the senator. In his "
            "fifth Senate term, Schumer\u2019s retirement sets up two contests "
            "before the 2028 presidential election: the race to succeed him as "
            "the party\u2019s Senate leader, and the fight for his New York seat."
        ),
        "source": "AP \u00b7 The New York Times",
    },
    {
        "kicker": "ABU DHABI \u00b7 SPORT",
        "headline": "Verstappen steals the finale on lap 57 as Antonelli takes the crown",
        "body": (
            "Max Verstappen won a gripping Abu Dhabi Grand Prix, the 2026 season "
            "finale, taking the lead on lap 57 of 58 after a four-way tactical "
            "battle. Oscar Piastri finished second for McLaren, and Andrea Kimi "
            "Antonelli third \u2014 enough to seal the world championship on 427 "
            "points. Maiden polesitter Isack Hadjar, who stunned qualifying with "
            "a 1:23.956 on Saturday, faded to eighth. McLaren held on to third "
            "in the constructors\u2019 standings."
        ),
        "source": "Formula1.com \u00b7 Crash.net \u00b7 PlanetF1",
    },
]

SECTIONS = [
    {
        "title": "World",
        "stories": [
            (
                "Eight hostages killed in Pakistan mine attack",
                "Insurgents attacked the Reko Diq copper-and-gold mining project "
                "in Pakistan with a huge car bomb, killing eight hostages and "
                "taking foreign workers hostage, in one of the deadliest attacks "
                "on the project.",
            ),
            (
                "Drone strikes Riyadh\u2019s Faisaliah Tower",
                "A drone slammed into the 267-metre Faisaliah Tower in a busy "
                "commercial area of Riyadh on Sunday, a day after Yemen\u2019s "
                "Houthis named the tower as a target. No Saudi statement, no "
                "Houthi claim and no casualty report stood on the record at "
                "midday.",
            ),
            (
                "Ukraine: 12 dead as Russia hits Kaniv dam",
                "Russian attacks killed 12 people and targeted the Kaniv dam. In "
                "Zaporizhzhia the wounded count was corrected upward twice in one "
                "morning, to 29 in the president\u2019s count and 40 in the "
                "region\u2019s.",
            ),
            (
                "Gambia count narrows to a four-point race",
                "With about 90% of results reported, President Adama Barrow leads "
                "with 39.07% against Ousainou Darboe\u2019s 35.24% \u2014 an overnight "
                "19-point lead cut to under four. No winner has been declared.",
            ),
            (
                "MI6 chief: the world\u2019s wars are merging",
                "The head of Britain\u2019s MI6 warned that conflicts involving "
                "Russia, Iran and others are becoming entangled and harder to "
                "end, and cautioned about the peril of AI \u2014 while saying "
                "conflict with Russia is not \u201cinexorable\u201d.",
            ),
            (
                "Ecuador floods kill one as El Ni\u00f1o bites",
                "Torrential rain caused flooding and landslides on Ecuador\u2019s "
                "coast, leaving at least one person dead and three missing as "
                "El Ni\u00f1o intensifies.",
            ),
        ],
    },
    {
        "title": "Power & Justice",
        "stories": [
            (
                "First US military execution since 1961",
                "Former Major Nidal Hasan, who killed 13 people in the 2009 Fort "
                "Hood massacre, was executed on Saturday by a military firing "
                "squad in Texas \u2014 the first US military execution in 65 years.",
            ),
            (
                "Miller to run the White House as chief of staff",
                "President Trump\u2019s new chief of staff, Stephen Miller, spent "
                "years building influence and now plans to accelerate the "
                "aggressive use of executive authority that has defined the "
                "second term.",
            ),
            (
                "US probes possible friendly fire in F-16 crash",
                "The United States is investigating whether friendly fire brought "
                "down the F-16 that crashed near the Strait of Hormuz on Friday.",
            ),
            (
                "Democrats plan to defy the immigration crackdown",
                "A crop of newly elected Democratic governors, prosecutors and "
                "state lawmakers are laying plans to stop cooperating with the "
                "Trump administration\u2019s immigration crackdown.",
            ),
        ],
    },
    {
        "title": "Markets & Money",
        "stories": [
            (
                "Wall Street slides into the week",
                "The S&P 500 closed Friday at 7,297.07, down 1.47%. Stocks "
                "look cheap on conventional measures, but soaring earnings "
                "forecasts may be flattering the picture.",
            ),
            (
                "India hikes rates; Japan may follow",
                "The Reserve Bank of India raised its repo rate by 50 basis "
                "points to 6% to fight inflation. Japan\u2019s central bank is "
                "reportedly planning to lift its policy rate from 1.25% to 1.5% "
                "at its 17\u201318 December meeting.",
            ),
            (
                "Nvidia chief grilled over China ties",
                "Senators pressed Nvidia CEO Jensen Huang over alleged Chinese "
                "spy ties and whether Chinese nationals must cooperate with "
                "Beijing\u2019s intelligence work under Chinese law.",
            ),
            (
                "AI labs restrict crypto research",
                "OpenAI and Anthropic are restricting access to cryptographic "
                "research and coordinating disclosures with the US government, "
                "amid concern that AI breakthroughs could undermine internet "
                "security.",
            ),
        ],
    },
    {
        "title": "Sport & Culture",
        "stories": [
            (
                "Chelsea rout 10-man Liverpool 3\u20130",
                "Chelsea beat Liverpool 3\u20130 after Barcola was sent off, in "
                "the weekend\u2019s headline Premier League result.",
            ),
            (
                "India\u2019s young cricketers complete a 5\u20130 sweep",
                "India Under-19 women beat England by seven wickets in the fifth "
                "T20 in Surat to complete a clean sweep of the series.",
            ),
            (
                "Gaia maps two billion stars",
                "ESA\u2019s Gaia mission released half of its 11-year dataset, "
                "mapping about two billion stars and extending our picture of "
                "the Milky Way.",
            ),
            (
                "Golden Globes and Kennedy Center Honors tonight",
                "Golden Globe nominations are announced today and the Kennedy "
                "Center Honors take place in Washington this evening.",
            ),
        ],
    },
]

IN_BRIEF = [
    "Australia remembers the Bondi shooting victims, almost one year on; a surfer was killed in a suspected shark attack in New South Wales.",
    "Australia\u2019s social-media ban for under-16s hit 1.5 million teen accounts in its first year, Meta said.",
    "Sri Lanka arrested 120 people in a crackdown on a Chinese-backed scam network.",
    "The search for missing flight MH370 has resumed, families said.",
    "Three teachers will be charged in Ipoh today over the 2026 SPM paper leak in Malaysia; re-sits are set for 11\u201318 January 2027.",
    "India\u2019s Supreme Court rejected a fresh investigation into the Vantara wildlife facility; Mumbai launched a 340-km water-taxi network.",
    "Sylvester Stallone will receive the Cecil B. DeMille Award in 2027; Trump issued a posthumous pardon for jazz icon Billie Holiday.",
]

WATCH = [
    ("Tuesday", "The Federal Reserve begins its two-day policy meeting."),
    ("Tuesday", "Gambia\u2019s count concludes \u2014 a winner may finally be declared."),
    ("This week", "Fallout from Eisenkot\u2019s midnight deadline to form an Israeli government."),
    ("17\u201318 Dec", "Bank of Japan decision: a hike to 1.5% is expected."),
]

SOURCES = (
    "Compiled from reporting published 6\u20137 December 2026 by AP, Reuters, "
    "The New York Times, The Wall Street Journal, BBC, NPR, Formula1.com and "
    "others. Rendered offline from fixed text \u2014 no live data, no network."
)

CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
body { background: #e8e4da; color: #1a1a1a;
  font-family: Georgia, 'Times New Roman', serif; padding: 28px 12px 40px; }
.page { max-width: 1080px; margin: 0 auto; background: #fdfcf8;
  border: 1px solid #b9b2a2; box-shadow: 0 6px 30px rgba(0,0,0,.25); padding: 34px 40px 28px; }
.masthead { text-align: center; border-bottom: 4px double #1a1a1a; padding-bottom: 14px; }
.masthead .kicker { font-family: Arial, Helvetica, sans-serif; font-size: 12px;
  letter-spacing: 5px; text-transform: uppercase; color: #8a1f1f; font-weight: bold; }
.masthead h1 { font-size: 58px; line-height: 1.02; letter-spacing: -1px; margin: 8px 0 4px; }
.masthead .dateline { font-family: Arial, Helvetica, sans-serif; font-size: 13px;
  letter-spacing: 2px; text-transform: uppercase; color: #444; }
.oneline { text-align: center; font-size: 17px; font-style: italic; line-height: 1.45;
  padding: 14px 30px; border-bottom: 1px solid #c9c2b2; color: #333; }
.lead { display: grid; grid-template-columns: 1.25fr 1fr 1fr; gap: 0; margin: 22px 0 6px; }
.lead article { padding: 0 18px; border-left: 1px solid #c9c2b2; }
.lead article:first-child { padding-left: 0; border-left: none; }
.lead article:first-child h2 { font-size: 30px; }
.lead article h2 { font-size: 21px; line-height: 1.15; margin: 6px 0 8px; }
.kick { font-family: Arial, Helvetica, sans-serif; font-size: 10.5px; font-weight: bold;
  letter-spacing: 2px; color: #8a1f1f; text-transform: uppercase; }
.lead p, .sect p { font-size: 14.5px; line-height: 1.5; }
.src { font-family: Arial, Helvetica, sans-serif; font-size: 10px; color: #777;
  letter-spacing: 1px; text-transform: uppercase; margin-top: 8px; }
.sections { display: grid; grid-template-columns: 1fr 1fr; gap: 0 34px; margin-top: 18px; }
.sect { border-top: 3px solid #1a1a1a; padding-top: 10px; margin-bottom: 20px; }
.sect h3 { font-family: Arial, Helvetica, sans-serif; font-size: 13px; letter-spacing: 3px;
  text-transform: uppercase; margin-bottom: 12px; }
.sect article { margin-bottom: 12px; }
.sect h4 { font-size: 16.5px; line-height: 1.2; margin-bottom: 3px; }
.brief { border-top: 3px solid #1a1a1a; padding-top: 10px; margin-top: 4px; }
.brief h3 { font-family: Arial, Helvetica, sans-serif; font-size: 13px; letter-spacing: 3px;
  text-transform: uppercase; margin-bottom: 10px; }
.brief ul { columns: 2; column-gap: 34px; list-style: none; }
.brief li { font-size: 13.5px; line-height: 1.45; margin-bottom: 8px; padding-left: 14px;
  position: relative; break-inside: avoid; }
.brief li::before { content: "\\25AA"; position: absolute; left: 0; color: #8a1f1f; font-size: 10px; top: 2px; }
.watch { border: 2px solid #1a1a1a; padding: 14px 18px; margin-top: 18px; }
.watch h3 { font-family: Arial, Helvetica, sans-serif; font-size: 13px; letter-spacing: 3px;
  text-transform: uppercase; margin-bottom: 8px; }
.watch li { font-size: 14px; line-height: 1.5; list-style: none; margin-bottom: 4px; }
.watch b { font-family: Arial, Helvetica, sans-serif; font-size: 12px; letter-spacing: 1px;
  text-transform: uppercase; color: #8a1f1f; }
footer { margin-top: 20px; border-top: 1px solid #c9c2b2; padding-top: 10px;
  font-family: Arial, Helvetica, sans-serif; font-size: 11px; color: #666; line-height: 1.5; }
@media print { body { background: #fff; padding: 0; } .page { box-shadow: none; border: none; } }
@media (max-width: 760px) {
  .masthead h1 { font-size: 38px; } .lead, .sections { grid-template-columns: 1fr; }
  .lead article { border-left: none; padding: 0 0 14px; } .brief ul { columns: 1; }
  .page { padding: 22px 18px; }
}
"""


def esc(text):
    return html.escape(text, quote=False)


def render():
    lead_html = []
    for story in LEAD:
        lead_html.append(
            "<article>"
            f"<div class=\"kick\">{esc(story['kicker'])}</div>"
            f"<h2>{esc(story['headline'])}</h2>"
            f"<p>{esc(story['body'])}</p>"
            f"<div class=\"src\">Sources: {esc(story['source'])}</div>"
            "</article>"
        )

    sect_html = []
    for section in SECTIONS:
        items = []
        for headline, body in section["stories"]:
            items.append(
                "<article>"
                f"<h4>{esc(headline)}</h4>"
                f"<p>{esc(body)}</p>"
                "</article>"
            )
        sect_html.append(
            "<section class=\"sect\">"
            f"<h3>{esc(section['title'])}</h3>"
            + "".join(items) +
            "</section>"
        )

    brief_html = "".join(f"<li>{esc(item)}</li>" for item in IN_BRIEF)
    watch_html = "".join(
        f"<li><b>{esc(when)}:</b> {esc(what)}</li>" for when, what in WATCH
    )

    return (
        "<!DOCTYPE html>\n"
        "<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
        f"<title>{esc(EDITION)} \u2014 {esc(DATE_LINE)}</title>\n"
        f"<style>{CSS}</style>\n</head>\n<body>\n"
        "<main class=\"page\">\n"
        "<header class=\"masthead\">\n"
        "<div class=\"kicker\">The Day in One Page</div>\n"
        "<h1>Today\u2019s News, in One Image</h1>\n"
        f"<div class=\"dateline\">{esc(DATE_LINE)} &middot; One page. The whole day.</div>\n"
        "</header>\n"
        f"<p class=\"oneline\">&ldquo;{esc(DAY_IN_ONE_LINE)}&rdquo;</p>\n"
        "<div class=\"lead\">" + "".join(lead_html) + "</div>\n"
        "<div class=\"sections\">" + "".join(sect_html) + "</div>\n"
        "<section class=\"brief\"><h3>In Brief</h3><ul>"
        + brief_html +
        "</ul></section>\n"
        "<section class=\"watch\"><h3>What to Watch Next</h3><ul>"
        + watch_html +
        "</ul></section>\n"
        f"<footer>{esc(SOURCES)}</footer>\n"
        "</main>\n</body>\n</html>\n"
    )


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "index.html")
    content = render()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    os.chmod(path, 0o644)
    print(f"Wrote {path} ({len(content.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
