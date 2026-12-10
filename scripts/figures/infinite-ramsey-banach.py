# Generates the inline SVG figures of the course on infinite-dimensional Ramsey theory and Banach spaces.
# Usage: python3 scripts/figures/infinite-ramsey-banach.py out.json
# Paste each figure into the lesson that uses it:
#   interval                          -> galvin-prikry.md
#   fillers                           -> rosenthal-l1.md
# The output is deterministic: every loop runs over fixed, ordered data.
import json, sys
out = {}

# ---------------------------------------------------------------- interval
# Three rows on the same number line 0..19: the finite set s, the infinite set M
# (with its elements below max s greyed out), and one member s ∪ N of [s, M].
s_set = [1, 4, 6]
M = [0, 2, 3, 5, 7, 8, 10, 11, 13, 14, 16, 17, 19]
N = [8, 11, 14, 17]
X0, D, L = 120, 24, 20
W = X0 + L * D + 40
rows = [('s', 34), ('M', 74), ('s ∪ N', 114)]
p = [f'<svg class="fig" viewBox="0 0 {W} 150" width="{W}" role="img" aria-label="Three copies of the natural numbers from 0 to 19. First row: the finite set s with elements 1, 4, 6. Second row: an infinite set M; its elements above max s, which is 6, are highlighted. Third row: a member of the interval [s, M], made of s followed by elements 8, 11, 14, 17 of M, continuing to infinity">']
for name, y in rows:
    p.append(f'<line x1="{X0 - 8}" y1="{y}" x2="{X0 + L * D}" y2="{y}" class="muted-stroke" stroke-width="1"/>')
    p.append(f'<text x="{X0 + L * D + 8}" y="{y + 4}" class="label">⋯</text>')
    p.append(f'<text x="{X0 - 20}" y="{y + 5}" text-anchor="end" class="math">{name}</text>')
    for i in range(L):
        p.append(f'<circle cx="{X0 + i * D}" cy="{y}" r="2" class="muted-fill"/>')
cut = X0 + max(s_set) * D + D / 2
p.append(f'<line x1="{cut}" y1="16" x2="{cut}" y2="132" class="ink-stroke" stroke-width="1" stroke-dasharray="4 3"/>')
p.append(f'<text x="{cut + 4}" y="12" class="label">max s</text>')
def dots(xs, y, cls):
    for i in xs:
        p.append(f'<circle cx="{X0 + i * D}" cy="{y}" r="6" class="{cls}"/>')
dots(s_set, 34, 'accent-fill')
dots([m for m in M if m <= max(s_set)], 74, 'muted-fill')
dots([m for m in M if m > max(s_set)], 74, 'soft-fill ink-stroke')
dots(s_set, 114, 'accent-fill')
dots(N, 114, 'soft-fill ink-stroke')
for i in range(L):
    p.append(f'<text x="{X0 + i * D}" y="146" text-anchor="middle" class="label">{i}</text>')
p.append('</svg>')
out['interval'] = ''.join(p)

# ---------------------------------------------------------------- fillers
# Signs (+, +, -) for n2, n4, n6. The filler n1 is kept iff the first sign is +,
# the filler n(2i+1) iff the signs of n(2i) and n(2i+2) agree, and everything after n6 is kept.
SUB = '₀₁₂₃₄₅₆₇₈₉'
eps = [1, 1, -1]
keep = {1: eps[0] == 1}
for i in range(1, len(eps)):
    keep[2 * i + 1] = eps[i - 1] == eps[i]
for j in range(1, 11):
    if j % 2 == 0 and j <= 2 * len(eps):
        keep[j] = True
    elif j > 2 * len(eps):
        keep[j] = True
X0, D = 58, 42
W = X0 + 10 * D + 10
p = [f'<svg class="fig" viewBox="0 0 {W} 150" width="{W}" role="img" aria-label="Elements n1 to n10 of M0. The targets n2, n4, n6 carry the signs plus, plus, minus. The kept elements are n1, n2, n3, n4, n6 and all elements after n6; n5 is dropped. Below each kept element is the letter of its position in the alternating pattern, B at odd positions and A at even positions: n2 and n4 receive A, and n6 receives B, as the signs require">']
p.append(f'<text x="{X0 - 24}" y="40" text-anchor="end" class="label">signs</text>')
p.append(f'<text x="{X0 - 24}" y="80" text-anchor="end" class="label">M′</text>')
p.append(f'<text x="{X0 - 24}" y="122" text-anchor="end" class="label">set</text>')
pos = 0
for j in range(1, 11):
    x = X0 + (j - 1) * D
    target = j % 2 == 0 and j <= 2 * len(eps)
    if target:
        p.append(f'<text x="{x}" y="40" text-anchor="middle" font-size="18" class="math">{"+" if eps[j // 2 - 1] == 1 else "−"}</text>')
    if keep[j]:
        pos += 1
        cls = 'accent-fill' if target else 'soft-fill ink-stroke'
        p.append(f'<rect x="{x - 17}" y="64" width="34" height="30" rx="4" class="{cls}"/>')
        letter = 'A' if pos % 2 == 0 else 'B'
        p.append(f'<text x="{x}" y="122" text-anchor="middle" font-size="17" class="math">{letter}</text>')
        p.append(f'<text x="{x}" y="140" text-anchor="middle" class="label">{pos}</text>')
    else:
        p.append(f'<rect x="{x - 17}" y="64" width="34" height="30" rx="4" class="muted-stroke" fill="none" stroke-dasharray="3 3"/>')
    p.append(f'<text x="{x}" y="85" text-anchor="middle" font-size="16" class="math">n{SUB[j] if j < 10 else "₁₀"}</text>')
p.append(f'<text x="{X0 + 10 * D - 18}" y="84" class="label">⋯</text>')
p.append('</svg>')
out['fillers'] = ''.join(p)

json.dump(out, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
