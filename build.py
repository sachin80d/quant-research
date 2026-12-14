"""Build a portable, static research publication from paper.md."""
from pathlib import Path
import html
import re
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent
paper = (ROOT / "paper.md").read_text(encoding="utf-8")
md = MarkdownIt("commonmark", {"html": True}).enable("table")
math = []
def equation(match):
    i = len(math)
    math.append('<div class="equation">\\[' + html.escape(match.group(1).strip()) + '\\]</div>')
    return '\n\n<div data-math-index="' + str(i) + '"></div>\n\n'
paper = re.sub(r'(?ms)^\$\$\n(.*?)\n\$\$[ \t]*$', equation, paper)
visuals = {'framework': 620, 'iv-smile': 690, 'normalization': 480, 'pcr-direction': 410}
def figure(match):
    title, stem = match.group(1), match.group(2)
    label = html.escape(title, quote=True)
    return f'\n\n<figure><iframe title="{label}" src="assets/{stem}.html" style="height:{visuals[stem]}px" sandbox="allow-scripts" loading="lazy"></iframe><figcaption>{label} · <a href="assets/{stem}.html" target="_blank" rel="noopener">Open full view</a></figcaption></figure>\n\n'
paper = re.sub(r'(?m)^\[([^\]]+)\]\(docs/assets/(framework|iv-smile|normalization|pcr-direction)\.html\)$', figure, paper)
tokens = md.parse(paper)
toc = []
seen = set()
title = tokens[1].content if tokens and tokens[0].type == 'heading_open' else 'Delta Ripple'
for i, token in enumerate(tokens):
    if token.type != 'heading_open':
        continue
    heading = tokens[i+1].content
    slug = re.sub(r'[^a-z0-9]+', '-', heading.lower()).strip('-')
    base, n = slug, 2
    while slug in seen:
        slug = f'{base}-{n}'; n += 1
    seen.add(slug)
    token.attrSet('id', slug)
    if token.tag in ('h1','h2') and i != 0:
        toc.append(f'<a class="{token.tag}" href="#{slug}">{html.escape(heading)}</a>')
body = md.renderer.render(tokens, md.options, {})
for i, eq in enumerate(math):
    body = body.replace(f'<div data-math-index="{i}"></div>', eq)
assert len(math) >= 10, f'Expected original equations, got {len(math)}'
assert body.count('<iframe ') == 4, 'Expected all four figures'
css = """
:root{color-scheme:light;--text:#182b38;--muted:#5b6b76;--accent:#146c70;--border:#dbe4e9;--soft:#f5f8fa}
*{box-sizing:border-box}body{margin:0;background:#fff;color:var(--text);font:16px/1.74 system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}
header{border-bottom:1px solid var(--border);background:var(--soft);padding:15px 24px}header div{max-width:1180px;margin:auto;display:flex;justify-content:space-between;gap:12px;align-items:center;flex-wrap:wrap}header strong{font-size:15px;letter-spacing:.1em;text-transform:uppercase}header span{font-size:13px;color:var(--muted)}
.layout{max-width:1180px;margin:0 auto;display:grid;grid-template-columns:235px minmax(0,1fr);gap:48px;padding:36px 26px 64px}
nav{position:sticky;top:20px;align-self:start;max-height:calc(100vh - 40px);overflow:auto;padding-right:18px;border-right:1px solid var(--border);font-size:13px;line-height:1.45}nav h2{font-size:13px;text-transform:uppercase;letter-spacing:.1em;border:0;margin:0 0 12px}nav a{display:block;text-decoration:none;margin:8px 0;color:var(--muted)}nav .h1{font-weight:650;color:var(--text);margin-top:18px}nav .h2{padding-left:12px}nav a:hover{color:var(--accent);text-decoration:underline}
main{max-width:850px;min-width:0}h1,h2,h3{line-height:1.27;scroll-margin-top:18px}main>h1:first-child{font-family:Georgia,"Times New Roman",serif;font-size:clamp(32px,4.3vw,49px);letter-spacing:-.035em;margin:0 0 16px}main h1:not(:first-child){font-size:28px;margin-top:50px;border-top:2px solid var(--border);padding-top:22px}main h2{font-size:22px;margin-top:33px}main h3{font-size:17px;margin-top:24px}p{margin:0 0 17px}a{color:var(--accent)}p em{color:var(--muted)}ul{padding-left:22px}li{margin:5px 0}table{width:100%;border-collapse:collapse;font-size:14px;margin:20px 0 24px;display:block;overflow-x:auto}th,td{text-align:left;border-bottom:1px solid var(--border);padding:11px 13px;vertical-align:top}th{background:var(--soft);font-weight:650}figure{margin:22px 0;border:1px solid var(--border);border-radius:10px;overflow:hidden;background:#fff}iframe{border:0;width:100%;display:block;background:#fff}figcaption{font-size:13px;color:var(--muted);background:var(--soft);padding:10px 14px;border-top:1px solid var(--border)}.equation{overflow-x:auto;padding:14px 8px;margin:12px 0 20px;background:var(--soft);border-radius:8px}footer{max-width:1180px;margin:auto;padding:20px 26px;border-top:1px solid var(--border);font-size:13px;color:var(--muted)}:focus-visible{outline:2px solid var(--accent);outline-offset:3px}
@media(max-width:800px){.layout{display:block;padding:24px 18px}nav{position:static;border-right:0;border-bottom:1px solid var(--border);max-height:none;margin-bottom:30px;padding:0 0 14px}nav a{display:inline-block;margin:3px 8px 3px 0}nav .h2{padding-left:0}main>h1:first-child{font-size:35px}iframe{max-width:100%}}
@media print{header,nav,footer{display:none}.layout{display:block;padding:0}main{max-width:none}figure,table,.equation{break-inside:avoid}a{color:inherit}}
"""
out = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="Independent quantitative research on volatility skew, normalized credit richness and overnight NIFTY credit spreads."><title>{html.escape(title)}</title><style>{css}</style><script>window.MathJax={{tex:{{inlineMath:[['\\\\(','\\\\)']],displayMath:[['\\\\[','\\\\]']]}},options:{{skipHtmlTags:['script','noscript','style','textarea','pre','code']}}}};</script><script defer src="https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-chtml.js"></script></head><body><header><div><strong>Delta Ripple Research</strong><span>Independent working paper · December 2026</span></div></header><div class="layout"><nav aria-label="Contents"><h2>Contents</h2>{''.join(toc)}</nav><main>{body}</main></div><footer>Historical quantitative research · Not investment advice · Working draft</footer></body></html>"""
(ROOT / "docs" / "index.html").write_text(out, encoding="utf-8")
print(f"Built {len(math)} equations and {len(visuals)} visualizations.")
