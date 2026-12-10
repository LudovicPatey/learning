# Generates the inline SVG figures of the course on Hindman's theorem.
# Usage: python3 scripts/figures/hindman-theorem.py out.json
# Paste each figure into the lesson that uses it:
#   apart                             -> finite-sums.md
#   gaps                              -> hindman-strength.md
# The output is deterministic: every loop runs over fixed, ordered data.
import json, sys
out = {}
W = 30  # width of a binary digit cell

def row(s, y, bits, npos, x0, accent=()):
    for i in range(npos):
        cls = 'cell accent-fill' if i in accent else ('cell soft-fill' if i in bits else 'cell')
        s.append(f'<rect x="{x0 + i * W}" y="{y}" width="{W}" height="{W}" class="{cls}"/>')
        s.append(f'<text x="{x0 + i * W + W / 2}" y="{y + 20}" text-anchor="middle" class="mrm">{1 if i in bits else 0}</text>')

def bits(x):
    return {i for i in range(x.bit_length()) if x >> i & 1}

# ---------------------------------------------------------------- an apart sequence
seq = [3, 12, 96]
N = 8
x0 = 140
s = [f'<svg class="fig" viewBox="0 0 600 230" width="600" role="img" aria-label="Binary digits, least significant on the left, of an apart sequence 3, 12, 96 and of the sum 3 + 96 = 99: the supports of 3, 12 and 96 are consecutive blocks, and the support of 99 is the union of those of 3 and 96">']
for i in range(N):
    s.append(f'<text x="{x0 + i * W + W / 2}" y="22" text-anchor="middle" class="label">{i}</text>')
for k, y in enumerate(seq):
    yy = 32 + k * 42
    s.append(f'<text x="{x0 - 12}" y="{yy + 20}" text-anchor="end" class="math">y<tspan class="mrm" font-size="11" dy="4">{k}</tspan><tspan dy="-4" class="mrm"> = {y}</tspan></text>')
    row(s, yy, bits(y), N, x0)
yy = 32 + 3 * 42 + 14
s.append(f'<line x1="{x0}" y1="{yy - 8}" x2="{x0 + N * W}" y2="{yy - 8}" class="muted-stroke" stroke-width="1"/>')
s.append(f'<text x="{x0 - 12}" y="{yy + 20}" text-anchor="end" class="math">y<tspan class="mrm" font-size="11" dy="4">0</tspan><tspan dy="-4" class="mrm"> + </tspan>y<tspan class="mrm" font-size="11" dy="4">2</tspan><tspan dy="-4" class="mrm"> = 99</tspan></text>')
row(s, yy, bits(99), N, x0)
s.append(f'<text x="{x0 + N * W + 14}" y="{yy + 20}" class="label">no carry: union of blocks</text>')
s.append('</svg>')
out['apart'] = ''.join(s)

# ---------------------------------------------------------------- gaps of x, y and x + y
x, y = 0b1101, (1 << 7) | (1 << 9)
N = 11
x0 = 110
s = [f'<svg class="fig" viewBox="0 0 600 220" width="600" role="img" aria-label="Binary digits of x with support 0, 2, 3, of y with support 7, 9, and of x + y. The gaps of x + y are the gap of x from 0 to 2, the gap of y from 7 to 9, and a new gap from mu of x = 3 to lambda of y = 7, which is highlighted">']
for i in range(N):
    s.append(f'<text x="{x0 + i * W + W / 2}" y="22" text-anchor="middle" class="label">{i}</text>')
rows = [('x', x, 32), ('y', y, 78), ('x + y', x + y, 136)]
for name, v, yy in rows:
    s.append(f'<text x="{x0 - 12}" y="{yy + 20}" text-anchor="end" class="math">{name}</text>')
    row(s, yy, bits(v), N, x0)
s.append(f'<line x1="{x0}" y1="124" x2="{x0 + N * W}" y2="124" class="muted-stroke" stroke-width="1"/>')
def arc(a, b, yy, cls):
    xa, xb = x0 + a * W + W / 2, x0 + b * W + W / 2
    return f'<path d="M{xa},{yy} Q{(xa + xb) / 2},{yy + 34} {xb},{yy}" fill="none" class="{cls}" stroke-width="1.6"/>'
s.append(arc(0, 2, 168, 'muted-stroke'))
s.append(arc(7, 9, 168, 'muted-stroke'))
s.append(arc(3, 7, 168, 'accent-stroke'))
s.append(f'<text x="{x0 + 5 * W + W / 2}" y="212" text-anchor="middle" class="label">new gap from μ(x) to λ(y)</text>')
s.append('</svg>')
out['gaps'] = ''.join(s)

with open(sys.argv[1], 'w') as f:
    json.dump(out, f, indent=1, ensure_ascii=False)
