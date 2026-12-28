"""Render stats.svg from the GitHub GraphQL API, counting private work the token can see."""
import json, os, sys, urllib.request
from datetime import datetime, timezone

TOKEN = os.environ["GH_TOKEN"]
OUT = sys.argv[1] if len(sys.argv) > 1 else "stats.svg"


def query(q):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": q}).encode(),
        headers={"Authorization": f"bearer {TOKEN}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as res:
        body = json.load(res)
    if "errors" in body:
        raise SystemExit(body["errors"])
    return body["data"]


viewer = query("""{viewer{login createdAt pullRequests{totalCount}
  repositories(ownerAffiliations:OWNER){totalCount}}}""")["viewer"]
first_year = int(viewer["createdAt"][:4])
this_year = datetime.now(timezone.utc).year
years = " ".join(
    f'y{y}: contributionsCollection(from:"{y}-01-01T00:00:00Z", to:"{y}-12-31T23:59:59Z")'
    "{contributionCalendar{totalContributions}}"
    for y in range(first_year, this_year + 1)
)
per_year = {
    int(k[1:]): v["contributionCalendar"]["totalContributions"]
    for k, v in query(f'{{user(login:"{viewer["login"]}"){{{years}}}}}')["user"].items()
}
active = [y for y, n in per_year.items() if n]
total = sum(per_year.values())

sizes, colors, cursor = {}, {}, None
while True:
    after = f', after:"{cursor}"' if cursor else ""
    page = query(f"""{{viewer{{repositories(first:100, isFork:false,
      ownerAffiliations:[OWNER, ORGANIZATION_MEMBER]{after}){{
      pageInfo{{hasNextPage endCursor}}
      nodes{{languages(first:20){{edges{{size node{{name color}}}}}}}}}}}}}}""")["viewer"]["repositories"]
    for repo in page["nodes"]:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            sizes[name] = sizes.get(name, 0) + edge["size"]
            colors[name] = edge["node"]["color"] or "#8b949e"
    if not page["pageInfo"]["hasNextPage"]:
        break
    cursor = page["pageInfo"]["endCursor"]

all_bytes = sum(sizes.values()) or 1
top = sorted(sizes.items(), key=lambda kv: -kv[1])[:5]
langs = [(n, s * 100 / all_bytes, colors[n]) for n, s in top]
rest = 100 - sum(p for _, p, _ in langs)
if rest > 0.05:
    langs.append(("기타", rest, "#8b949e"))

W, x = 495, 25.0
bar = ""
for i, (_, pct, _) in enumerate(langs):
    w = (W - 50) * pct / 100
    bar += f'<rect x="{x:.1f}" y="120" width="{max(w - 2, 1):.1f}" height="8" class="b{i}"/>'
    x += w
legend = ""
for i, (name, pct, _) in enumerate(langs[:5]):
    cx, cy = 25 + (i % 3) * 150, 150 + (i // 3) * 20
    legend += f'<rect x="{cx}" y="{cy - 6}" width="10" height="10" rx="3" class="b{i}"/><text x="{cx + 16}" y="{cy + 3}" class="l">{name} {pct:.1f}%</text>'
stats = [
    (f"{total:,}", "기여", f"{min(active)} – {max(active)}" if active else "-"),
    (f'{viewer["pullRequests"]["totalCount"]:,}', "Pull Request", "직접 올린 것"),
    (f'{viewer["repositories"]["totalCount"]:,}', "저장소", "비공개 포함"),
]
cells = ""
for i, (value, title, sub) in enumerate(stats):
    cx = 25 + i * 150
    cells += f'<text x="{cx}" y="64" class="v">{value}</text><text x="{cx}" y="84" class="t">{title}</text><text x="{cx}" y="100" class="s">{sub}</text>'

font = "-apple-system,BlinkMacSystemFont,'Apple SD Gothic Neo','Segoe UI','Malgun Gothic',Roboto,'Noto Sans KR','Noto Sans CJK KR',sans-serif"


def palette(card, line, ink, sub, bars):
    fills = "".join(f".b{i}{{fill:{c}}}" for i, c in enumerate(bars))
    return f".c{{fill:{card};stroke:{line}}}.h,.v,.t,.l{{fill:{ink}}}.s{{fill:{sub}}}{fills}"


light = palette("#f8f8f9", "#cdcdd1", "#111111", "#515156", ["#111111", "#515156", "#7d7d84", "#a6a6ac", "#c4c4c9", "#d8d8dc"])
dark = palette("#202225", "#2b2d31", "#ecedee", "#a3a6ac", ["#ecedee", "#b4b7bc", "#878b92", "#666a71", "#4a4d53", "#3a3d42"])
svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="195" viewBox="0 0 {W} 195">
<style>.h{{font:800 15px {font};letter-spacing:-.2px}}.v{{font:800 26px {font};letter-spacing:-.6px}}.t{{font:600 12px {font}}}.s{{font:400 11px {font}}}.l{{font:400 11px {font}}}{light}@media (prefers-color-scheme:dark){{{dark}}}</style>
<rect x="1" y="1" width="{W - 2}" height="193" rx="18" class="c"/>
<text x="25" y="31" class="h">GitHub 활동</text><text x="{W - 25}" y="31" class="s" text-anchor="end">비공개 작업 포함</text>
{cells}<clipPath id="r"><rect x="25" y="120" width="{W - 50}" height="8" rx="4"/></clipPath><g clip-path="url(#r)">{bar}</g>{legend}
</svg>
"""
with open(OUT, "w") as f:
    f.write(svg)
print(f"{OUT}: {total} contributions, {len(sizes)} languages")
