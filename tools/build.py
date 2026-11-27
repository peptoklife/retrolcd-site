"""Builds index.html from the face list below. Run: python3 tools/build.py
Face images live in img/faces/<slug>.webp (watch render) and <slug>-v1..3.webp (variants);
they are made from the real store renders on each product branch of garmin-crush-watch."""
import html, os
from urllib.parse import quote

STORE = "https://apps.garmin.com/apps/"
MAIL = "retrolcd@agentmail.to"

GROUPS = [
    ("lcd", "LCD classics", "Segment digits and backlit panels, the way digital watches looked when they were new."),
    ("data", "Goals and data", "Rings, gauges and bars for people who check their numbers all day."),
    ("easy", "Easy to read", "Huge type, high contrast and nothing you don't need."),
    ("analogue", "Analogue", "Hands, dials and a little LCD window, for when you want it to look like a watch."),
]

FACES = [
    dict(slug="retro-lcd", name="Retro LCD", group="lcd", store="710d18d2-56f3-46cf-a6a4-5957e4888141",
         store_label="Get Retro LCD Lite", edition="Free + Pro",
         tag="The one that started it: a green segment display floating over 70s sunset stripes.",
         points=["Heart rate, weather, battery and date at a glance", "Pick what each area shows, plus status icons and an HR graph",
                 "Sunset, Amber LCD and Monochrome themes in the free Lite edition"],
         pro="Pro adds more themes, your own stripe and panel colours, a night theme, digit styles and Big or Giant time.",
         variants=["Amber LCD", "Monochrome", "Pro: Berry"]),
    dict(slug="alarm-chrono", name="Alarm Chrono", group="lcd", store="f293aeb0-625d-40a9-8db0-67067121ea98",
         edition="Free",
         tag="The 1980s alarm-chronograph, with a printed faceplate and a label beside every real button.",
         points=["Big seven-segment time with seconds, day and boxed date", "Three bottom cells you choose from 15 readings",
                 "Status icons that light only when they're on"],
         variants=["Seconds ring", "24-hour", "Status icons"]),
    dict(slug="big-lcd", name="Big LCD", group="lcd", edition="Free + Pro",
         tag="Your whole screen becomes a backlit digital-watch LCD.",
         points=["Huge time, weather, sunrise and sunset, alarm", "Three ring gauges and a 4-hour graph you tap to switch",
                 "Battery days left in the status bar"],
         pro="Pro adds the other LCD colours, including AMOLED-saving negative panels.",
         variants=["Negative amber", "Blue backlight", "Negative green"]),
    dict(slug="lima-charlie", name="Lima Charlie", group="lcd", edition="Free + Pro",
         tag="Loud and clear. A rugged tactical LCD with every reading in its own window.",
         points=["MGRS grid, lat and long, wind compass", "Moon phase and second time zone", "Day tab, sunrise and sunset, battery bar"],
         pro="Pro adds camo, steel and olive dials, more LCD colours and a night-vision red mode.",
         variants=["Steel", "Woodland", "Desert"]),
    dict(slug="quad-achievements", name="Quad Achievements", group="data", edition="Free + Pro",
         tag="Four goal arcs around a big, crisp time. Close them all.",
         points=["Steps, floors, intensity, Body Battery and more", "A tick badge when a goal is done",
                 "Tap a goal to open Garmin's own screen for it"],
         pro="Pro adds themes and your own colour for each arc.",
         variants=["Neon, all done", "Sunset", "Always-on"]),
    dict(slug="cockpit", name="Cockpit", group="data", edition="Free + Pro",
         tag="An instrument panel for your day: five gauges and a live heart-rate graph.",
         points=["Body Battery, sleep, heart rate, steps, stress", "Gauges and graph coloured by your own HR zones",
                 "Tap any gauge to open Garmin's screen"],
         pro="Pro adds colour themes, accents and gauge colours.",
         variants=["Ice blue", "Lime", "Crimson"]),
    dict(slug="goal-bars", name="Goal Bars", group="data", edition="Free + Pro",
         tag="A big, plain time over three thick goal bars. Easy to read, easy to love.",
         points=["Three goals you pick, with a tick at 100%", "Tall battery gauge and a days-of-the-week row",
                 "Status icons for notifications, Bluetooth and alarms"],
         pro="Pro adds themes and your own colour for each bar.",
         variants=["Gold", "Neon", "Candy"]),
    dict(slug="full-circle", name="Full Circle", group="data", edition="Free + Pro",
         tag="One ring, every goal. It only closes when you hit them all, then glows gold for the day.",
         points=["Steps, floors, intensity minutes and distance share one ring", "Weather, battery, notifications and heart rate inside",
                 "4-hour heart-rate graph"],
         pro="Pro adds ring colour palettes and glow colours.",
         variants=["Pro: Neon", "Pro: Ocean", "Pro: Sunset"]),
    dict(slug="clear-view", name="Clear View", group="easy", store="08bddefa-6458-41ab-923c-6434cf22999a", edition="Free",
         tag="A large-print face for anyone who finds small numbers hard to read.",
         points=["The time as big as the screen allows, 11 fonts", "Yellow-on-black theme and an Extra large mode",
                 "Battery turns yellow, then red, so you see it's low without reading"],
         variants=["Yellow, 24-hour", "Extra large", "Low-vision font"]),
    dict(slug="big-weather", name="Big Weather", group="easy", edition="Free", kind="Weather app",
         tag="A large-print weather app and glance for your watch.",
         points=["Now, today, 3-day and scrollable hourly forecast", "Radar map (US)", "Big type you can read at arm's length"],
         variants=["3 days", "Hourly", "Radar"]),
    dict(slug="meridian", name="Meridian", group="analogue", edition="Free + Pro",
         tag="A clean analogue dial with a date window, weather and your data, sharp enough for a suit.",
         points=["Data fields you choose, with weather as an icon", "Day and date window at 3", "Small seconds or clean layout"],
         pro="Pro adds 10 dial colours including textured snow dials, hand styles, Roman numerals, a three-dial layout and saved looks.",
         variants=["Three dials", "Small seconds"]),
    dict(slug="diver", name="Diver", group="analogue", edition="Free",
         tag="A 1990s ana-digi dive-style face, with a sunburst dial and an arched LCD window.",
         points=["Railroad minute track with an orange 0-15 scale", "Four data fields you choose",
                 "Five dial colours and three trims, all free"],
         variants=["Black", "Green", "Graphite"]),
]


def e(s):
    return html.escape(s, quote=True)


def face_html(f, i):
    slug, name = f["slug"], f["name"]
    live = bool(f.get("store"))
    if live:
        cta = f'<a class="btn" href="{e(STORE + f["store"])}" rel="noopener">{e(f.get("store_label", "Get " + name))} free<span class="sr"> on the Connect IQ Store</span></a>'
        avail = '<span class="pill live">On the Connect IQ Store</span>'
    else:
        subj = quote(f"Tell me when {name} is out")
        body = quote("My watch model: ")
        cta = f'<a class="btn btn-quiet" href="mailto:{MAIL}?subject={subj}&amp;body={body}">Email me when it\'s out</a>'
        avail = '<span class="pill soon">Coming soon</span>'
    ed = f'<span class="pill ed">{e(f["edition"])}</span>'
    kind = f'<span class="kind">{e(f.get("kind", "Watch face"))}</span>'
    pts = "".join(f"<li>{e(p)}</li>" for p in f["points"])
    pro = f'<p class="pro"><b>Pro</b> {e(f["pro"][4:] if f["pro"].startswith("Pro ") else f["pro"])}</p>' if f.get("pro") else \
        ('<p class="pro"><b>Free</b> Every option included.</p>' if f["edition"] == "Free" else "")
    vs = ""
    for k, label in enumerate(f["variants"], 1):
        if os.path.exists(f"img/faces/{slug}-v{k}.webp"):
            vs += (f'<figure><img src="img/faces/{slug}-v{k}.webp" width="200" height="200" loading="lazy" alt="{e(name)}: {e(label)}">'
                   f'<figcaption>{e(label)}</figcaption></figure>')
    return f"""
      <article class="face" id="{slug}" aria-labelledby="{slug}-name">
        <div class="face-art">
          <img class="watch" src="img/faces/{slug}.webp" width="600" height="750" loading="lazy" alt="{e(name)} on a round watch">
          <div class="variants">{vs}</div>
        </div>
        <div class="face-copy">
          {kind}
          <h4 id="{slug}-name">{e(name)}</h4>
          <p class="tagline">{e(f["tag"])}</p>
          <div class="pills">{ed}{avail}</div>
          <ul class="points">{pts}</ul>
          {pro}
          {cta}
        </div>
      </article>"""


def picker():
    out = ""
    for f in FACES:
        out += (f'<a href="#{f["slug"]}"><img src="img/faces/{f["slug"]}.webp" width="600" height="750" alt="" loading="lazy">'
                f'<span>{e(f["name"])}</span></a>')
    return out


def groups():
    out = ""
    for gid, title, intro in GROUPS:
        fs = [f for f in FACES if f["group"] == gid]
        out += f'\n    <div class="group" id="g-{gid}">\n      <h3 class="group-title">{e(title)}</h3>\n      <p class="group-intro">{e(intro)}</p>'
        out += "".join(face_html(f, i) for i, f in enumerate(fs))
        out += "\n    </div>"
    return out


tpl = open("tools/template.html", encoding="utf-8").read()
out = tpl.replace("{{PICKER}}", picker()).replace("{{FACES}}", groups()).replace("{{COUNT}}", str(len(FACES)))
open("index.html", "w", encoding="utf-8").write(out)
print("index.html written,", len(FACES), "faces")
