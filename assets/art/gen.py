#!/usr/bin/env python3
"""Generates the NINE TAILS profile SVGs."""
import base64, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icons import ICON as LINE_ICONS
from PIL import ImageFont
_FT={}
def tw(t, size, w=600):
    k=(size,w)
    if k not in _FT: _FT[k]=ImageFont.truetype(f'/tmp/onest{w}.ttf', size)
    return _FT[k].getlength(t.replace('&amp;','&'))


B = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(B, 'out', 'assets')
os.makedirs(OUT, exist_ok=True)

def b64(path):
    with open(path, 'rb') as f:
        return base64.b64encode(f.read()).decode()

F = os.path.join(B, 'package', 'files')
FONTS = ''.join(
    f"@font-face{{font-family:'Onest';font-weight:{w};src:url(data:font/woff2;base64,{b64(os.path.join(F, f'onest-latin-{w}-normal.woff2'))}) format('woff2');}}"
    for w in (400, 600, 800))

BASE_CSS = FONTS + """
text{font-family:'Onest','Segoe UI',Inter,system-ui,sans-serif}
.mono{font-family:'JetBrains Mono','Cascadia Code',Consolas,'DejaVu Sans Mono',monospace}
@keyframes fadeUp{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:translateY(0)}}
@keyframes fadeIn{from{opacity:0}to{opacity:1}}
@keyframes twinkle{0%,100%{opacity:.15}50%{opacity:.9}}
@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}
@keyframes drift{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}
@keyframes draw{from{stroke-dashoffset:420}to{stroke-dashoffset:0}}
.draw{animation:fadeIn 1s ease-out .2s both}
@keyframes shine{0%{transform:translateX(-400px)}60%,100%{transform:translateX(1400px)}}
"""

DEFS = """
<linearGradient id="sky" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="#6A2817"/><stop offset=".45" stop-color="#140B10"/><stop offset="1" stop-color="#0D2156"/>
</linearGradient>
<linearGradient id="tail" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#FF9E8A"/><stop offset=".55" stop-color="#F3B6C8"/><stop offset="1" stop-color="#A9A6FF"/>
</linearGradient>
<linearGradient id="nameg" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#FFFFFF"/><stop offset=".6" stop-color="#FFE1D9"/><stop offset="1" stop-color="#FFB3A3"/>
</linearGradient>
<linearGradient id="card" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#ffffff" stop-opacity=".07"/><stop offset="1" stop-color="#ffffff" stop-opacity=".02"/>
</linearGradient>
<linearGradient id="edge" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="#FF9E8A" stop-opacity=".55"/><stop offset=".5" stop-color="#ffffff" stop-opacity=".08"/><stop offset="1" stop-color="#A9A6FF" stop-opacity=".55"/>
</linearGradient>
<linearGradient id="ig" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="96" y2="96"><stop offset="0" stop-color="#FF9E8A"/><stop offset="1" stop-color="#A9A6FF"/></linearGradient>
<linearGradient id="igl" gradientUnits="userSpaceOnUse" x1="2" y1="2" x2="22" y2="22"><stop offset="0" stop-color="#FF9E8A"/><stop offset=".5" stop-color="#F3B6C8"/><stop offset="1" stop-color="#A9A6FF"/></linearGradient>
<linearGradient id="shineg" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".07"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
</linearGradient>
"""

def svg(w, h, body, extra_css=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">'
            f'<style>{BASE_CSS}{extra_css}</style><defs>{DEFS}</defs>{body}</svg>')

def frame(w, h, r=28):
    """Dark glass panel with gradient edge."""
    return (f'<rect width="{w}" height="{h}" rx="{r}" fill="url(#sky)"/>'
            f'<rect width="{w}" height="{h}" rx="{r}" fill="#0b070c" opacity=".55"/>'
            f'<rect x=".75" y=".75" width="{w-1.5}" height="{h-1.5}" rx="{r-1}" stroke="url(#edge)" stroke-width="1.5"/>')

def stars(w, h, n, seed=7, avoid=None):
    rnd = random.Random(seed); out = []
    for i in range(n):
        x, y = rnd.uniform(10, w - 10), rnd.uniform(10, h - 10)
        r = rnd.choice([.6, .8, 1, 1.2, 1.6])
        d = rnd.uniform(0, 6); dur = rnd.uniform(2.5, 6)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff" '
                   f'style="animation:twinkle {dur:.1f}s ease-in-out {d:.1f}s infinite;opacity:.3"/>')
    return ''.join(out)

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

# ---------------------------------------------------------------- banner
def banner(bg=None):
    W, H = 1280, 440
    if bg:
        art = (f'<clipPath id="clipb"><rect width="{W}" height="{H}" rx="28"/></clipPath>'
               f'<g clip-path="url(#clipb)"><image href="data:image/jpeg;base64,{b64(bg)}" '
               f'width="{W}" height="{H}" preserveAspectRatio="xMidYMid slice"/>'
               f'<rect width="{W}" height="{H}" fill="url(#fadeL)"/>'
               f'{stars(700, H, 46, 3)}'
               f'<rect width="420" height="{H}" fill="url(#shineg)" style="animation:shine 9s ease-in-out 1.5s infinite"/></g>'
               f'<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="27" stroke="url(#edge)" stroke-width="1.5"/>')
    else:
        fox = b64(os.path.join(B, 'fox.webp'))
        art = (frame(W, H) + stars(W, H, 70, 3) +
               '<circle cx="1040" cy="215" r="175" fill="url(#moon)"/>'
               f'<image href="data:image/webp;base64,{fox}" x="860" y="40" width="360" height="360" style="animation:drift 6s ease-in-out infinite"/>')
    words = ['CRM systems', 'legal-tech products', 'realtime web apps', 'business automation']
    cyc = len(words) * 3
    word_css = ''.join(
        f'.w{i}{{opacity:0;animation:cyc {cyc}s linear {i*3}s infinite}}' for i in range(len(words)))
    pct = 100 / len(words)
    css = (word_css +
           f'@keyframes cyc{{0%{{opacity:0;transform:translateY(10px)}}{pct*0.12:.1f}%{{opacity:1;transform:translateY(0)}}'
           f'{pct*0.88:.1f}%{{opacity:1;transform:translateY(0)}}{pct:.1f}%{{opacity:0;transform:translateY(-10px)}}100%{{opacity:0}}}}'
           '.a1{animation:fadeUp .9s ease-out both}.a2{animation:fadeUp .9s ease-out .25s both}'
           '.a3{animation:fadeUp .9s ease-out .5s both}.a4{animation:fadeUp .9s ease-out .75s both}.a5{animation:fadeUp .9s ease-out 1s both}')
    extra_defs = ('<defs><linearGradient id="fadeL" x1="0" y1="0" x2="1" y2="0">'
                  '<stop offset="0" stop-color="#0b070c" stop-opacity=".78"/><stop offset=".45" stop-color="#0b070c" stop-opacity=".45"/>'
                  '<stop offset=".7" stop-color="#0b070c" stop-opacity="0"/></linearGradient>'
                  '<radialGradient id="moon"><stop offset="0" stop-color="#FFD9CF" stop-opacity=".55"/>'
                  '<stop offset=".6" stop-color="#FF9E8A" stop-opacity=".12"/><stop offset="1" stop-color="#FF9E8A" stop-opacity="0"/></radialGradient></defs>')
    chips = [('Warsaw, Poland', 0), ('LLM · AI, Digital &amp; Cyber Law', 1), ('TypeScript · React · PostgreSQL', 2)]
    chip_svg, x = '', 80
    widths = [44 + tw(t, 14.5) for t, _ in chips]
    for (t, i), cw in zip(chips, widths):
        chip_svg += (f'<g class="a5"><rect x="{x}" y="352" width="{cw:.0f}" height="34" rx="17" fill="#0b070c" fill-opacity=".62" stroke="#ffffff" stroke-opacity=".18"/>'
                     f'<circle cx="{x+18}" cy="369" r="4" fill="{["#FF9E8A","#A9A6FF","#3D7BFF"][i]}"/>'
                     f'<text x="{x+31}" y="374" font-size="14.5" font-weight="600" fill="#EDE6F2">{t}</text></g>')
        x += cw + 12
    cyc_text = ''.join(f'<tspan class="w{i}" x="172" fill="#8FB0FF" font-weight="600">{w}</tspan>' for i, w in enumerate(words))
    body = (extra_defs + art +
            '<g class="a1"><rect x="80" y="86" width="26" height="3" rx="1.5" fill="url(#tail)"/>'
            '<text x="118" y="92" font-size="14" font-weight="600" letter-spacing="5" fill="#FFB3A3">NINE TAILS · WEB STUDIO</text></g>'
            '<text class="a2" x="76" y="186" font-size="78" font-weight="800" letter-spacing="-1.5" fill="url(#nameg)">Ihor Butenko</text>'
            '<text class="a3" x="80" y="238" font-size="28" font-weight="600" fill="#D9D3FF">Lawyer <tspan fill="#FF9E8A">×</tspan> Full-stack Developer</text>'
            f'<g class="a4"><text x="80" y="296" font-size="23" font-weight="400" fill="#E8E2EE">I build</text>'
            f'<text y="296" font-size="23">{cyc_text}</text></g>'
            + chip_svg)
    return svg(W, H, body, css)

# ---------------------------------------------------------------- terminal
def terminal():
    W, H = 1280, 548
    L = [
        ('cmd', 'whoami'),
        ('out', '<tspan fill="#FFB3A3">Ihor Butenko</tspan> — a lawyer who ships production software'),
        ('cmd', 'cat about.json'),
        ('j', '{'),
        ('j', '  <tspan fill="#A9A6FF">"based_in"</tspan>:    <tspan fill="#FFC9BC">"Warsaw, Poland"</tspan>,'),
        ('j', '  <tspan fill="#A9A6FF">"studio"</tspan>:      <tspan fill="#FFC9BC">"NINE TAILS — CRMs, sites &amp; business tools"</tspan>,'),
        ('j', '  <tspan fill="#A9A6FF">"law"</tspan>:         [<tspan fill="#FFC9BC">"Master of Law"</tspan>, <tspan fill="#FFC9BC">"LLM in AI, Digital &amp; Cyber Law"</tspan>],'),
        ('j', '  <tspan fill="#A9A6FF">"building"</tspan>:    <tspan fill="#FFC9BC">"Legalization CRM for immigration lawyers"</tspan>,'),
        ('j', '  <tspan fill="#A9A6FF">"principles"</tspan>:  [<tspan fill="#FFC9BC">"efficiency"</tspan>, <tspan fill="#FFC9BC">"convenience"</tspan>, <tspan fill="#FFC9BC">"security"</tspan>, <tspan fill="#FFC9BC">"universality"</tspan>],'),
        ('j', '  <tspan fill="#A9A6FF">"speaks"</tspan>:      [<tspan fill="#FFC9BC">"UA"</tspan>, <tspan fill="#FFC9BC">"RU"</tspan>, <tspan fill="#FFC9BC">"EN"</tspan>, <tspan fill="#FFC9BC">"PL"</tspan>],'),
        ('j', '  <tspan fill="#A9A6FF">"after_hours"</tspan>: <tspan fill="#FFC9BC">"exploring a Rust port of Sacred Gold"</tspan>'),
        ('j', '}'),
    ]
    css, rows, y, t = '', '', 108, 0.4
    for i, (k, s) in enumerate(L):
        css += f'.l{i}{{animation:fadeIn .25s ease-out {t:.2f}s both}}'
        if k == 'cmd':
            rows += (f'<text class="mono l{i}" x="56" y="{y}" font-size="19"><tspan fill="#FF9E8A">ihor@ninetails</tspan>'
                     f'<tspan fill="#6f6680">:</tspan><tspan fill="#8FB0FF">~</tspan><tspan fill="#6f6680">$ </tspan>'
                     f'<tspan fill="#F4EEF7">{s}</tspan></text>')
            t += 0.7
        else:
            rows += f'<text class="mono l{i}" x="56" y="{y}" font-size="17.5" fill="#CFC7DA" xml:space="preserve">{s}</text>'
            t += 0.18
        y += 32 if k != 'out' else 44
    css += f'.cur{{animation:fadeIn .1s {t:.2f}s both}}.cur rect{{animation:blink 1.1s step-end infinite}}'
    rows += (f'<g class="cur"><text class="mono" x="56" y="{y+6}" font-size="19"><tspan fill="#FF9E8A">ihor@ninetails</tspan>'
             f'<tspan fill="#6f6680">:</tspan><tspan fill="#8FB0FF">~</tspan><tspan fill="#6f6680">$ </tspan></text>'
             f'<rect x="246" y="{y-12}" width="11" height="22" fill="#FF9E8A"/></g>')
    head = ('<circle cx="40" cy="40" r="7" fill="#FF6B5E"/><circle cx="64" cy="40" r="7" fill="#F4B860"/><circle cx="88" cy="40" r="7" fill="#58C77A"/>'
            f'<text class="mono" x="{W/2}" y="46" text-anchor="middle" font-size="15" fill="#8a8197">ihor@ninetails — zsh — 120×32</text>'
            f'<line x1="0" y1="70" x2="{W}" y2="70" stroke="#ffffff" stroke-opacity=".08"/>')
    return svg(W, H, frame(W, H, 22) + head + rows, css)

# ---------------------------------------------------------------- metrics strip
def metrics():
    W, H = 1280, 150
    items = [('30k+', 'lines of TypeScript, flagship CRM'), ('4', 'chat channels in one inbox'),
             ('3', 'CRM &amp; intake systems built'), ('5', 'UI languages shipped')]
    cw = (W - 3 * 20) / 4
    body, css = '', ''
    for i, (n, l) in enumerate(items):
        x = i * (cw + 20)
        css += f'.m{i}{{animation:fadeUp .8s ease-out {0.15*i:.2f}s both}}'
        body += (f'<g class="m{i}"><rect x="{x+.75}" y=".75" width="{cw-1.5}" height="{H-1.5}" rx="22" fill="#140B10"/>'
                 f'<rect x="{x+.75}" y=".75" width="{cw-1.5}" height="{H-1.5}" rx="22" fill="url(#card)" stroke="url(#edge)" stroke-width="1.5"/>'
                 f'<text x="{x+30}" y="78" font-size="50" font-weight="800" fill="url(#tail)">{n}</text>'
                 f'<text x="{x+30}" y="114" font-size="15.5" font-weight="400" fill="#CFC7DA">{l}</text></g>')
    return svg(W, H, body, css)

# ---------------------------------------------------------------- stack
def stack():
    groups = [
        ('Frontend', '#FF9E8A', ['TypeScript', 'React 19', 'Vite', 'Tailwind CSS 4', 'HTML / CSS', 'IndexedDB', 'i18n']),
        ('Backend', '#F3B6C8', ['Node.js 22', 'Express 5', 'WebSocket', 'PostgreSQL', 'SQLite', 'REST APIs', 'TOTP 2FA']),
        ('Integrations', '#C9B8FF', ['Telegram', 'WhatsApp', 'Android SMS', 'IMAP / SMTP', 'Meta Lead Ads', 'Google Sheets', 'Apps Script']),
        ('Documents &amp; AI', '#A9A6FF', ['Tesseract OCR', 'PDF.js', 'pdf-lib', 'DOCX', 'Claude Code', 'Gemini']),
        ('Ship &amp; Ops', '#8FB0FF', ['Railway', 'Netlify', 'GitHub', 'Cloudflare Turnstile', 'Google Drive backups']),
        ('Exploring', '#3D7BFF', ['Rust', 'Bevy', 'Game reverse-engineering']),
    ]
    W = 1280; pad = 40; y = 104; rows = ''
    for gi, (g, col, items) in enumerate(groups):
        rows += (f'<g style="animation:fadeUp .7s ease-out {0.12*gi:.2f}s both"><circle cx="{pad+6}" cy="{y-6}" r="6" fill="{col}"/>'
                 f'<text x="{pad+22}" y="{y}" font-size="17" font-weight="600" fill="#F4EEF7">{g}</text>')
        x = 270
        for it in items:
            w = 36 + tw(it, 15)
            rows += (f'<rect x="{x}" y="{y-25}" width="{w:.0f}" height="36" rx="18" fill="{col}" fill-opacity=".10" stroke="{col}" stroke-opacity=".45"/>'
                     f'<text x="{x+w/2:.0f}" y="{y-1}" text-anchor="middle" font-size="15" font-weight="600" fill="#EFE8F4">{it}</text>')
            x += w + 10
        rows += '</g>'
        y += 58
    H = y - 10
    head = (f'<text x="{pad}" y="58" font-size="14" font-weight="600" letter-spacing="4" fill="#FFB3A3">TECH STACK</text>'
            f'<text x="{W-pad}" y="58" text-anchor="end" font-size="14" fill="#8a8197">used in production, not just tutorials</text>')
    return svg(W, H, frame(W, H) + head + rows)

# ---------------------------------------------------------------- journey
def journey():
    W, H = 1280, 520
    edu = [('Edge Hill University', 'England, UK', 'LLM · AI, Digital &amp; Cyber Law', 'Law of AI systems, data protection, cybersecurity'),
           ('Yaroslav Mudryi National Law University', 'Kharkiv, Ukraine', 'Master of Law', '5.5 years · one of Ukraine’s leading law schools')]
    work = [('Founder · Full-stack Developer', 'NINE TAILS', 'CRMs, websites and business tools for law &amp; HR firms'),
            ('Legal Consultant', 'Poland', 'Ukrainian &amp; Polish law, incl. inheritance cases'),
            ('Recruiter', 'Recruitment agency, Poland', 'Built the team’s recruitment CRM from the inside'),
            ('Contracts Department', 'Law firm', 'Drafting and reviewing commercial contracts'),
            ('Enforcement &amp; Debt Recovery', 'Legal department', 'Enforcement proceedings and collections')]
    def col(x, title, items, kind, base_delay):
        s = f'<text x="{x}" y="64" font-size="14" font-weight="600" letter-spacing="4" fill="#FFB3A3">{title}</text>'
        y = 112
        s += f'<line x1="{x+7}" y1="{y-8}" x2="{x+7}" y2="{y + (len(items)-1)*(150 if kind=="edu" else 76)}" stroke="url(#tail)" stroke-opacity=".5" stroke-width="2"/>'
        for i, it in enumerate(items):
            d = base_delay + i * 0.15
            s += f'<g style="animation:fadeUp .7s ease-out {d:.2f}s both">'
            s += f'<circle cx="{x+7}" cy="{y-6}" r="7" fill="#140B10" stroke="{"#FF9E8A" if i==0 else "#A9A6FF"}" stroke-width="3"/>'
            if kind == 'edu':
                n, place, deg, note = it
                s += (f'<text x="{x+32}" y="{y}" font-size="21" font-weight="800" fill="#F7F1F9">{deg}</text>'
                      f'<text x="{x+32}" y="{y+30}" font-size="17" font-weight="600" fill="#D9D3FF">{n}</text>'
                      f'<text x="{x+32}" y="{y+56}" font-size="15" fill="#A79FB3">{place} · {note}</text>')
                y += 150
            else:
                role, org, note = it
                s += (f'<text x="{x+32}" y="{y}" font-size="18" font-weight="800" fill="#F7F1F9">{role} <tspan font-weight="400" fill="#FFB3A3">@ {org}</tspan></text>'
                      f'<text x="{x+32}" y="{y+26}" font-size="15" fill="#A79FB3">{note}</text>')
                y += 76
            s += '</g>'
        return s
    seal = ('<g transform="translate(64 390)"><g style="animation:fadeUp .7s ease-out .5s both">'
            '<rect width="470" height="86" rx="18" fill="#ffffff" fill-opacity=".05" stroke="#ffffff" stroke-opacity=".12"/>'
            '<text x="24" y="36" font-size="16" font-weight="600" fill="#F4EEF7">Why it matters</text>'
            '<text x="24" y="62" font-size="14.5" fill="#B9B0C6">I design software with the legal side built in: roles, audit</text>'
            '<text x="24" y="80" font-size="14.5" fill="#B9B0C6">trails, retention and DSAR flows from day one.</text></g></g>')
    return svg(W, H, frame(W, H) + col(64, 'EDUCATION', edu, 'edu', 0) + seal +
               f'<line x1="600" y1="40" x2="600" y2="{H-40}" stroke="#fff" stroke-opacity=".07"/>' +
               col(650, 'EXPERIENCE', work, 'work', 0.3))

# ---------------------------------------------------------------- project cards
def project(name, tag, desc_lines, chips, accent, icon):
    W, H = 620, 300
    d = ''.join(f'<text x="36" y="{148+i*25}" font-size="16" fill="#CFC7DA">{l}</text>' for i, l in enumerate(desc_lines))
    x, c = 36, ''
    for ch in chips:
        w = 30 + tw(ch, 13)
        c += (f'<rect x="{x}" y="236" width="{w:.0f}" height="30" rx="15" fill="{accent}" fill-opacity=".12" stroke="{accent}" stroke-opacity=".45"/>'
              f'<text x="{x+w/2:.0f}" y="256" text-anchor="middle" font-size="13" font-weight="600" fill="#EFE8F4">{ch}</text>')
        x += w + 8
    body = (f'<clipPath id="cp"><rect width="{W}" height="{H}" rx="24"/></clipPath>' + frame(W, H, 24) +
            f'<g clip-path="url(#cp)"><circle cx="{W-88}" cy="82" r="130" fill="{accent}" opacity=".08"/>'
            f'<rect width="300" height="{H}" fill="url(#shineg)" style="animation:shine 7s ease-in-out 1s infinite"/></g>'
            f'<rect x="{W-152}" y="26" width="120" height="120" rx="28" fill="#ffffff" fill-opacity=".04" stroke="{accent}" stroke-opacity=".35"/>'
            f'<g transform="translate({W-140} 38)" fill="none" stroke="url(#ig)" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" color="#FFC9BC" class="draw">{LINE_ICONS[icon]}</g>'
            f'<text x="36" y="58" font-size="13" font-weight="600" letter-spacing="3.5" fill="{accent}">{tag}</text>'
            f'<text x="36" y="102" font-size="30" font-weight="800" fill="#F7F1F9">{name}</text>'
            + d + c)
    return svg(W, H, body)

ICONDIR = '/home/claude/evilm0on/assets/icons'
ICONS = {
    'scale': '<path d="M34 8v52M14 60h40M8 22h52M18 22l-10 20a10 10 0 0 0 20 0zM50 22l-10 20a10 10 0 0 0 20 0z"/>',
    'users': '<circle cx="24" cy="20" r="10"/><path d="M6 58c0-12 8-20 18-20s18 8 18 20"/><circle cx="48" cy="24" r="8"/><path d="M46 38c8 0 16 6 16 18"/>',
    'form': '<rect x="10" y="6" width="48" height="56" rx="6"/><path d="M20 22h28M20 34h28M20 46h16"/>',
    'globe': '<circle cx="34" cy="34" r="26"/><path d="M8 34h52M34 8c10 10 10 42 0 52M34 8c-10 10-10 42 0 52"/>',
    'sword': '<path d="M50 8l10 0 0 10-30 30-10-10zM18 38l12 12M10 58l12-12M14 44l10 10"/>',
    'cast': '<rect x="6" y="12" width="56" height="38" rx="6"/><path d="M24 60h20M34 50v10"/><circle cx="34" cy="31" r="7"/>',
}

def footer():
    W, H = 1280, 380
    art = b64(os.path.join(B, 'moon2.jpg'))
    body = ('<defs><linearGradient id="fadeF" x1="0" y1="0" x2="1" y2="0">'
            '<stop offset="0" stop-color="#0b070c" stop-opacity=".6"/><stop offset=".55" stop-color="#0b070c" stop-opacity=".2"/>'
            '<stop offset=".75" stop-color="#0b070c" stop-opacity="0"/></linearGradient>'
            f'<clipPath id="clipf"><rect width="{W}" height="{H}" rx="28"/></clipPath></defs>'
            f'<g clip-path="url(#clipf)"><image href="data:image/jpeg;base64,{art}" width="{W}" height="{H}" preserveAspectRatio="xMidYMid slice"/>'
            f'<rect width="{W}" height="{H}" fill="url(#fadeF)"/>{stars(700, H, 30, 11)}</g>'
            f'<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="27" stroke="url(#edge)" stroke-width="1.5"/>'
            '<g style="animation:fadeUp .9s ease-out both"><text x="72" y="140" font-size="40" font-weight="800" fill="url(#nameg)">Got a process that lives</text>'
            '<text x="72" y="190" font-size="40" font-weight="800" fill="url(#nameg)">in spreadsheets?</text></g>'
            '<text x="72" y="238" font-size="20" fill="#D9D3FF" style="animation:fadeUp .9s ease-out .3s both">Let’s turn it into a product your team actually enjoys using.</text>'
            '<g style="animation:fadeUp .9s ease-out .6s both"><rect x="72" y="270" width="26" height="3" rx="1.5" fill="url(#tail)"/>'
            '<text x="110" y="277" font-size="14" font-weight="600" letter-spacing="5" fill="#FFB3A3">NINE TAILS · WARSAW</text></g>')
    return svg(W, H, body)

if __name__ == '__main__':
    import sys
    bg = sys.argv[1] if len(sys.argv) > 1 else None
    files = {'banner.svg': banner(bg), 'terminal.svg': terminal(), 'metrics.svg': metrics(),
             'stack.svg': stack(), 'journey.svg': journey(), 'footer.svg': footer()}
    projects = {
        'p-legal.svg': project('Legalization CRM', 'FLAGSHIP · NINE TAILS',
            ['Runs an immigration law firm end to end: from the', 'first messenger lead to the residence card. Cases,',
             'deadlines, filings, payments, client portal, GDPR.'], ['TypeScript', 'React', 'PostgreSQL', 'WebSocket'], '#FF9E8A', 'legal'),
        'p-moonspace.svg': project('MOONSPACE', 'RECRUITMENT CRM',
            ['Realtime multi-user CRM for a recruitment agency:', 'offline queue, server-side permissions, 2FA, and', 'Telegram / WhatsApp / SMS / email in one inbox.'],
            ['Node.js', 'React', 'IndexedDB', 'TOTP'], '#C9B8FF', 'moonspace'),
        'p-intake.svg': project('Intake &amp; Case Registry', 'NGO · UKRAINE',
            ['Request intake, case database and statistics for a', 'Ukrainian public organisation. Two-way sync with', 'Google Sheets, shared PostgreSQL on Railway.'],
            ['Apps Script', 'Sheets', 'PostgreSQL', 'Netlify'], '#F3B6C8', 'intake'),
        'p-jobs.svg': project('Multilingual Job Board', 'HR · POLAND',
            ['70+ live vacancies in five languages, search-first', 'layout, salary calculator and one-tap WhatsApp /', 'Telegram contact for candidates.'],
            ['HTML', 'CSS', 'JavaScript', '5 languages'], '#8FB0FF', 'jobs'),
        'p-sacred.svg': project('sacred1rust', 'AFTER HOURS · RUST',
            ['Studying how a classic action-RPG, Sacred Gold,', 'can live again on modern hardware: a Rust + Bevy', 'engine workspace based on OpenSacred.'],
            ['Rust', 'Bevy', 'Reverse engineering'], '#3D7BFF', 'sacred'),
        'p-stream.svg': project('Stream Overlay Packs', 'CREATOR TOOLS',
            ['Full overlay kits for Twitch, YouTube, Kick, TikTok', 'and more: alerts, goal bars, chat boxes, webcam', 'frames, tickers and Starting / BRB / Ending scenes.'],
            ['OBS', 'Streamlabs', 'Twitch', 'YouTube', 'Kick', 'TikTok Live'], '#FFB3A3', 'stream'),
    }
    files.update(projects)
    for n, s in files.items():
        with open(os.path.join(OUT, n), 'w') as f:
            f.write(s)
        print(n, len(s) // 1024, 'KB')

# ---------------------------------------------------------------- game preview
def game_preview():
    W, H = 1280, 380
    fox = b64('/home/claude/evilm0on/play/fox.webp')
    xs, py = [190, 480, 770, 1060], 238
    D = 11  # seconds per loop
    def plat(x, i):
        w = 170
        rim = 'url(#tail)'
        return (f'<path d="M{x-w/2} {py} L{x+w/2} {py} L{x+w*.28} {py+30} L{x+w*.08} {py+60} L{x-w*.1} {py+46} L{x-w*.3} {py+26} Z" fill="#07050a"/>'
                f'<ellipse cx="{x}" cy="{py}" rx="{w/2}" ry="14" fill="#0d0910" stroke="{rim}" stroke-width="2.2"/>'
                + (f'<text x="{x}" y="{py+44}" text-anchor="middle" font-size="13" font-weight="600" fill="#FFB3A3">{"FINISH" if i==3 else i}</text>' if i else ''))
    path = f'M{xs[0]} {py} ' + ' '.join(f'Q{(xs[i]+xs[i+1])/2} {py-190} {xs[i+1]} {py}' for i in range(3))
    kt = '0;.16;.24;.42;.50;.68;.76;.96;1'
    kp = '0;0;.3333;.3333;.6667;.6667;1;1;1'
    caps = [('Jump in 3 seconds', 0, 16), ('3.01 s  ·  PERFECT  ·  next: 5 seconds', 24, 42),
            ('4.98 s  ·  GREAT  ·  next: 2 seconds', 50, 68), ('Clean run  ·  3 of 3', 76, 96)]
    css = ''
    capsvg = ''
    for i, (t, a, b) in enumerate(caps):
        css += (f'@keyframes c{i}{{0%,{max(0,a-.1)}%{{opacity:0}}{a+2}%,{b-1}%{{opacity:1}}{b+1}%,100%{{opacity:0}}}}'
                f'.c{i}{{opacity:0;animation:c{i} {D}s linear infinite}}')
        capsvg += f'<text class="c{i}" x="{W/2}" y="104" text-anchor="middle" font-size="34" font-weight="800" fill="url(#nameg)">{t}</text>'
    css += f'@keyframes ff{{0%{{opacity:0}}2%,95%{{opacity:1}}99%,100%{{opacity:0}}}}.fx{{animation:ff {D}s linear infinite}}'
    css += '@keyframes pulse{0%,100%{opacity:.85}50%{opacity:1}}.play{animation:pulse 2.4s ease-in-out infinite}'
    skyimg = b64('/home/claude/evilm0on/play/sky.jpg')
    body = (f'<clipPath id="clipg"><rect width="{W}" height="{H}" rx="28"/></clipPath>'
            f'<g clip-path="url(#clipg)"><image href="data:image/jpeg;base64,{skyimg}" width="{W}" height="{H}" preserveAspectRatio="xMaxYMid slice"/>'
            f'<rect width="{W}" height="{H}" fill="#0b070c" opacity=".45"/>{stars(W, H, 40, 21)}</g>'
            f'<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="27" stroke="url(#edge)" stroke-width="1.5"/>'
            + ''.join(plat(x, i) for i, x in enumerate(xs)) + capsvg +
            '<text x="64" y="46" font-size="13" font-weight="600" letter-spacing="4" fill="#FFB3A3">FOX JUMP · A TINY TIMING GAME</text>'
            f'<g class="fx"><g><animateMotion dur="{D}s" repeatCount="indefinite" path="{path}" keyPoints="{kp}" keyTimes="{kt}" calcMode="linear"/>'
            f'<image href="data:image/webp;base64,{fox}" x="-68" y="-104" width="136" height="107"/></g></g>'
            '<g class="play"><rect x="986" y="318" width="250" height="44" rx="22" fill="#FF9E8A"/>'
            '<path d="M1012 330 L1012 350 L1029 340 Z" fill="#140B10"/>'
            '<text x="1124" y="347" text-anchor="middle" font-size="17" font-weight="800" fill="#140B10">PLAY FOX JUMP</text></g>'
            '<text x="64" y="349" font-size="15" fill="#CFC7DA">See a number from 1 to 5, count it in your head, press twice. ±0.05 s to land. 3 platforms in a row.</text>')
    return svg(W, H, body, css)

if __name__ == '__main__':
    with open(os.path.join(OUT, 'game.svg'), 'w') as f:
        f.write(game_preview())
    print('game.svg written')

# ---------------------------------------------------------------- ask your firm
def ask_panel():
    W, H = 1280, 770
    css = ''
    def fade(cls, d):
        return f'.{cls}{{animation:fadeUp .6s ease-out {d:.2f}s both}}'
    body = frame(W, H) + stars(W, 200, 30, 33)
    body += ('<g class="h1"><rect x="64" y="58" width="26" height="3" rx="1.5" fill="url(#tail)"/>'
             '<text x="102" y="64" font-size="14" font-weight="600" letter-spacing="5" fill="#FFB3A3">ASK YOUR FIRM · PRIVATE BY DESIGN</text></g>'
             '<text class="h2" x="62" y="128" font-size="52" font-weight="800" fill="#F7F1F9">Ask <tspan fill="url(#tail)">your firm.</tspan></text>'
             '<text class="h3" x="64" y="166" font-size="17" fill="#CFC7DA">Staff ask plain questions about today’s work, deadlines and accounting. The answer is put together</text>'
             '<text class="h3" x="64" y="190" font-size="17" fill="#CFC7DA">by the firm’s own server, only from what the asker is cleared to see. No AI model reads client data.</text>')
    css += fade('h1', 0) + fade('h2', .15) + fade('h3', .3)
    # ---- left: the conversation
    L = 64
    body += (f'<rect x="{L}" y="226" width="560" height="420" rx="22" fill="#0b070c" fill-opacity=".55" stroke="#ffffff" stroke-opacity=".10"/>'
             f'<g class="q1"><rect x="{L+24}" y="250" width="236" height="38" rx="19" fill="#3D7BFF"/>'
             f'<text x="{L+142}" y="275" text-anchor="middle" font-size="15.5" font-weight="600" fill="#fff">What’s burning today?</text></g>'
             f'<text class="a1" x="{L+24}" y="324" font-size="21" font-weight="800" fill="#F7F1F9">3 cases need action today.</text>')
    css += fade('q1', .6) + fade('a1', 1.2)
    rows = [('Case A-104', 'Legal stay ends · client must file', 'overdue 3 d', '#FF6B5E'),
            ('Case A-117', 'Stamp duty 440 PLN for the application', 'overdue 2 d', '#FF6B5E'),
            ('Case A-121', 'Conflict of interest waiting for a decision', 'decide', '#F4B860')]
    y = 344
    for i, (who, what, tag, col) in enumerate(rows):
        tw_ = 22 + tw(tag, 12.5)
        body += (f'<g class="r{i}"><rect x="{L+24}" y="{y}" width="512" height="50" rx="12" fill="#ffffff" fill-opacity=".045"/>'
                 f'<text x="{L+42}" y="{y+21}" font-size="14.5" font-weight="800" fill="#8FB0FF">{who}</text>'
                 f'<text x="{L+42}" y="{y+40}" font-size="13.5" fill="#CFC7DA">{what}</text>'
                 f'<rect x="{L+520-tw_}" y="{y+14}" width="{tw_:.0f}" height="24" rx="12" fill="{col}" fill-opacity=".16"/>'
                 f'<text x="{L+520-tw_/2:.0f}" y="{y+31}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{col}">{tag}</text></g>')
        css += fade(f'r{i}', 1.5 + i * .18)
        y += 58
    body += (f'<g class="q2"><rect x="{L+24}" y="{y+8}" width="268" height="38" rx="19" fill="#3D7BFF"/>'
             f'<text x="{L+158}" y="{y+33}" text-anchor="middle" font-size="15.5" font-weight="600" fill="#fff">Show me client PESEL 9…</text></g>'
             f'<g class="a2"><rect x="{L+24}" y="{y+58}" width="512" height="56" rx="12" fill="#3D7BFF" fill-opacity=".10" stroke="#3D7BFF" stroke-opacity=".4"/>'
             f'<text x="{L+42}" y="{y+80}" font-size="14.5" font-weight="800" fill="#F7F1F9">PESEL •••••••••••  ·  not shown in answers</text>'
             f'<text x="{L+42}" y="{y+100}" font-size="13.5" fill="#CFC7DA">Identity numbers open only inside the case, for roles cleared to see documents.</text></g>')
    css += fade('q2', 2.4) + fade('a2', 2.9)
    # ---- right: the layers
    R = 660
    layers = [('Identity', 'Password, TOTP two-factor, brute-force lock, bot check'),
              ('Role', 'Eight roles. The server, not the screen, decides every read and write'),
              ('Scope', 'You see your cases and your team’s. Cases never mix'),
              ('Document wall', 'Passport, PESEL, records and scans only for cleared roles'),
              ('Answer filter', 'ID numbers are cut from answers, briefings, alerts, file names'),
              ('AI air gap', 'Answers are computed by the CRM’s own code, never by an AI model')]
    body += f'<text x="{R}" y="248" font-size="14" font-weight="600" letter-spacing="4" fill="#FFB3A3">SIX LAYERS BETWEEN A QUESTION AND THE DATA</text>'
    y = 268
    for i, (t, d) in enumerate(layers):
        last = i == len(layers) - 1
        col = '#3D7BFF' if last else ['#FF9E8A', '#FFB3A3', '#F3B6C8', '#C9B8FF', '#A9A6FF'][i]
        body += (f'<g class="l{i}"><rect x="{R}" y="{y}" width="556" height="56" rx="14" fill="{col}" fill-opacity="{.14 if last else .07}" stroke="{col}" stroke-opacity="{.7 if last else .35}"/>'
                 f'<rect x="{R+14}" y="{y+12}" width="32" height="32" rx="9" fill="{col}" fill-opacity=".18"/>'
                 f'<text x="{R+30}" y="{y+33}" text-anchor="middle" font-size="15" font-weight="800" fill="{col}">{i+1}</text>'
                 f'<text x="{R+60}" y="{y+24}" font-size="16" font-weight="800" fill="#F7F1F9">{t}</text>'
                 f'<text x="{R+60}" y="{y+44}" font-size="13.5" fill="#CFC7DA">{d}</text></g>')
        css += fade(f'l{i}', .8 + i * .22)
        y += 64
    # flow strip
    y += 10
    steps = [('Question', '#FF9E8A'), ('Your clearance', '#F3B6C8'), ('Firm server', '#A9A6FF'), ('Filtered answer', '#8FB0FF')]
    x = R
    for i, (t, col) in enumerate(steps):
        w = 24 + tw(t, 13.5)
        body += (f'<g class="f{i}"><rect x="{x}" y="{y}" width="{w:.0f}" height="30" rx="15" fill="{col}" fill-opacity=".12" stroke="{col}" stroke-opacity=".5"/>'
                 f'<text x="{x+w/2:.0f}" y="{y+20}" text-anchor="middle" font-size="13.5" font-weight="600" fill="#EFE8F4">{t}</text></g>')
        css += fade(f'f{i}', 2.3 + i * .15)
        x += w
        if i < len(steps) - 1:
            body += f'<path class="f{i}" d="M{x+6} {y+15} H{x+18} M{x+14} {y+10} L{x+19} {y+15} L{x+14} {y+20}" stroke="#8a8197" stroke-width="1.6" fill="none" stroke-linecap="round"/>'
            x += 26
    body += (f'<g class="fx2"><rect x="{R}" y="{y+40}" width="190" height="30" rx="15" fill="none" stroke="#8a8197" stroke-opacity=".7" stroke-dasharray="4 4"/>'
             f'<text x="{R+95}" y="{y+60}" text-anchor="middle" font-size="13.5" font-weight="600" fill="#8a8197">External AI model</text>'
             f'<path d="M{R+204} {y+48} l14 14 M{R+218} {y+48} l-14 14" stroke="#FF6B5E" stroke-width="2.2" stroke-linecap="round"/>'
             f'<text x="{R+232}" y="{y+60}" font-size="13.5" fill="#CFC7DA">never receives client data</text></g>')
    css += fade('fx2', 3.0)
    body += f'<text x="{W-64}" y="{H-26}" text-anchor="end" font-size="12.5" fill="#8a8197">Concept and security model by Ihor Butenko · shown with made-up demo data</text>'
    return svg(W, H, body, css)

if __name__ == '__main__':
    with open(os.path.join(OUT, 'ask.svg'), 'w') as f:
        f.write(ask_panel())
    print('ask.svg written')

# ---------------------------------------------------------------- ask your firm: product mockup (promo style)
import math
def ask_mockup():
    W, H = 1280, 1110
    D = 15.0  # loop, seconds
    def win(cls, a, b, fade=.35, extra=''):
        """visible from a to b seconds of the loop"""
        pa, pb = a / D * 100, b / D * 100
        fa, fb = max(0, pa - fade / D * 100), min(100, pb + fade / D * 100)
        return (f'@keyframes k{cls}{{0%,{fa:.2f}%{{opacity:0;transform:translateY(8px)}}{pa:.2f}%,{pb:.2f}%{{opacity:1;transform:none}}'
                f'{fb:.2f}%,100%{{opacity:0;transform:translateY(-4px)}}}}.{cls}{{opacity:0;animation:k{cls} {D}s linear infinite;{extra}}}')
    css = ''
    body = (f'<rect width="{W}" height="{H}" rx="28" fill="#120a10"/>'
            f'<rect width="{W}" height="{H}" rx="28" fill="url(#askglow)"/>'
            f'<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="27" stroke="url(#edge)" stroke-width="1.5"/>'
            '<defs><radialGradient id="askglow" cx=".5" cy=".42" r=".55"><stop offset="0" stop-color="#3D7BFF" stop-opacity=".16"/><stop offset="1" stop-color="#3D7BFF" stop-opacity="0"/></radialGradient>'
            '<linearGradient id="wordg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FF9E8A"/><stop offset=".55" stop-color="#E3A6C8"/><stop offset="1" stop-color="#8FA0FF"/></linearGradient>'
            '<radialGradient id="orbcore" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#3D7BFF" stop-opacity=".35"/><stop offset=".7" stop-color="#3D7BFF" stop-opacity=".06"/><stop offset="1" stop-color="#3D7BFF" stop-opacity="0"/></radialGradient>'
            '<linearGradient id="rimg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FF9E8A"/><stop offset=".5" stop-color="#C9A6E8"/><stop offset="1" stop-color="#8FA0FF"/></linearGradient>'
            '<filter id="blur18" x="-30%" y="-80%" width="160%" height="260%"><feGaussianBlur stdDeviation="18"/></filter></defs>')
    # heading
    body += ('<text x="640" y="150" text-anchor="middle" font-size="96" font-weight="800" letter-spacing="-2" fill="#F7F1F9">Ask</text>'
             '<text x="640" y="250" text-anchor="middle" font-size="96" font-weight="800" letter-spacing="-2" fill="url(#wordg)">your firm.</text>'
             '<text x="640" y="304" text-anchor="middle" font-size="19" fill="#CFC7DA">Ctrl+K finds a client by name, phone or document and opens any section.</text>'
             '<text x="640" y="332" text-anchor="middle" font-size="19" fill="#CFC7DA">The summary and the briefing answer the questions of the day. Shown here with demo data.</text>')
    # orb: fibonacci sphere, projected, shaded by depth
    cxo, cyo, R, N = 640, 500, 118, 520
    dots = ''
    tilt = .45
    for i in range(N):
        y = 1 - (i / (N - 1)) * 2; r = math.sqrt(1 - y * y); th = math.pi * (3 - math.sqrt(5)) * i
        x, z = math.cos(th) * r, math.sin(th) * r
        y2 = y * math.cos(tilt) - z * math.sin(tilt); z2 = y * math.sin(tilt) + z * math.cos(tilt)
        if z2 < -0.15: continue
        t = (x + 1) / 2
        col = (int(255 * (1 - t) + 143 * t), int(158 * (1 - t) + 160 * t), int(138 * (1 - t) + 255 * t))
        a = .25 + .75 * (z2 + .15) / 1.15
        dots += f'<circle cx="{cxo + x * R:.1f}" cy="{cyo + y2 * R:.1f}" r="{1.3 + 1.1 * (z2 + 1) / 2:.2f}" fill="rgb{col}" opacity="{a:.2f}"/>'
    # orb motion: slow turn always; shrink and spin faster while thinking (3.3s-5s), swell while speaking
    pt0, pt1, ps0, ps1 = 3.3 / D * 100, 5.0 / D * 100, 5.0 / D * 100, 7.4 / D * 100
    css += (f'@keyframes orbspin{{from{{transform:rotate(0deg)}}to{{transform:rotate(360deg)}}}}'
            f'.orbspin{{transform-origin:{cxo}px {cyo}px;animation:orbspin 24s linear infinite}}'
            f'@keyframes orbmode{{0%,{pt0-1:.2f}%{{transform:scale(1)}}{pt0+1:.2f}%,{pt1-1:.2f}%{{transform:scale(.82)}}'
            f'{ps0+1.5:.2f}%{{transform:scale(1.08)}}{ps0+4:.2f}%{{transform:scale(.98)}}{ps0+6.5:.2f}%{{transform:scale(1.07)}}{ps0+9:.2f}%{{transform:scale(.99)}}{ps1:.2f}%,100%{{transform:scale(1)}}}}'
            f'.orbmode{{transform-origin:{cxo}px {cyo}px;animation:orbmode {D}s ease-in-out infinite}}'
            f'@keyframes orbthink{{from{{transform:rotate(0deg)}}to{{transform:rotate(720deg)}}}}'
            f'@keyframes ring{{0%{{opacity:.0;transform:scale(1)}}10%{{opacity:.55}}100%{{opacity:0;transform:scale(1.7)}}}}')
    rings = ''
    for k in range(3):
        t0 = 5.2 + k * .7
        css += f'@keyframes rg{k}{{0%,{t0/D*100:.2f}%{{opacity:0;transform:scale(1)}}{t0/D*100+.6:.2f}%{{opacity:.5}}{(t0+1.4)/D*100:.2f}%,100%{{opacity:0;transform:scale(1.75)}}}}.rg{k}{{transform-origin:{cxo}px {cyo}px;opacity:0;animation:rg{k} {D}s ease-out infinite}}'
        rings += f'<circle class="rg{k}" cx="{cxo}" cy="{cyo}" r="{R+6}" fill="none" stroke="url(#rimg)" stroke-width="2"/>'
    body += (f'<circle cx="{cxo}" cy="{cyo}" r="{R*1.9}" fill="url(#orbcore)"/>' + rings +
             f'<g class="orbmode"><g class="orbspin">{dots}</g></g>')
    # status / question / answer (all centred under the orb)
    body += f'<text class="s_idle" x="640" y="672" text-anchor="middle" font-size="15" fill="#8a8197">Ask a question or pick one below</text>'
    css += win('s_idle', 0, 2.4) + win('s_idle2', 13.6, 15.4)
    body += f'<text class="s_idle2" x="640" y="672" text-anchor="middle" font-size="15" fill="#8a8197">Ask a question or pick one below</text>'
    q = 'What’s burning today?'; qw = 36 + tw(q, 15)
    body += (f'<g class="s_q"><rect x="{640-qw/2:.0f}" y="648" width="{qw:.0f}" height="36" rx="18" fill="#3D7BFF"/>'
             f'<text x="640" y="671" text-anchor="middle" font-size="15" font-weight="600" fill="#fff">{q}</text></g>')
    css += win('s_q', 2.9, 13.2)
    body += '<text class="s_think" x="640" y="722" text-anchor="middle" font-size="15" fill="#E9DDF0">Looking through cases, deadlines and payments…</text>'
    css += win('s_think', 3.3, 4.9, fade=.2)
    lines = [('Three cases are burning today.', 726, 24), ('Most urgent: case A-104, the legal stay ended 3 days ago.', 756, 19)]
    for i, (t, yy, fs) in enumerate(lines):
        body += f'<text class="s_w{i}" x="640" y="{yy}" text-anchor="middle" font-size="{fs}" font-weight="{800 if i == 0 else 600}" fill="{"#F7F1F9" if i == 0 else "#E4DDF0"}">{t}</text>'
        css += win(f's_w{i}', 5.1 + i * .9, 13.2, fade=.25)
    # answer card
    cx0, cy0, cw = 300, 774, 680
    rows = [('Case A-104', 'Legal stay ended · client must file now', 'overdue 3 d', '#FF7A6E'),
            ('Case A-117', 'Stamp duty 440 PLN for the application', 'overdue 2 d', '#FF7A6E'),
            ('Case A-121', 'Conflict of interest waiting for a decision', 'decide', '#F4B860')]
    card = (f'<rect x="{cx0}" y="{cy0}" width="{cw}" height="178" rx="18" fill="#1a1016" stroke="#ffffff" stroke-opacity=".10"/>'
            f'<text x="{cx0+22}" y="{cy0+32}" font-size="16" font-weight="800" fill="#F7F1F9">Burning today: 3</text>'
            f'<text x="{cx0+cw-22}" y="{cy0+32}" text-anchor="end" font-size="12.5" fill="#8a8197">From the summary · every case has an owner</text>')
    body += f'<g class="s_card">{card}'
    for i, (who, what, tag, col) in enumerate(rows):
        yy = cy0 + 46 + i * 42; tw_ = 22 + tw(tag, 12)
        body += (f'<g class="s_r{i}"><rect x="{cx0+14}" y="{yy}" width="{cw-28}" height="36" rx="10" fill="#ffffff" fill-opacity=".04"/>'
                 f'<text x="{cx0+30}" y="{yy+23}" font-size="14" font-weight="800" fill="#8FB0FF">{who}</text>'
                 f'<text x="{cx0+130}" y="{yy+23}" font-size="13.5" fill="#CFC7DA">{what}</text>'
                 f'<rect x="{cx0+cw-28-tw_:.0f}" y="{yy+7}" width="{tw_:.0f}" height="22" rx="11" fill="{col}" fill-opacity=".16"/>'
                 f'<text x="{cx0+cw-28-tw_/2:.0f}" y="{yy+22}" text-anchor="middle" font-size="12" font-weight="700" fill="{col}">{tag}</text></g>')
        css += win(f's_r{i}', 7.6 + i * .25, 13.2, fade=.2)
    body += '</g>'
    css += win('s_card', 7.4, 13.2)
    # chips
    chips = ['What’s burning today?', 'Deadlines this week', 'Briefing: case A-104', 'Who owes us?']
    widths = [30 + tw(c, 13.5) for c in chips]; total = sum(widths) + 10 * (len(chips) - 1); x = 640 - total / 2
    for i, (c, w) in enumerate(zip(chips, widths)):
        hl = ' class="chip0"' if i == 0 else ''
        body += (f'<g{hl}><rect x="{x:.0f}" y="958" width="{w:.0f}" height="34" rx="17" fill="#ffffff" fill-opacity=".04" stroke="#ffffff" stroke-opacity=".14"/>'
                 f'<text x="{x+w/2:.0f}" y="980" text-anchor="middle" font-size="13.5" fill="#DCD3E6">{c}</text></g>')
        x += w + 10
    css += (f'.chip0 rect{{animation:chip0hl {D}s linear infinite}}@keyframes chip0hl{{0%,{1.9/D*100:.2f}%{{stroke:#ffffff;stroke-opacity:.14}}'
            f'{2.1/D*100:.2f}%,{2.9/D*100:.2f}%{{stroke:#3D7BFF;stroke-opacity:1}}{3.2/D*100:.2f}%,100%{{stroke:#ffffff;stroke-opacity:.14}}}}')
    # input bar with a glowing rim
    ix, iy, iw, ih = 300, 1010, 680, 58
    body += (f'<rect x="{ix+40}" y="{iy+ih-6}" width="{iw-80}" height="22" rx="11" fill="url(#rimg)" opacity=".55" filter="url(#blur18)"/>'
             f'<rect x="{ix}" y="{iy}" width="{iw}" height="{ih}" rx="29" fill="#120a10" stroke="url(#rimg)" stroke-width="1.6"/>'
             f'<circle cx="{ix+30}" cy="{iy+27}" r="7" stroke="#8a8197" stroke-width="2" fill="none"/><path d="M{ix+35} {iy+32} l5 5" stroke="#8a8197" stroke-width="2" stroke-linecap="round"/>'
             f'<text class="ph" x="{ix+52}" y="{iy+35}" font-size="15.5" fill="#8a8197">e.g. what’s burning today?</text>'
             f'<rect x="{ix+iw-112}" y="{iy+18}" width="46" height="22" rx="6" fill="none" stroke="#ffffff" stroke-opacity=".2"/>'
             f'<text x="{ix+iw-89}" y="{iy+33}" text-anchor="middle" font-size="11" font-weight="600" fill="#8a8197" class="mono">Ctrl K</text>'
             f'<circle cx="{ix+iw-32}" cy="{iy+29}" r="19" fill="#ffffff" fill-opacity=".08"/>'
             f'<path d="M{ix+iw-32} {iy+37} V{iy+21} M{ix+iw-38} {iy+27} L{ix+iw-32} {iy+21} L{ix+iw-26} {iy+27}" stroke="#CFC7DA" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    body += f'<text x="640" y="{H-14}" text-anchor="middle" font-size="12" fill="#6f6680">Demo data · answers are computed by the CRM itself, client data never reaches an AI model · concept by Ihor Butenko</text>'
    return svg(W, H, body, css)


# ---------------------------------------------------------------- ask your firm: the six layers
def ask_layers():
    W, H = 1280, 450
    layers = [('Identity', ['Password, TOTP two-factor,', 'brute-force lock and a bot check']),
              ('Role', ['Eight roles. The server, not the screen,', 'decides every read and write']),
              ('Scope', ['You see your cases and your team’s.', 'Cases never mix']),
              ('Document wall', ['Passport, PESEL, records and scans', 'only for roles cleared to see them']),
              ('Answer filter', ['ID numbers are cut from answers,', 'briefings, alerts and file names']),
              ('AI air gap', ['Answers are computed by the CRM’s', 'own code, never by an AI model'])]
    css = ''
    body = frame(W, H)
    body += ('<text x="64" y="64" font-size="14" font-weight="600" letter-spacing="4" fill="#FFB3A3">SIX LAYERS BETWEEN A QUESTION AND THE DATA</text>'
             '<text x="64" y="96" font-size="16" fill="#CFC7DA">Every answer is built only from what the person asking is cleared to see.</text>')
    cw, ch = 372, 112
    for i, (t, d) in enumerate(layers):
        x = 64 + (i % 3) * (cw + 18); y = 122 + (i // 3) * (ch + 16)
        last = i == 5
        col = '#3D7BFF' if last else ['#FF9E8A', '#FFB3A3', '#F3B6C8', '#C9B8FF', '#A9A6FF'][i]
        css += f'.ly{i}{{animation:fadeUp .6s ease-out {0.15*i:.2f}s both}}'
        body += (f'<g class="ly{i}"><rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="16" fill="{col}" fill-opacity="{.13 if last else .06}" stroke="{col}" stroke-opacity="{.7 if last else .32}"/>'
                 f'<rect x="{x+18}" y="{y+18}" width="34" height="34" rx="10" fill="{col}" fill-opacity=".18"/>'
                 f'<text x="{x+35}" y="{y+41}" text-anchor="middle" font-size="16" font-weight="800" fill="{col}">{i+1}</text>'
                 f'<text x="{x+66}" y="{y+40}" font-size="17" font-weight="800" fill="#F7F1F9">{t}</text>'
                 f'<text x="{x+18}" y="{y+76}" font-size="14" fill="#CFC7DA">{d[0]}</text><text x="{x+18}" y="{y+96}" font-size="14" fill="#CFC7DA">{d[1]}</text></g>')
    y = 122 + 2 * (ch + 16) + 14
    steps = [('Question', '#FF9E8A'), ('Your clearance', '#F3B6C8'), ('Firm server', '#A9A6FF'), ('Filtered answer', '#8FB0FF')]
    x = 64
    for i, (t, col) in enumerate(steps):
        w = 28 + tw(t, 14)
        body += (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="32" rx="16" fill="{col}" fill-opacity=".12" stroke="{col}" stroke-opacity=".5"/>'
                 f'<text x="{x+w/2:.0f}" y="{y+21}" text-anchor="middle" font-size="14" font-weight="600" fill="#EFE8F4">{t}</text>')
        x += w
        if i < 3:
            body += f'<path d="M{x+8} {y+16} H{x+22} M{x+17} {y+11} L{x+22} {y+16} L{x+17} {y+21}" stroke="#8a8197" stroke-width="1.6" fill="none" stroke-linecap="round"/>'
            x += 30
    x += 40
    body += (f'<rect x="{x}" y="{y}" width="176" height="32" rx="16" fill="none" stroke="#8a8197" stroke-opacity=".7" stroke-dasharray="4 4"/>'
             f'<text x="{x+88}" y="{y+21}" text-anchor="middle" font-size="14" font-weight="600" fill="#8a8197">External AI model</text>'
             f'<path d="M{x+190} {y+9} l14 14 M{x+204} {y+9} l-14 14" stroke="#FF7A6E" stroke-width="2.2" stroke-linecap="round"/>'
             f'<text x="{x+216}" y="{y+21}" font-size="14" fill="#CFC7DA">never receives client data</text>')
    return svg(W, H, body, css)

if __name__ == '__main__':
    with open(os.path.join(OUT, 'ask.svg'), 'w') as f:
        f.write(ask_mockup())
    with open(os.path.join(OUT, 'ask-layers.svg'), 'w') as f:
        f.write(ask_layers())
    print('ask mockup + layers written')

# ---------------------------------------------------------------- ask your firm: the catalogue of questions
def ask_catalog():
    W, H = 1280, 640
    groups = [
        ('Today', 'Summary', '#FF9E8A', ['What’s burning today?', 'What is overdue?', 'Which dates need checking?', 'What came in this week?']),
        ('Deadlines', 'Deadline engine', '#FFB3A3', ['Deadlines this week', 'What’s due in case A-104?', 'Next step in this case', 'Filings without a deadline']),
        ('Cases', 'Case board', '#F3B6C8', ['Open cases by stage', 'Cases standing still 14 days', 'Cases with no manager', 'Waiting for the lawyer’s check']),
        ('Team', 'Load &amp; handover', '#C9B8FF', ['Who is overloaded?', 'Hand over a manager’s cases', 'What did we promise the client?', 'Conflicts of interest to decide']),
        ('Money', 'Payments', '#A9A6FF', ['Who owes us?', 'What comes in this week?', 'Overdue by currency', 'Stamp duties still unpaid']),
        ('Find &amp; brief', 'Ctrl+K · briefing', '#8FB0FF', ['Find a client by name or phone', 'Find by passport or PESEL *', 'Briefing before a call', 'The month in numbers']),
    ]
    css = ''
    body = frame(W, H)
    body += ('<text x="64" y="64" font-size="14" font-weight="600" letter-spacing="4" fill="#FFB3A3">THE CATALOGUE · 24 QUESTIONS IN 6 GROUPS</text>'
             '<text x="64" y="104" font-size="30" font-weight="800" fill="#F7F1F9">Plain questions, <tspan fill="url(#tail)">exact answers.</tspan></text>'
             '<text x="64" y="134" font-size="16" fill="#CFC7DA">Each question is a ready, tested recipe over the firm’s own records. Asked in any wording, it lands on the same recipe.</text>')
    cw, gx, gy = 372, 18, 18
    for gi, (g, src, col, qs) in enumerate(groups):
        x = 64 + (gi % 3) * (cw + gx); y = 162 + (gi // 3) * (210 + gy)
        css += f'.cg{gi}{{animation:fadeUp .6s ease-out {0.12*gi:.2f}s both}}'
        body += (f'<g class="cg{gi}"><rect x="{x}" y="{y}" width="{cw}" height="210" rx="18" fill="{col}" fill-opacity=".05" stroke="{col}" stroke-opacity=".3"/>'
                 f'<circle cx="{x+24}" cy="{y+28}" r="6" fill="{col}"/>'
                 f'<text x="{x+40}" y="{y+34}" font-size="17" font-weight="800" fill="#F7F1F9">{g}</text>'
                 f'<text x="{x+cw-20}" y="{y+34}" text-anchor="end" font-size="12.5" fill="#8a8197">from {src}</text>')
        for qi, q in enumerate(qs):
            yy = y + 52 + qi * 38
            body += (f'<rect x="{x+16}" y="{yy}" width="{cw-32}" height="30" rx="15" fill="#ffffff" fill-opacity=".045" stroke="#ffffff" stroke-opacity=".09"/>'
                     f'<text x="{x+32}" y="{yy+20}" font-size="14" fill="#E4DDF0">{q}</text>')
        body += '</g>'
    body += '<text x="64" y="618" font-size="13" fill="#8a8197">* only for roles cleared to see identity documents. Every answer respects the role and the cases of the person who asks.</text>'
    return svg(W, H, body, css)

# ---------------------------------------------------------------- ask your firm: how a question finds its answer
def ask_engine():
    W, H = 1280, 960
    css = ''
    body = frame(W, H)
    body += ('<text x="64" y="64" font-size="14" font-weight="600" letter-spacing="4" fill="#FFB3A3">HOW A QUESTION FINDS ITS ANSWER · NO AI IN THE LOOP</text>'
             '<text x="64" y="104" font-size="30" font-weight="800" fill="#F7F1F9">Matched by words. <tspan fill="url(#tail)">Answered by records.</tspan></text>'
             '<text x="64" y="134" font-size="16" fill="#CFC7DA">The question is matched to a recipe from the catalogue. The data never goes anywhere to be “understood”.</text>')
    steps = [
        ('You ask', '#FF9E8A', ['Type or tap a question,', 'in your own words.'], '“who still owes us?”'),
        ('Intent match', '#FFB3A3', ['Keywords and synonyms pick', 'one of 24 recipes.'], 'owes · unpaid → money.late'),
        ('Your scope only', '#F3B6C8', ['The server has already given', 'you only your cases.'], 'case manager · 12 cases'),
        ('Fixed formula', '#C9B8FF', ['A pre-written count runs', 'on those records.'], 'due passed, not fully paid'),
        ('Clean answer', '#8FB0FF', ['ID numbers are cut, the reply', 'is filled into a template.'], '“1 600 PLN overdue”'),
    ]
    sw, gap, y0 = 214, 14, 166
    for i, (t, col, d, ex) in enumerate(steps):
        x = 64 + i * (sw + gap)
        css += f'.st{i}{{animation:fadeUp .6s ease-out {0.18*i:.2f}s both}}'
        body += (f'<g class="st{i}"><rect x="{x}" y="{y0}" width="{sw}" height="214" rx="18" fill="{col}" fill-opacity=".06" stroke="{col}" stroke-opacity=".35"/>'
                 f'<rect x="{x+18}" y="{y0+18}" width="36" height="36" rx="11" fill="{col}" fill-opacity=".2"/>'
                 f'<text x="{x+36}" y="{y0+42}" text-anchor="middle" font-size="17" font-weight="800" fill="{col}">{i+1}</text>'
                 f'<text x="{x+18}" y="{y0+82}" font-size="17" font-weight="800" fill="#F7F1F9">{t}</text>'
                 f'<text x="{x+18}" y="{y0+108}" font-size="13.5" fill="#CFC7DA">{d[0]}</text>'
                 f'<text x="{x+18}" y="{y0+127}" font-size="13.5" fill="#CFC7DA">{d[1]}</text>'
                 f'<rect x="{x+14}" y="{y0+150}" width="{sw-28}" height="48" rx="10" fill="#0b070c" fill-opacity=".6" stroke="#ffffff" stroke-opacity=".08"/>'
                 f'<text x="{x+sw/2}" y="{y0+179}" text-anchor="middle" font-size="11.5" fill="#E9DDF0">{ex}</text></g>')
        if i < 4:
            ax = x + sw + 1
            body += f'<path class="st{i}" d="M{ax} {y0+107} h12 M{ax+7} {y0+102} l5 5 l-5 5" stroke="#8a8197" stroke-width="1.6" fill="none" stroke-linecap="round"/>'
    # three boxes: no match / never leaves / where it runs
    by = 410
    boxes = [
        ('If nothing matches', '#F4B860', ['The CRM says it has no recipe for that,', 'shows the closest ready questions', 'and stops. It never guesses and never', 'forwards the question anywhere.']),
        ('Never leaves the firm', '#FF7A6E', ['Client names, passports and PESEL', 'Case files, scans and chats', 'Payments and the firm’s accounts', 'The questions themselves']),
        ('Where the answer is made', '#7EE2A8', ['On the firm’s own server and in your', 'browser, from the part of the base you', 'are cleared to see. The same question', 'always gives the same, checkable answer.']),
    ]
    bw = 372
    for i, (t, col, lines) in enumerate(boxes):
        x = 64 + i * (bw + 18)
        css += f'.bx{i}{{animation:fadeUp .6s ease-out {0.9+0.15*i:.2f}s both}}'
        body += (f'<g class="bx{i}"><rect x="{x}" y="{by}" width="{bw}" height="172" rx="18" fill="{col}" fill-opacity=".06" stroke="{col}" stroke-opacity=".4"/>'
                 f'<circle cx="{x+26}" cy="{by+30}" r="6" fill="{col}"/>'
                 f'<text x="{x+42}" y="{by+36}" font-size="17" font-weight="800" fill="#F7F1F9">{t}</text>')
        for k, l in enumerate(lines):
            if i == 1:
                body += (f'<path d="M{x+22} {by+66+k*26} l8 8 M{x+30} {by+66+k*26} l-8 8" stroke="{col}" stroke-width="2" stroke-linecap="round"/>'
                         f'<text x="{x+42}" y="{by+75+k*26}" font-size="14" fill="#E4DDF0">{l}</text>')
            else:
                body += f'<text x="{x+22}" y="{by+75+k*24}" font-size="14" fill="#E4DDF0">{l}</text>'
        body += '</g>'
    # comparison table
    ty = 616
    rows = [('Client data is sent to an AI provider', 'often', 'never'),
            ('An answer can be invented', 'yes', 'no: every number is a count of real records'),
            ('Same question, same answer', 'not always', 'always'),
            ('Respects who may see what', 'depends on setup', 'enforced by the server, per role and case'),
            ('ID numbers can appear in a reply', 'yes', 'no: cut out before display')]
    body += (f'<text x="64" y="{ty+6}" font-size="14" font-weight="600" letter-spacing="4" fill="#FFB3A3">COMPARED WITH A TYPICAL AI CHAT ASSISTANT</text>'
             f'<rect x="64" y="{ty+24}" width="1152" height="{44+len(rows)*48}" rx="18" fill="#0b070c" fill-opacity=".5" stroke="#ffffff" stroke-opacity=".1"/>'
             f'<text x="88" y="{ty+54}" font-size="13" font-weight="600" fill="#8a8197">WHAT MATTERS</text>'
             f'<text x="640" y="{ty+54}" font-size="13" font-weight="600" fill="#8a8197">AI CHAT ASSISTANT</text>'
             f'<text x="852" y="{ty+54}" font-size="13" font-weight="600" fill="#FFB3A3">ASK YOUR FIRM</text>')
    for i, (q, a, b) in enumerate(rows):
        y = ty + 68 + i * 48
        css += f'.tr{i}{{animation:fadeIn .5s ease-out {1.4+0.12*i:.2f}s both}}'
        body += (f'<g class="tr{i}"><line x1="80" y1="{y}" x2="1200" y2="{y}" stroke="#ffffff" stroke-opacity=".07"/>'
                 f'<text x="88" y="{y+30}" font-size="15" fill="#E4DDF0">{q}</text>'
                 f'<text x="640" y="{y+30}" font-size="15" fill="#A79FB3">{a}</text>'
                 f'<circle cx="860" cy="{y+25}" r="9" fill="#7EE2A8" fill-opacity=".18"/><path d="M855 {y+25} l3.5 3.5 l6.5 -7" stroke="#7EE2A8" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<text x="878" y="{y+30}" font-size="15" font-weight="600" fill="#F7F1F9">{b}</text></g>')
    return svg(W, H, body, css)

if __name__ == '__main__':
    with open(os.path.join(OUT, 'ask-catalog.svg'), 'w') as f:
        f.write(ask_catalog())
    with open(os.path.join(OUT, 'ask-engine.svg'), 'w') as f:
        f.write(ask_engine())
    print('catalogue + engine written')

# ---------------------------------------------------------------- the four principles
import re as _re
def _lucide(n):
    s = open(f'/home/claude/build/lucide/package/icons/{n}.svg').read()
    return ''.join(_re.findall(r'<(?:path|circle|rect|line|polyline)[^>]*/>', s))
def principles():
    W, H = 1280, 600
    items = [
        ('Efficiency', 'zap', '#FF9E8A', ['Work moves without waiting:', 'the system does the routine.'],
         ['Realtime sync for the team', 'Tasks made from deadlines', 'Answers in one second']),
        ('Convenience', 'mouse-pointer-click', '#F3B6C8', ['Everything a person needs,', 'one click or one key away.'],
         ['One inbox for four channels', 'Ctrl+K finds anything', 'Menus per role, offline mode']),
        ('Security', 'shield-check', '#A9A6FF', ['Each person sees exactly', 'what their work needs.'],
         ['Roles checked by the server', 'ID numbers cut from outputs', 'No client data sent to AI']),
        ('Universality', 'layers', '#8FB0FF', ['One solid core that adapts', 'to any firm and any device.'],
         ['Legal, HR and NGO systems', 'Five interface languages', 'Desktop, phone, any host']),
    ]
    css = ''
    body = frame(W, H)
    body += ('<text x="640" y="66" text-anchor="middle" font-size="14" font-weight="600" letter-spacing="5" fill="#FFB3A3">FOUR PRINCIPLES · EQUAL WEIGHT</text>'
             '<text x="640" y="116" text-anchor="middle" font-size="40" font-weight="800" fill="#F7F1F9">Efficient. Convenient. <tspan fill="url(#tail)">Secure. Universal.</tspan></text>'
             '<text x="640" y="150" text-anchor="middle" font-size="16.5" fill="#CFC7DA">None of them is traded for another. Together they give the people who use my systems the best conditions to work.</text>')
    cw, gx, y0 = 273, 20, 186
    for i, (t, ic, col, lead, pts) in enumerate(items):
        x = 64 + i * (cw + gx)
        css += f'.pr{i}{{animation:fadeUp .7s ease-out {0.15*i:.2f}s both}}'
        body += (f'<g class="pr{i}"><rect x="{x}" y="{y0}" width="{cw}" height="330" rx="20" fill="{col}" fill-opacity=".06" stroke="{col}" stroke-opacity=".38"/>'
                 f'<rect x="{x+22}" y="{y0+22}" width="56" height="56" rx="16" fill="{col}" fill-opacity=".14"/>'
                 f'<g transform="translate({x+34} {y0+34}) scale(1.3333)" fill="none" stroke="{col}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{_lucide(ic)}</g>'
                 f'<circle cx="{x+cw-30}" cy="{y0+38}" r="4" fill="#FF8A3D"/>'
                 f'<text x="{x+22}" y="{y0+116}" font-size="23" font-weight="800" fill="#F7F1F9">{t}</text>'
                 f'<text x="{x+22}" y="{y0+146}" font-size="14.5" fill="#E4DDF0">{lead[0]}</text>'
                 f'<text x="{x+22}" y="{y0+166}" font-size="14.5" fill="#E4DDF0">{lead[1]}</text>'
                 f'<line x1="{x+22}" y1="{y0+190}" x2="{x+cw-22}" y2="{y0+190}" stroke="#ffffff" stroke-opacity=".09"/>')
        for k, p in enumerate(pts):
            yy = y0 + 220 + k * 34
            body += (f'<path d="M{x+24} {yy-5} l4 4 l7 -8" stroke="{col}" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                     f'<text x="{x+44}" y="{yy}" font-size="13.5" fill="#CFC7DA">{p}</text>')
        body += '</g>'
    # equal-weight scale under the cards
    by = 548
    css += '.eq{animation:fadeIn .8s ease-out .8s both}'
    body += f'<g class="eq"><line x1="{64+cw/2}" y1="{by}" x2="{64+3*(cw+gx)+cw/2}" y2="{by}" stroke="#FFB3A3" stroke-width="2" stroke-opacity=".45"/>'
    for i in range(4):
        cxp = 64 + i * (cw + gx) + cw / 2
        body += f'<line x1="{cxp}" y1="{y0+330}" x2="{cxp}" y2="{by}" stroke="#ffffff" stroke-opacity=".15" stroke-dasharray="3 4"/><circle cx="{cxp}" cy="{by}" r="6" fill="#140B10" stroke="url(#tail)" stroke-width="2"/>'
        if i < 3:
            body += (f'<rect x="{cxp + (cw+gx)/2 - 13}" y="{by-11}" width="26" height="22" rx="11" fill="#140B10" stroke="#FFB3A3" stroke-opacity=".45"/>'
                     f'<text x="{cxp + (cw+gx)/2}" y="{by+5}" text-anchor="middle" font-size="15" font-weight="800" fill="#FFB3A3">=</text>')
    body += '</g>'
    return svg(W, H, body, css)

if __name__ == '__main__':
    with open(os.path.join(OUT, 'principles.svg'), 'w') as f:
        f.write(principles())
    print('principles written')
