# Generates the inline SVG figures of the course on topological dynamics.
# Usage: python3 scripts/figures/topological-dynamics.py out.json
# Paste each figure into the lesson that uses it:
#   thue-morse                        -> flows-and-recurrence.md
#   vdw                               -> van-der-waerden.md
# The output is deterministic: every loop runs over fixed, ordered data.
import json, sys
out = {}

# ---------------------------------------------------------------- Thue-Morse and its returns to [0110]
N = 32
t = [bin(n).count('1') % 2 for n in range(N + 4)]
word = [0, 1, 1, 0]
returns = [n for n in range(N) if t[n:n + 4] == word]
W = 17
x0 = 30
s = [f'<svg class="fig" viewBox="0 0 600 130" width="600" role="img" aria-label="The first {N} digits of the Thue-Morse sequence; the positions n at which the word 0110 begins, which are the return times of t to the neighborhood of sequences beginning with 0110, are marked: {", ".join(map(str, returns))}">']
for n in range(N):
    s.append(f'<rect x="{x0 + n * W:.1f}" y="40" width="{W:.1f}" height="24" class="cell{" accent-fill" if any(r <= n < r + 4 for r in returns[:1]) else ""}"/>')
    s.append(f'<text x="{x0 + n * W + W / 2:.1f}" y="57" text-anchor="middle" class="mrm" font-size="14">{t[n]}</text>')
    if n % 5 == 0:
        s.append(f'<text x="{x0 + n * W + W / 2:.1f}" y="30" text-anchor="middle" class="label">{n}</text>')
for r in returns:
    xc = x0 + r * W + W / 2
    s.append(f'<path d="M{xc:.1f},68 L{xc - 5:.1f},80 L{xc + 5:.1f},80 z" class="accent-fill"/>')
    s.append(f'<text x="{xc:.1f}" y="96" text-anchor="middle" class="label" font-size="11">{r}</text>')
s.append('<text x="300" y="122" text-anchor="middle" class="label">marked: the n with σⁿt beginning with 0110 (the first occurrence is shaded)</text>')
s.append('</svg>')
out['thue-morse'] = ''.join(s)

# ---------------------------------------------------------------- van der Waerden: RRBBRRBB
col = {1: 'R', 2: 'R', 3: 'B', 4: 'B', 5: 'R', 6: 'R', 7: 'B', 8: 'B'}
def aps(c, n):
    return [(a, d) for a in range(1, n + 1) for d in range(1, n) if a + 2 * d <= n and c[a] == c[a + d] == c[a + 2 * d]]
assert aps(col, 8) == []
ext = []
for c9 in ('R', 'B'):
    cc = dict(col); cc[9] = c9
    found = [(a, d) for (a, d) in aps(cc, 9) if a + 2 * d == 9]
    assert found
    ext.append((c9, cc, found[0]))
W = 44
x0 = 90
s = ['<svg class="fig" viewBox="0 0 600 230" width="600" role="img" aria-label="Top row: the coloring of 1 to 8 with colors shaded, unshaded, in the pattern two shaded, two unshaded, two shaded, two unshaded, with no monochromatic progression of length 3. Second row: 9 shaded gives the shaded progression 1, 5, 9. Third row: 9 unshaded gives the unshaded progression 7, 8, 9">']
def draw(cc, n, yy, mark=None, label=''):
    s.append(f'<text x="{x0 - 14}" y="{yy + 27}" text-anchor="end" class="label">{label}</text>')
    for i in range(1, n + 1):
        cls = 'cell accent-fill' if cc[i] == 'R' else 'cell'
        s.append(f'<rect x="{x0 + (i - 1) * W}" y="{yy}" width="{W - 6}" height="38" rx="3" class="{cls}"/>')
        s.append(f'<text x="{x0 + (i - 1) * W + (W - 6) / 2}" y="{yy + 25}" text-anchor="middle" class="mrm">{i}</text>')
    if mark:
        a, d = mark
        for i in (a, a + d, a + 2 * d):
            s.append(f'<circle cx="{x0 + (i - 1) * W + (W - 6) / 2}" cy="{yy + 50}" r="4" class="ink-fill"/>')
draw(col, 8, 14, None, 'no 3-AP')
draw(ext[0][1], 9, 84, ext[0][2], '9 shaded')
draw(ext[1][1], 9, 154, ext[1][2], '9 unshaded')
s.append('</svg>')
out['vdw'] = ''.join(s)

with open(sys.argv[1], 'w') as f:
    json.dump(out, f, indent=1, ensure_ascii=False)
