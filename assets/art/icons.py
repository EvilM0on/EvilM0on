# NINE TAILS line icons, 96x96 box. Each one says what the project is at a glance, with the geometric fox mark inside.
def fox_head(cx, cy, s=1.0):
    """Geometric fox mask, unit box 40x36 centred on (cx, cy)."""
    g = f'<g transform="translate({cx-20*s:.1f} {cy-18*s:.1f}) scale({s})">'
    p = ['M5 1 L14 12 H26 L35 1 L35.5 15 L40 22 L27 27 L20 35 L13 27 L0 22 L4.5 15 Z',
         'M9 7 L12.5 12.5', 'M31 7 L27.5 12.5', 'M4.5 15 L13 21 M35.5 15 L27 21',
         'M13 18.2 Q15.5 16.6 18 18.6', 'M27 18.2 Q24.5 16.6 22 18.6', 'M13 27 L20 24.5 L27 27']
    g += ''.join(f'<path d="{d}" vector-effect="non-scaling-stroke"/>' for d in p)
    return g + '<path d="M18 31.2 H22 L20 34 Z" fill="currentColor" stroke="none"/></g>'

DOT = lambda x, y, r=1.8: f'<circle cx="{x}" cy="{y}" r="{r}" fill="currentColor" stroke="none"/>'

ICON = {
 # residence card with the fox as the photo, approved by a stamp
 'legal': '<rect x="8" y="20" width="76" height="54" rx="9"/>'
          '<rect x="16" y="30" width="28" height="34" rx="5"/>' + fox_head(30, 47, .58) +
          '<path d="M52 36 H74 M52 46 H70 M52 56 H64"/>'
          '<circle cx="74" cy="72" r="14" fill="#140B10"/><path d="M67.5 72 l4.5 4.5 l8.5 -9"/>',
 # a team: a person and the fox, under a crescent moon
 'moonspace': '<circle cx="26" cy="46" r="10"/><path d="M8 84 Q8 64 26 64 Q44 64 44 84"/>'
              + fox_head(68, 44, .72) + '<path d="M50 84 Q50 66 68 66 Q86 66 86 84"/>'
              '<path d="M80 6 A12 12 0 1 0 90 22 A9 9 0 1 1 80 6 Z"/>',
 # clipboard with a fox-ear clip and a checklist
 'intake': '<rect x="18" y="20" width="60" height="68" rx="9"/>'
           '<path d="M34 24 L37 9 L45 17 H51 L59 9 L62 24 Z"/>'
           '<path d="M29 42 l5 5 l8 -9 M50 42 H67"/><path d="M29 58 l5 5 l8 -9 M50 58 H67"/><path d="M29 74 l5 5 l8 -9 M50 74 H62"/>',
 # briefcase whose handle is a pair of fox ears, with a globe for the languages
 'jobs': '<rect x="8" y="36" width="64" height="46" rx="8"/>'
         '<path d="M26 36 L28 20 L37 29 H43 L52 20 L54 36"/><path d="M8 56 H72 M36 52 V60 H44 V52"/>'
         '<circle cx="76" cy="24" r="14" fill="#140B10"/><path d="M62 24 H90 M76 10 C68 16 68 32 76 38 M76 10 C84 16 84 32 76 38"/>',
 # a sword behind a shield with the fox mark: the RPG
 'sacred': '<path d="M78 6 H90 V18 L40 68 L28 56 Z"/><path d="M84 12 L36 60"/><path d="M20 52 L44 76 M30 66 L14 82"/>' + DOT(11, 85, 3.4) +
           '<path d="M48 18 L74 28 V48 C74 66 62 78 48 86 C34 78 22 66 22 48 V28 Z" fill="#140B10"/>' + fox_head(48, 50, .62),
 # a screen with the fox on air and a LIVE badge
 'stream': '<rect x="6" y="22" width="76" height="52" rx="9"/><path d="M32 88 H56 M44 74 V88"/>' + fox_head(44, 50, .66) +
           '<rect x="46" y="6" width="46" height="22" rx="11" fill="#140B10"/>' + DOT(56, 17, 3.4) +
           '<text x="76" y="21.5" text-anchor="middle" font-size="12" font-weight="800" fill="currentColor" stroke="none" font-family="Onest, Inter, system-ui, sans-serif">LIVE</text>',
}
