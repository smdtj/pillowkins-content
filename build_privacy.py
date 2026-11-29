#!/usr/bin/env python3
"""Regenerates privacy/index.html from the app repo's docs/privacy-policy.md.
Usage: python3 build_privacy.py /path/to/snoozies-app/docs/privacy-policy.md"""
import re, html, sys
md = open(sys.argv[1]).read()
def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    t = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<em>\1</em>', t)
    t = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', t)
    t = re.sub(r'([\w.+-]+@[\w-]+\.[\w.]+)', r'<a href="mailto:\1">\1</a>', t)
    return t
out, inlist = [], False
for line in md.splitlines():
    s = line.strip()
    if s.startswith('- '):
        if not inlist: out.append('<ul>'); inlist = True
        out.append('<li>' + inline(s[2:]) + '</li>'); continue
    if inlist: out.append('</ul>'); inlist = False
    if not s: continue
    if s.startswith('# '): out.append('<h1>' + inline(s[2:]) + '</h1>')
    elif s.startswith('## '): out.append('<h2>' + inline(s[3:]) + '</h2>')
    else: out.append('<p>' + inline(s) + '</p>')
if inlist: out.append('</ul>')
page = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Pillowkins Privacy Policy</title>
<style>:root{color-scheme:light dark}body{font:17px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;max-width:720px;margin:0 auto;padding:32px 20px 64px;color:#2b2540;background:#fbf8ff}
h1{font-size:30px;line-height:1.2}h2{font-size:21px;margin-top:2em}a{color:#8a3c66}code{font-size:.92em}
@media (prefers-color-scheme:dark){body{color:#ece8f6;background:#1b1730}a{color:#f5b8d0}}</style></head><body>
''' + "\n".join(out) + "\n</body></html>\n"
open('privacy/index.html', 'w').write(page)
print("privacy/index.html written")
