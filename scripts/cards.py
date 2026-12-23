"""Render the README cards into assets/ as <name>-dark.svg and <name>-light.svg, in the HarnessRoom app's style."""
import os
from xml.sax.saxutils import escape

OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,'Noto Sans',Ubuntu,sans-serif"
MONO = "ui-monospace,'SF Mono',Menlo,Consolas,'Roboto Mono',monospace"
W, GAP = 830, 14
COL = (W - GAP) / 2
THEMES = {
    "dark": dict(side="#121315", canvas="#17181a", raised="#202225", well="#0f1011", line="#2b2d31", strong="#4a4d53",
                 ink="#ecedee", sub="#a3a6ac", select="#34373c", onselect="#ffffff", primary="#ecedee", onprimary="#111111",
                 attn="#cf3036", live="#4cc38a"),
    "light": dict(side="#e2e2e5", canvas="#eeeef0", raised="#f8f8f9", well="#e3e3e6", line="#cdcdd1", strong="#a6a6ac",
                  ink="#111111", sub="#515156", select="#111111", onselect="#ffffff", primary="#111111", onprimary="#ffffff",
                  attn="#c8141b", live="#0a6b3f"),
}
ICONS = {  # 24px line icons
    "thread": "M5 5h14v10H10l-5 4z",
    "choice": "M5 7l2 2 3-4M13 7h6M5 16l2 2 3-4M13 16h6",
    "pr": "M7 8v8M7 4a2 2 0 1 0 0 4a2 2 0 1 0 0-4M7 16a2 2 0 1 0 0 4a2 2 0 1 0 0-4M17 16a2 2 0 1 0 0 4a2 2 0 1 0 0-4M17 16v-6a3 3 0 0 0-3-3h-2",
    "term": "M5 7l5 5-5 5M12 18h7",
    "clock": "M4 12a8 8 0 1 0 16 0a8 8 0 1 0-16 0M12 7.5V12l3 2",
    "phone": "M8 3h8v18H8zM11 18h2",
    "panel": "M4 5h16v14H4zM14 5v14",
    "check": "M5 12.5l4.5 4.5L19 7",
    "split": "M12 4v5M12 9c0 4-6 3-6 8v2M12 9c0 4 6 3 6 8v2",
    "person": "M8.5 8a3.5 3.5 0 1 0 7 0a3.5 3.5 0 1 0-7 0M5 20a7 7 0 0 1 14 0",
    "find": "M5 11a6 6 0 1 0 12 0a6 6 0 1 0-12 0M20 20l-4.6-4.6",
    "up": "M12 19V5M6 11l6-6 6 6",
    "file": "M7 3h7l4 4v14H7zM14 3v4h4",
}

APP = [
    ("thread", "A thread per worker", "Every issue gets its own worker and thread,", "with a live working, waiting or done mark."),
    ("choice", "Decisions as cards", "When an agent needs me, its question comes", "with options I can answer in one click."),
    ("pr", "PRs in the chat", "I read the diff, confirm my test and merge", "without leaving the conversation."),
    ("term", "Live terminals", "I can open any agent's terminal to watch it,", "and type into it when I need to."),
    ("clock", "Schedules", "Agents start on their own at a set time and", "leave the result in the app."),
    ("phone", "Phone app", "I read reports and answer from my phone,", "end-to-end encrypted."),
    ("panel", "Herdr mods", "Panels I added to the Herdr terminal app:", "work, PRs, schedules, usage and notes."),
    ("file", "Built with", "Tauri 2, Rust and plain JavaScript.", "Made for macOS, in light and dark."),
]
AI = [
    ("person", "I test and merge", "Agents open the PRs. By default I try the", "result and merge. They never force-push."),
    ("split", "One coordinator per repo", "It plans, splits work into issues and sends", "them to workers. It never writes code."),
    ("thread", "One worker per issue", "Each has its own branch and PR, and runs in", "the background where I can steer it."),
    ("find", "Reviewed by another AI", "A fresh, read-only reviewer checks the PR,", "by default from a different tool."),
    ("up", "Model by task", "Opus or Sonnet is picked by how hard the", "task is, with a step up when one gets stuck."),
    ("file", "Shared rules and notes", "One private rules repo guides every tool.", "Notes let a fresh session take over."),
]
FEATURED = [
    ("Mascoz", "Windows", "Unity 6 · VRM · MediaPipe"),
    ("Mascoz Launcher & Publisher", "Windows", "Flutter · Dart"),
    ("Toema Prototype", "Windows", "Unity · UniTask · Addressables"),
    ("XGEN", "Windows · WebGL · Android", "Unity · Zenject · OpenCV"),
    ("Healthverse", "Android · iOS", "Unity · Agora · Cinemachine"),
    ("Narang", "Android", "Unity · AR Foundation · UGS"),
    ("Noisy Smart Kit", "WebGL · Windows", "Unity · Zenject · UniRx"),
    ("Omniverse Extensions", "Windows", "Python · Omniverse"),
]


def rect(x, y, w, h, r, fill, stroke=None):
    line = f' stroke="{stroke}"' if stroke else ""
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r:g}" fill="{fill}"{line}/>'


def text(x, y, s, size, fill, weight=400, anchor="start", extra=""):
    return f'<text x="{x:g}" y="{y:g}" font-size="{size:g}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{extra}>{escape(s)}</text>'


def icon(name, x, y, size, color):
    return (f'<path transform="translate({x:g} {y:g}) scale({size / 24:g})" d="{ICONS[name]}" fill="none" stroke="{color}" '
            'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>')


def working(cx, cy, t):
    return (f'<g transform="translate({cx:g} {cy:g})" fill="none" stroke="{t["live"]}"><circle r="2.6" fill="{t["live"]}" stroke="none"/>'
            '<circle r="5" stroke-width="1.3" opacity=".4"/><path class="spin" d="M0-5a5 5 0 0 1 5 5" stroke-width="1.6" stroke-linecap="round"/></g>')


def idle(cx, cy, color):
    return f'<circle cx="{cx:g}" cy="{cy:g}" r="3.8" fill="none" stroke="{color}" stroke-width="1.6"/>'


def pill(x, y, w, label, t, fill="none", stroke=None, color=None):
    return rect(x, y, w, 24, 12, fill, stroke) + text(x + w / 2, y + 16.5, label, 12, color or t["sub"], 600, "middle")


def write(name, height, draw):
    for theme, t in THEMES.items():
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" viewBox="0 0 {W} {height}" font-family="{FONT}">'
               "<style>.spin{animation:s 1.6s linear infinite}@keyframes s{to{transform:rotate(360deg)}}"
               "@media (prefers-reduced-motion:reduce){.spin{animation:none}}</style>"
               f"{draw(t)}</svg>\n")
        with open(os.path.join(OUT, f"{name}-{theme}.svg"), "w") as f:
            f.write(svg)


def hero(t):
    h, side = 268, 236
    out = f'<clipPath id="w"><rect x="1" y="1" width="{W - 2}" height="{h - 2}" rx="18"/></clipPath><g clip-path="url(#w)">'
    out += rect(0, 0, W, h, 0, t["canvas"]) + rect(0, 0, side, h, 0, t["side"])
    out += f'<path d="M{side}.5 0V{h}" stroke="{t["strong"]}"/><path d="M{side + 1} 58.5H{W}" stroke="{t["line"]}"/></g>'
    out += f'<rect x="1" y="1" width="{W - 2}" height="{h - 2}" rx="18" fill="none" stroke="{t["strong"]}"/>'
    out += (f'<g transform="translate(18 18) scale(1.625)"><rect width="16" height="16" rx="3.6" fill="#111111" stroke="{t["strong"]}" stroke-width=".5"/>'
            '<rect x="3" y="3" width="3" height="10" rx="1.5" fill="#f8f8f9"/><rect x="10" y="3" width="3" height="10" rx="1.5" fill="#f8f8f9"/>'
            '<circle cx="8" cy="8" r="1" fill="#4cc38a"/></g>')
    out += text(54, 38, "xowjd913", 20, t["ink"], 800, extra=' letter-spacing="-.5"')
    out += rect(12, 60, side - 24, 34, 17, t["raised"]) + icon("find", 24, 69, 16, t["sub"]) + text(48, 82, "Jump to", 13, t["sub"])
    out += text(side - 26, 82, "⌘K", 12, t["sub"], 500, "end") + text(18, 124, "Channels", 15, t["ink"], 800)
    for i, name in enumerate(["about", "harnessroom", "how-i-build", "featured-work"]):
        y, on = 134 + i * 31, i == 0
        if on:
            out += rect(8, y, side - 16, 30, 15, t["select"])
        mark = t["onselect"] if on else t["sub"]
        out += working(24, y + 15, t) if i == 1 else idle(24, y + 15, mark)
        out += text(38, y + 20, "#", 14, mark, 600) + text(51, y + 20, name, 14, t["onselect"] if on else t["ink"], 800 if on else 600)
    x = side + 24
    out += text(x, 37, "# about", 20, t["ink"], 800, extra=' letter-spacing="-.5"') + working(x + 92, 30, t) + text(x + 104, 34, "building", 12, t["sub"])
    out += rect(x, 78, 34, 34, 17, t["primary"]) + text(x + 17, 100, "x", 15, t["onprimary"], 800, "middle")
    tx = x + 46
    out += text(tx, 91, "xowjd913", 14, t["ink"], 800)
    out += text(tx, 116, "I build Unity and Windows apps, and have since 2015.", 16, t["ink"])
    out += text(tx, 140, "Now I do it with a team of AI agents,", 16, t["ink"])
    out += text(tx, 164, "in a desktop app I made to run them.", 16, t["ink"])
    cx = tx
    for label, w in [("Claude Code", 98), ("Codex", 62), ("Antigravity", 92), ("Herdr", 60)]:
        out += pill(cx, 180, w, label, t, stroke=t["strong"])
        cx += w + 6
    out += rect(x, 218, W - x - 22, 34, 17, t["raised"], t["line"]) + working(x + 18, 235, t)
    return out + text(x + 34, 239.5, "Working", 13, t["ink"], 700) + text(x + 96, 239.5, "HarnessRoom, my chat app for agent teams", 13, t["sub"])


def title(name, sub):
    def draw(t):
        return (text(2, 28, f"# {name}", 22, t["ink"], 800, extra=' letter-spacing="-.6"') + text(W - 2, 27, sub, 13, t["sub"], anchor="end")
                + f'<path d="M0 43.5H{W}" stroke="{t["strong"]}"/>')
    write(f"title-{name}", 58, draw)


def grid(items, card_h, draw_item, top=0):
    def draw(t):
        out = ""
        for i, item in enumerate(items):
            x, y = (i % 2) * (COL + GAP), top + (i // 2) * (card_h + GAP)
            out += rect(x + .5, y + .5, COL - 1, card_h - 1, 18, t["raised"], t["line"]) + draw_item(x, y, item, t)
        return out
    return draw, top + (len(items) + 1) // 2 * (card_h + GAP) - GAP


def feature(x, y, item, t):
    shape, head, *lines = item
    out = rect(x + 16, y + 18, 34, 34, 10, t["well"], t["strong"]) + icon(shape, x + 24, y + 26, 18, t["ink"])
    out += text(x + 64, y + 32, head, 16, t["ink"], 800, extra=' letter-spacing="-.2"')
    return out + "".join(text(x + 64, y + 55 + i * 20, line, 14, t["sub"]) for i, line in enumerate(lines))


def project(x, y, item, t):
    name, platform, stack = item
    out = rect(x + 16, y + 18, 34, 34, 10, t["well"], t["strong"]) + text(x + 33, y + 40.5, name[0], 15, t["ink"], 800, "middle")
    out += text(x + 64, y + 32, name, 16, t["ink"], 800, extra=' letter-spacing="-.2"')
    return out + text(x + 64, y + 53, platform, 13, t["ink"], 500) + text(x + 64, y + 73, stack, 13, t["sub"])


FLOW_H = 244


def flow(t):
    """Me -> coordinator -> one worker per issue -> reviewer, with the findings going back."""
    arrow = f'fill="none" stroke="{t["strong"]}" stroke-width="1.5"'
    head = lambda x, y, d="M-6-4L0 0L-6 4": f'<path transform="translate({x:g} {y:g})" d="{d}" {arrow} stroke-linecap="round" stroke-linejoin="round"/>'
    out = rect(.5, .5, W - 1, FLOW_H - 1, 18, t["canvas"], t["line"])
    mid, rows = 100, [48, 100, 152]

    def box(x, w, name, *subs):
        lines = "".join(text(x + w / 2, mid + 10 + i * 17, s, 12.5, t["sub"], anchor="middle") for i, s in enumerate(subs))
        return rect(x, mid - 38, w, 76, 18, t["raised"], t["strong"]) + text(x + w / 2, mid - 12, name, 15, t["ink"], 800, "middle") + lines

    out += rect(20, mid - 38, 124, 76, 18, t["primary"]) + text(82, mid - 12, "Me", 15, t["onprimary"], 800, "middle")
    out += text(82, mid + 10, "ask, decide,", 12.5, t["onprimary"], anchor="middle") + text(82, mid + 27, "test and merge", 12.5, t["onprimary"], anchor="middle")
    out += f'<path d="M144 {mid}H172" {arrow}/>' + head(174, mid) + box(178, 150, "Coordinator", "plans, splits", "and hands out")
    out += f'<path d="M328 {mid}H362" {arrow}/><path d="M362 {rows[0]}V{rows[-1]}" {arrow}/>'
    out += f'<path d="M620 {rows[0]}V{rows[-1]}" {arrow}/><path d="M620 {mid}H654" {arrow}/>' + head(656, mid)
    for y, (issue, tool, done) in zip(rows, [("Worker 1", "Claude Code", 0), ("Worker 2", "Codex", 0), ("Worker 3", "Antigravity", 1)]):
        out += f'<path d="M362 {y}H380M602 {y}H620" {arrow}/>' + head(382, y) + rect(386, y - 19, 216, 38, 19, t["raised"], t["strong"])
        out += icon("check", 398, y - 7, 14, t["sub"]) if done else working(405, y, t)
        out += text(420, y + 5, issue, 13.5, t["ink"], 700) + text(588, y + 5, tool, 12.5, t["sub"], anchor="end")
    out += box(660, 150, "Reviewer", "another AI,", "read-only")
    out += f'<path d="M735 {mid + 38}V200a12 12 0 0 1-12 12H265a12 12 0 0 1-12-12V{mid + 44}" {arrow}/>' + head(253, mid + 42, "M-4 6L0 0L4 6")
    return out + rect(428, 200, 132, 24, 12, t["canvas"], t["strong"]) + text(494, 216.5, "review findings", 12, t["sub"], 600, "middle")


os.makedirs(OUT, exist_ok=True)
write("hero", 268, hero)
title("harnessroom", "the desktop app I built to run my agents")
title("how-i-build", "a team of agents, with me in the loop")
title("featured-work", "projects I have worked on")
app, app_h = grid(APP, 92, feature)
write("app", app_h, app)
ai, ai_h = grid(AI, 92, feature, top=FLOW_H + GAP)
write("ai", ai_h, lambda t: flow(t) + ai(t))
work, work_h = grid(FEATURED, 92, project)
write("featured", work_h, work)
print("cards written")
