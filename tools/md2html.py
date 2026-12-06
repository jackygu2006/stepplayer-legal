#!/usr/bin/env python3
import re, pathlib, html

LANGS = {
    '': ('Privacy Policy', 'zh-CN'),
    '.en': ('Privacy Policy', 'en'),
    '.zh-Hant': ('隱私權政策', 'zh-Hant'),
    '.ja': ('プライバシーポリシー', 'ja'),
}
TERMS = {
    '': ('使用条款', 'zh-CN'),
    '.en': ('Terms of Use', 'en'),
    '.zh-Hant': ('使用條款', 'zh-Hant'),
    '.ja': ('利用規約', 'ja'),
}

def inline(t):
    t = html.escape(t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'`(.+?)`', r'<code>\1</code>', t)
    t = re.sub(r'\[(.+?)\]\((.+?)\)',
               r'<a href="\2" target="_blank" rel="noopener">\1</a>', t)
    return t

def convert(md):
    out, i = [], 0
    lines = md.split('\n')
    table, para = [], []

    def flush_para():
        nonlocal para
        if para:
            out.append('<p>' + inline(' '.join(para)) + '</p>')
            para = []

    def flush_table():
        nonlocal table
        if not table:
            return
        head, body = table[0], table[1:]
        rows = ['<thead><tr>' + ''.join(f'<th>{inline(c)}</th>' for c in head) + '</tr></thead>']
        if body:
            rows.append('<tbody>')
            for r in body:
                rows.append('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>')
            rows.append('</tbody>')
        out.append('<div class="table-wrap"><table>' + ''.join(rows) + '</table></div>')
        table = []

    for raw in lines:
        line = raw.rstrip()
        t = line.strip()

        if t.startswith('|'):
            flush_para()
            cells = [c.strip() for c in t.split('|')[1:]]
            if cells and cells[-1] == '':
                cells.pop()
            if all(re.fullmatch(r':?-{2,}:?', c) for c in cells):
                continue
            table.append(cells)
            continue
        flush_table()

        if not t:
            flush_para()
            continue
        if t in ('---', '***'):
            flush_para()
            out.append('<hr>')
            continue
        if t.startswith('#'):
            flush_para()
            lvl = len(t) - len(t.lstrip('#'))
            out.append(f'<h{min(lvl,4)}>{inline(t[lvl:].strip())}</h{min(lvl,4)}>')
            continue
        if t.startswith('> '):
            flush_para()
            out.append(f'<blockquote>{inline(t[2:])}</blockquote>')
            continue
        m = re.match(r'^[-*]\s+(.*)$', t)
        if m:
            flush_para()
            out.append(f'<li>{inline(m.group(1))}</li>')
            continue
        m = re.match(r'^(\d+)\.\s+(.*)$', t)
        if m:
            flush_para()
            out.append(f'<li>{inline(m.group(2))}</li>')
            continue
        para.append(t)

    flush_para()
    flush_table()

    # wrap consecutive <li> into <ul>
    result, buf = [], []
    for b in out:
        if b.startswith('<li>'):
            buf.append(b)
        else:
            if buf:
                result.append('<ul>' + ''.join(buf) + '</ul>')
                buf = []
            result.append(b)
    if buf:
        result.append('<ul>' + ''.join(buf) + '</ul>')
    return '\n'.join(result)

TEMPLATE = '''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Step Player</title>
<style>
:root {{
  --brand:#E4572E; --ink:#14161A; --muted:#6B7280;
  --bg:#F7F5F2; --card:#FFFFFF; --line:#EDE9E3;
}}
@media (prefers-color-scheme: dark) {{
  :root {{ --ink:#F3F1EE; --muted:#A1A6AF; --bg:#121417; --card:#1B1E23; --line:#2A2F36; }}
}}
* {{ box-sizing:border-box; }}
body {{
  margin:0; background:var(--bg); color:var(--ink);
  font:16px/1.75 -apple-system,BlinkMacSystemFont,"Segoe UI","Hiragino Sans",
       "Noto Sans CJK SC",sans-serif;
  -webkit-font-smoothing:antialiased;
}}
.wrap {{ max-width:760px; margin:0 auto; padding:32px 20px 80px; }}
header {{ display:flex; align-items:center; gap:12px; margin-bottom:28px; }}
.logo {{
  width:44px;height:44px;border-radius:12px;flex:none;
  background:linear-gradient(135deg,#FF966C,#BA3212);
  display:grid;place-items:center;color:#fff;font-weight:800;font-size:20px;
}}
.brand {{ font-weight:800;font-size:18px;line-height:1.2; }}
.brand small {{ display:block;font-weight:400;font-size:12px;color:var(--muted); }}
nav {{ display:flex;flex-wrap:wrap;gap:8px;margin-bottom:24px; }}
nav a {{
  font-size:12.5px;padding:6px 12px;border-radius:999px;text-decoration:none;
  color:var(--muted);border:1px solid var(--line);background:var(--card);
}}
nav a.active {{ background:var(--brand);border-color:var(--brand);color:#fff; }}
main {{
  background:var(--card);border:1px solid var(--line);border-radius:18px;
  padding:28px 24px;
}}
h1 {{ font-size:26px;line-height:1.3;margin:0 0 18px; }}
h2 {{
  font-size:18px;margin:30px 0 10px;padding-left:11px;position:relative;
}}
h2::before {{
  content:"";position:absolute;left:0;top:.35em;width:3px;height:1.05em;
  background:var(--brand);border-radius:2px;
}}
h3 {{ font-size:15.5px;margin:20px 0 8px; }}
p,li {{ font-size:14.5px; }}
ul {{ padding-left:22px; }}
li {{ margin:5px 0; }}
a {{ color:var(--brand); }}
code {{
  font-family:ui-monospace,Menlo,monospace;font-size:13px;
  background:rgba(228,87,46,.09);color:var(--brand);
  padding:1px 5px;border-radius:5px;
}}
blockquote {{
  margin:14px 0;padding:12px 16px;border-left:3px solid var(--brand);
  background:rgba(228,87,46,.06);border-radius:0 10px 10px 0;color:var(--muted);
  font-size:13.5px;
}}
hr {{ border:none;border-top:1px solid var(--line);margin:26px 0; }}
.table-wrap {{ overflow-x:auto;margin:14px 0; }}
table {{ border-collapse:collapse;width:100%;font-size:13px; }}
th,td {{ border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top; }}
th {{ background:rgba(228,87,46,.08);font-weight:700;white-space:nowrap; }}
footer {{ margin-top:26px;text-align:center;font-size:12px;color:var(--muted); }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div class="logo">≡</div>
    <div class="brand">Step Player<small>{subtitle}</small></div>
  </header>
  <nav>{nav}</nav>
  <main>
{body}
  </main>
  <footer>© 2026 Jacky Gu · support@stepplayer.app</footer>
</div>
</body>
</html>
'''

def build_nav(active_doc, active_suffix, active_label):
    items = []
    docs = [
        ('privacy-policy', 'Privacy', {'': '中文', '.zh-Hant': '繁體', '.en': 'EN', '.ja': '日本語'}),
        ('terms', 'Terms', {'': '中文', '.zh-Hant': '繁體', '.en': 'EN', '.ja': '日本語'}),
    ]
    for doc, _label, suffixes in docs:
        for suffix, name in suffixes.items():
            href = f'{doc}{suffix}.html'
            active = (doc == active_doc and suffix == active_suffix)
            cls = ' class="active"' if active else ''
            items.append(f'<a href="{href}"{cls}>{name}</a>')
    return ''.join(items)

for doc, meta in [('privacy-policy', LANGS), ('terms', TERMS)]:
    for suffix, (title, lang) in meta.items():
        md_path = pathlib.Path(f'{doc}{suffix}.md')
        if not md_path.exists():
            continue
        body = convert(md_path.read_text())
        subtitle = 'Privacy Policy' if doc == 'privacy-policy' else 'Terms of Use'
        out = TEMPLATE.format(
            lang=lang, title=title, subtitle=subtitle,
            nav=build_nav(doc, suffix, title), body=body,
        )
        pathlib.Path(f'{doc}{suffix}.html').write_text(out)
        print('wrote', f'{doc}{suffix}.html')
