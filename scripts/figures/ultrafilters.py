# Generates the inline SVG figures of the course on ultrafilters and the Stone-Cech compactification.
# Usage: python3 scripts/figures/ultrafilters.py out.json
# Paste each figure into the lesson that uses it:
#   beta-n                            -> stone-cech.md
# The output is deterministic: every loop runs over fixed, ordered data.
import json, sys
out = {}

# ---------------------------------------------------------------- beta N, the remainder, and the closure of the evens
s = ['<svg class="fig" viewBox="0 0 600 200" width="600" role="img" aria-label="The space beta N: the natural numbers as isolated points on the left, accumulating on the remainder N star, drawn as a large region on the right. The even numbers and the clopen closure of the set of even numbers are shaded; the closure meets the remainder in the nonprincipal ultrafilters containing the evens">']
s.append('<ellipse cx="460" cy="100" rx="130" ry="72" class="soft-fill"/>')
s.append('<path d="M330,100 A130,72 0 0 1 590,100 z" class="accent-fill" opacity="0.3"/>')
s.append('<ellipse cx="460" cy="100" rx="130" ry="72" fill="none" class="ink-stroke" stroke-width="1.2"/>')
s.append('<line x1="330" y1="100" x2="590" y2="100" class="muted-stroke" stroke-width="1" stroke-dasharray="4 3"/>')
s.append('<text x="460" y="78" text-anchor="middle" class="label">contain the evens</text>')
s.append('<text x="460" y="130" text-anchor="middle" class="label">contain the odds</text>')
s.append('<text x="460" y="194" text-anchor="middle" class="math">ℕ<tspan dy="-6" font-size="11">∗</tspan></text>')
x = 30.0
gap = 46.0
n = 0
while n < 14:
    r = max(1.6, 5 - 0.45 * n)
    even = (n % 2 == 0)
    cls = 'accent-fill' if even else 'ink-fill'
    y = 78 if even else 122
    s.append(f'<circle cx="{x:.1f}" cy="{y}" r="{r:.1f}" class="{cls}"/>')
    if n < 6:
        s.append(f'<text x="{x:.1f}" y="{y - 12 if even else y + 20}" text-anchor="middle" class="math">{n}</text>')
    x += gap
    gap *= 0.8
    n += 1
s.append('<text x="40" y="180" class="label">isolated points of ℕ (evens shaded)</text>')
s.append('<rect x="18" y="60" width="300" height="36" rx="18" fill="none" class="accent-stroke" stroke-width="1.2" stroke-dasharray="5 4"/>')
s.append('<text x="20" y="40" class="label">closure of the evens: the evens and the shaded half of ℕ∗</text>')
s.append('</svg>')
out['beta-n'] = ''.join(s)

with open(sys.argv[1], 'w') as f:
    json.dump(out, f, indent=1, ensure_ascii=False)
