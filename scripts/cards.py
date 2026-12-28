"""Render the README cards into assets/ as <name>-dark.svg and <name>-light.svg, in the HarnessRoom app's style."""
import os
from xml.sax.saxutils import escape

OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
FONT = "-apple-system,BlinkMacSystemFont,'Apple SD Gothic Neo','Segoe UI','Malgun Gothic',Roboto,'Noto Sans KR','Noto Sans CJK KR',sans-serif"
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
    "check": "M5 12.5l4.5 4.5L19 7",
    "split": "M12 4v5M12 9c0 4-6 3-6 8v2M12 9c0 4 6 3 6 8v2",
    "person": "M8.5 8a3.5 3.5 0 1 0 7 0a3.5 3.5 0 1 0-7 0M5 20a7 7 0 0 1 14 0",
    "find": "M5 11a6 6 0 1 0 12 0a6 6 0 1 0-12 0M20 20l-4.6-4.6",
    "up": "M12 19V5M6 11l6-6 6 6",
    "file": "M7 3h7l4 4v14H7zM14 3v4h4",
}

APP = [
    ("split", "한 번 부탁하면 나눠서", "채널에 할 일을 쓰면 코디네이터가 나눠", "여러 워커에게 맡깁니다."),
    ("up", "어디까지 됐는지 한눈에", "일마다 작업, 리뷰, 시험, 승인, 머지 중", "어느 단계인지 보입니다."),
    ("choice", "답할 것만 모아서", "질문은 고르기 쉬운 카드로 오고, 승인은", "승인 모음에서 한꺼번에 답합니다."),
    ("pr", "앱 안에서 코드 확인과 머지", "바뀐 줄을 보고 의견을 남기고, 검사와", "충돌 상태를 확인한 뒤 머지합니다."),
    ("term", "터미널은 앱 안에", "터미널 엔진이 들어 있어서 에이전트가", "일하는 화면을 바로 열어 볼 수 있습니다."),
    ("clock", "예약", "되풀이되는 일은 정한 시각에 시작하고", "결과를 앱에 남깁니다."),
    ("phone", "폰에서도", "밖에서도 보고를 읽고 질문에 답합니다.", "대화는 종단간 암호화로 오갑니다."),
    ("file", "만든 기술", "Tauri 2, Rust, 순수 JavaScript.", "macOS용이고 라이트와 다크를 지원합니다."),
]
AI = [
    ("person", "확인과 머지는 내가", "PR은 에이전트가 올리고, 기본은 내가 직접", "써 본 뒤 머지합니다. 강제 푸시는 막습니다."),
    ("split", "채널마다 코디네이터 하나", "계획을 세우고 일을 이슈로 나눠 워커에게", "맡깁니다. 코드는 직접 쓰지 않습니다."),
    ("thread", "이슈마다 워커 하나", "각자 브랜치와 PR을 따로 두고 뒤에서", "일합니다. 도중에 방향을 바꿀 수 있습니다."),
    ("find", "리뷰는 다른 AI가", "만들지 않은 AI가 읽기 전용으로 PR을", "봅니다. 기본은 다른 회사의 도구입니다."),
    ("up", "일에 맞는 모델", "난이도에 따라 Opus나 Sonnet을 고르고,", "막히면 한 단계 올립니다."),
    ("file", "함께 쓰는 규칙과 노트", "모든 도구가 같은 규칙을 따르고, 노트를", "남겨 새 세션이 이어받습니다."),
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
    out += rect(12, 60, side - 24, 34, 17, t["raised"]) + icon("find", 24, 69, 16, t["sub"]) + text(48, 82, "이동하기", 13, t["sub"])
    out += text(side - 26, 82, "⌘K", 12, t["sub"], 500, "end") + text(18, 124, "채널", 15, t["ink"], 800)
    for i, name in enumerate(["소개", "HarnessRoom", "일하는 방식", "참여한 프로젝트"]):
        y, on = 134 + i * 31, i == 0
        if on:
            out += rect(8, y, side - 16, 30, 15, t["select"])
        mark = t["onselect"] if on else t["sub"]
        out += working(24, y + 15, t) if i == 1 else idle(24, y + 15, mark)
        out += text(38, y + 20, "#", 14, mark, 600) + text(51, y + 20, name, 14, t["onselect"] if on else t["ink"], 800 if on else 600)
    x = side + 24
    out += text(x, 37, "# 소개", 20, t["ink"], 800, extra=' letter-spacing="-.5"') + working(x + 72, 30, t) + text(x + 84, 34, "만드는 중", 12, t["sub"])
    out += rect(x, 78, 34, 34, 17, t["primary"]) + text(x + 17, 100, "x", 15, t["onprimary"], 800, "middle")
    tx = x + 46
    out += text(tx, 91, "xowjd913", 14, t["ink"], 800)
    out += text(tx, 116, "2015년부터 Unity와 Windows 앱을 만들고 있습니다.", 16, t["ink"])
    out += text(tx, 140, "지금은 여러 AI 에이전트와 한 팀으로 일하고,", 16, t["ink"])
    out += text(tx, 164, "그 팀을 굴리는 데스크톱 앱도 직접 만들어 씁니다.", 16, t["ink"])
    cx = tx
    for label, w in [("Claude Code", 98), ("Codex", 62), ("Antigravity", 92)]:
        out += pill(cx, 180, w, label, t, stroke=t["strong"])
        cx += w + 6
    out += rect(x, 218, W - x - 22, 34, 17, t["raised"], t["line"]) + working(x + 18, 235, t)
    return out + text(x + 34, 239.5, "작업 중", 13, t["ink"], 700) + text(x + 84, 239.5, "HarnessRoom, AI 코딩 에이전트에게 채팅으로 일을 맡기는 Mac 앱", 13, t["sub"])


def title(name, heading, sub):
    def draw(t):
        return (text(2, 28, f"# {heading}", 22, t["ink"], 800, extra=' letter-spacing="-.6"') + text(W - 2, 27, sub, 13, t["sub"], anchor="end")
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

    out += rect(20, mid - 38, 124, 76, 18, t["primary"]) + text(82, mid - 12, "나", 15, t["onprimary"], 800, "middle")
    out += text(82, mid + 10, "부탁하고 정하고", 12.5, t["onprimary"], anchor="middle") + text(82, mid + 27, "확인 후 머지", 12.5, t["onprimary"], anchor="middle")
    out += f'<path d="M144 {mid}H172" {arrow}/>' + head(174, mid) + box(178, 150, "코디네이터", "계획을 세우고", "일을 나눠 맡김")
    out += f'<path d="M328 {mid}H362" {arrow}/><path d="M362 {rows[0]}V{rows[-1]}" {arrow}/>'
    out += f'<path d="M620 {rows[0]}V{rows[-1]}" {arrow}/><path d="M620 {mid}H654" {arrow}/>' + head(656, mid)
    for y, (issue, tool, done) in zip(rows, [("워커 1", "Claude Code", 0), ("워커 2", "Codex", 0), ("워커 3", "Antigravity", 1)]):
        out += f'<path d="M362 {y}H380M602 {y}H620" {arrow}/>' + head(382, y) + rect(386, y - 19, 216, 38, 19, t["raised"], t["strong"])
        out += icon("check", 398, y - 7, 14, t["sub"]) if done else working(405, y, t)
        out += text(420, y + 5, issue, 13.5, t["ink"], 700) + text(588, y + 5, tool, 12.5, t["sub"], anchor="end")
    out += box(660, 150, "리뷰어", "다른 AI가", "읽기 전용으로")
    out += f'<path d="M735 {mid + 38}V200a12 12 0 0 1-12 12H265a12 12 0 0 1-12-12V{mid + 44}" {arrow}/>' + head(253, mid + 42, "M-4 6L0 0L4 6")
    return out + rect(428, 200, 132, 24, 12, t["canvas"], t["strong"]) + text(494, 216.5, "리뷰 지적 전달", 12, t["sub"], 600, "middle")


os.makedirs(OUT, exist_ok=True)
write("hero", 268, hero)
title("harnessroom", "HarnessRoom", "에이전트 팀을 굴리려고 직접 만든 데스크톱 앱")
title("how-i-build", "일하는 방식", "에이전트가 만들고, 결정은 내가 합니다")
title("featured-work", "참여한 프로젝트", "지금까지 함께 만든 것들")
app, app_h = grid(APP, 92, feature)
write("app", app_h, app)
ai, ai_h = grid(AI, 92, feature, top=FLOW_H + GAP)
write("ai", ai_h, lambda t: flow(t) + ai(t))
work, work_h = grid(FEATURED, 92, project)
write("featured", work_h, work)
print("cards written")
