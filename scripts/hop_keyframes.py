"""Write the logo pieces' hop-over keyframes into pages/wake.html.

Each piece sits in a slot. An outer layer slides it sideways, an inner layer
lifts it, so a jump follows an arc. Both variants end with the pieces back in
their starting order, so the loop never jumps.

    python3 scripts/hop_keyframes.py

Rewrites the block between the `keyframes:start` and `keyframes:end` markers.
"""

import random
import re
from pathlib import Path
from typing import List, Optional, Tuple

PAGE = Path(__file__).resolve().parent.parent / "pages" / "wake.html"

SLOT = 56  # a 40px piece and the 16px gap after it
HOP = 34  # how high the jumping piece rises
DUCK = 3  # how far the jumped piece dips
TILT = 10  # degrees the jumping piece leans at the top of its arc
HOP_MS = 440  # one jump
REST_MS = 160  # pause between jumps
PAUSE_MS = 520  # longer pause, after a lap or between shuffles

SLIDE = "cubic-bezier(.45,0,.25,1)"
RISE = "cubic-bezier(.2,.6,.35,1)"
FALL = "cubic-bezier(.6,0,.8,.4)"

# A step is (jumper, jumped), or None for a pause.
Step = Optional[Tuple[int, int]]


def lap_steps() -> List[Step]:
    """The front piece jumps each neighbour until it reaches the end, then the next front piece goes."""
    order = [0, 1, 2, 3]
    steps: List[Step] = []
    for _ in range(4):
        for i in range(3):
            steps.append((order[i], order[i + 1]))
            order[i], order[i + 1] = order[i + 1], order[i]
        steps.append(None)
    return steps


def shuffle_steps(seed: int = 7) -> List[Step]:
    """Random neighbours swap, sometimes the right one jumping back, until the row is home again."""
    rnd = random.Random(seed)
    while True:
        order = [0, 1, 2, 3]
        steps: List[Step] = []
        last = None
        for n in range(14):
            i = rnd.choice([j for j in range(3) if j != last])
            last = i
            left, right = order[i], order[i + 1]
            steps.append((left, right) if rnd.random() < 0.7 else (right, left))
            order[i], order[i + 1] = right, left
            if rnd.random() < 0.25:
                steps.append(None)
            if order == [0, 1, 2, 3] and n >= 9:
                steps.append(None)
                return steps


def keyframes(name: str, steps: List[Step]) -> str:
    total = sum(PAUSE_MS if step is None else HOP_MS + REST_MS for step in steps)
    slot = {piece: piece for piece in range(4)}
    xs = {piece: [(0, piece * SLOT)] for piece in range(4)}
    ys = {piece: [(0.0, 0, 0)] for piece in range(4)}

    t = 0
    for step in steps:
        if step is None:
            t += PAUSE_MS
            continue
        jumper, jumped = step
        for piece in step:
            xs[piece].append((t, slot[piece] * SLOT))
        slot[jumper], slot[jumped] = slot[jumped], slot[jumper]
        for piece in step:
            xs[piece].append((t + HOP_MS, slot[piece] * SLOT))
        lean = TILT if slot[jumper] > slot[jumped] else -TILT
        mid = t + HOP_MS / 2
        ys[jumper] += [(t, 0, 0), (mid, -HOP, lean), (t + HOP_MS, 0, 0)]
        ys[jumped] += [(t, 0, 0), (mid, DUCK, 0), (t + HOP_MS, 0, 0)]
        t += HOP_MS + REST_MS

    def pct(ms: float) -> str:
        return f"{ms / total * 100:.3f}%"

    css = [f"/* {name}: {len(steps)} steps, {total}ms a loop */"]
    for piece in range(4):
        css.append(f"@keyframes {name}-x{piece} {{")
        for ms, x in [*xs[piece], (total, piece * SLOT)]:
            css.append(
                f"  {pct(ms)} {{ transform: translateX({x}px); animation-timing-function: {SLIDE}; }}"
            )
        css.append("}")
        css.append(f"@keyframes {name}-y{piece} {{")
        for ms, y, r in [*ys[piece], (total, 0, 0)]:
            ease = RISE if y == 0 else FALL
            css.append(
                f"  {pct(ms)} {{ transform: translateY({y}px) rotate({r}deg); animation-timing-function: {ease}; }}"
            )
        css.append("}")
        row = f'[data-motion="{name}"]'
        css.append(f"{row} .slot:nth-child({piece + 1}) {{ animation-name: {name}-x{piece}; }}")
        css.append(f"{row} .slot:nth-child({piece + 1}) > i {{ animation-name: {name}-y{piece}; }}")
    css.append(f'[data-motion="{name}"] :is(.slot, .slot > i) {{ animation-duration: {total}ms; }}')
    return "\n".join(css)


def main() -> None:
    block = "\n".join([keyframes("lap", lap_steps()), keyframes("shuffle", shuffle_steps())])
    page = PAGE.read_text()
    marker = re.compile(r"(/\* keyframes:start.*?\*/).*?(\n\s*/\* keyframes:end \*/)", re.S)
    if not marker.search(page):
        raise SystemExit("pages/wake.html has no keyframes:start / keyframes:end markers")
    PAGE.write_text(marker.sub(lambda m: m.group(1) + "\n" + block + m.group(2), page))


if __name__ == "__main__":
    main()
