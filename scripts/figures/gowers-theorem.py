# Generates the inline SVG figures of the course on Gowers' FIN_k theorem.
# Usage: python3 scripts/figures/gowers-theorem.py out.json
# Paste each figure into the lesson that uses it:
#   tetris                            -> fin-k.md
#   discretization                    -> oscillation-stability.md
# The output is deterministic: every loop runs over fixed, ordered data.
import json, sys
out = {}
C = 16  # side of a square

def T(p):
    return [max(v - 1, 0) for v in p]

def columns(s, p, x0, base, label, accent=None):
    for n, v in enumerate(p):
        for h in range(v):
            cls = 'cell accent-fill' if accent and accent[n] else 'cell soft-fill'
            s.append(f'<rect x="{x0 + n * C}" y="{base - (h + 1) * C}" width="{C}" height="{C}" class="{cls}"/>')
    s.append(f'<line x1="{x0 - 3}" y1="{base}" x2="{x0 + len(p) * C + 3}" y2="{base}" class="ink-stroke" stroke-width="1"/>')
    s.append(f'<text x="{x0 + len(p) * C / 2}" y="{base + 20}" text-anchor="middle" class="math">{label}</text>')

# ---------------------------------------------------------------- tetris
x = [0, 2, 3, 1, 0, 3]
s = ['<svg class="fig" viewBox="0 0 600 130" width="600" role="img" aria-label="Left: x with values 0, 2, 3, 1, 0, 3 drawn as columns; then T(x) with values 0, 1, 2, 0, 0, 2 and T squared of x with values 0, 0, 1, 0, 0, 1. Right: a block sequence x0, x1, x2 and the element T squared of x0 plus x1 plus T of x2, whose pieces are shaded differently">']
base = 96
columns(s, x, 8, base, 'x')
columns(s, T(x), 118, base, 'T(x)')
columns(s, T(T(x)), 228, base, 'T²(x)')
x0b = [3, 1, 0, 0, 0, 0, 0, 0]
x1b = [0, 0, 2, 3, 0, 0, 0, 0]
x2b = [0, 0, 0, 0, 0, 3, 3, 1]
z = [a + b + c for a, b, c in zip(T(T(x0b)), x1b, T(x2b))]
columns(s, [a + b + c for a, b, c in zip(x0b, x1b, x2b)], 338, base, '')
s.append(f'<text x="{338 + 4 * C}" y="{base + 20}" text-anchor="middle" class="math">x₀ &lt; x₁ &lt; x₂</text>')
accent = [v > 0 for v in x1b]
columns(s, z, 468, base, '', accent)
s.append(f'<text x="{468 + 4 * C}" y="{base + 20}" text-anchor="middle" class="math">T²(x₀) + x₁ + T(x₂)</text>')
s.append('</svg>')
out['tetris'] = ''.join(s)

# ---------------------------------------------------------------- discretization of the positive sphere
p = [3, 1, 2, 0, 3]
k = 3
d = 0.5
s = ['<svg class="fig" viewBox="0 0 600 170" width="600" role="img" aria-label="Left: p in FIN 3 with values 3, 1, 2, 0, 3 drawn as columns. Right: the vector x p, with values 1, lambda squared, lambda, 0, 1 where lambda = 1 over 1 plus delta, drawn as bars against horizontal lines at the levels lambda squared, lambda and 1">']
columns(s, p, 60, 130, 'p ∈ FIN₃')
H = 100
bx = 320
s.append(f'<line x1="{bx - 5}" y1="130" x2="{bx + 5 * 34}" y2="130" class="ink-stroke" stroke-width="1"/>')
for j, lab in ((0, '1'), (1, 'λ'), (2, 'λ²')):
    yy = 130 - H * (1 + d) ** (-j)
    s.append(f'<line x1="{bx - 5}" y1="{yy:.1f}" x2="{bx + 5 * 34}" y2="{yy:.1f}" class="muted-stroke" stroke-width="0.8" stroke-dasharray="3 3"/>')
    s.append(f'<text x="{bx + 5 * 34 + 8}" y="{yy + 4:.1f}" class="math">{lab}</text>')
for n, v in enumerate(p):
    if v:
        h = H * (1 + d) ** (v - k)
        s.append(f'<rect x="{bx + n * 34 + 4}" y="{130 - h:.1f}" width="22" height="{h:.1f}" class="soft-fill ink-stroke" stroke-width="0.8"/>')
s.append(f'<text x="{bx + 85}" y="152" text-anchor="middle" class="math">x<tspan class="mrm" font-size="11" dy="4">p</tspan></text>')
s.append('<text x="300" y="20" text-anchor="middle" class="label">value p(n) = k − j  ↦  coordinate λʲ, with λ = (1 + δ)⁻¹</text>')
s.append('</svg>')
out['discretization'] = ''.join(s)

with open(sys.argv[1], 'w') as f:
    json.dump(out, f, indent=1, ensure_ascii=False)
