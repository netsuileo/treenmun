# Treenmun radicals

Radicals are the graphical building blocks defined in [`radicals.json`](../radicals.json). They are not a separate vocabulary: a component does not necessarily carry an independent meaning. Signs combine, repeat, rotate, or reflect these shapes, sometimes adding sign-specific strokes.

Each SVG shows one component on the original 128 × 128 design grid, using the same four-unit, round-capped strokes as the symbol SVGs. Source geometry and placement are preserved, except that `dot` is moved from the origin to the center so it is fully visible. Components are not resized to fill their frames, so their relative sizes remain visible.

## Root and enclosure components

| Preview | Radical | Shape and examples |
|---|---|---|
| ![Arch](arch.svg) | `arch` | Rounded arch, open below; rotated or reflected in `rang`, `shen`, `num`, and `sot`. |
| ![Upper eye arc](eye-upper.svg) | `eye-upper` | Wide upper eyelid; used in `pas` and `treen`. |
| ![Small lower eye arc](eye-small-lower.svg) | `eye-small-lower` | Narrow lower eyelid; used in `treen`. |
| ![Bowl](bowl.svg) | `bowl` | Open-topped rounded vessel shared by `saam`, `kan`, `lum`, and `suun`; suun adds outward release strokes. |
| ![Wave](wave.svg) | `wave` | Horizontal wave; doubled in `tsen` and crossed by a diagonal in `tok`. |
| ![Flow](flow.svg) | `flow` | Tall S-shaped movement stroke forming `len`; placed above `support` in `tram`. |
| ![Pour](pour.svg) | `pour` | Compact S-shaped pouring stroke above the bowl in `lum`. |
| ![Support](support.svg) | `support` | Crossbar with downward, outward diagonal supports; used in `kren` and `tram`. |
| ![Joining chevron](joining-chevron.svg) | `joining-chevron` | Right-pointing chevron; paired with its rotated counterpart in `maak`. |
| ![Speech wedge](speech-wedge.svg) | `speech-wedge` | Left-pointing mouth chevron; combined with right-side sound rays in `vak` and two left-side diagonal strokes in `lang`. |
| ![Small ring](small-ring.svg) | `small-ring` | Small closed loop shared by `zum` and `sel`. |
| ![Borrowing corner](borrowing-corner.svg) | `borrowing-corner` | Top-left enclosure corner for `ka`; rotated 180 degrees for `tu`. |
| ![Grouping parenthesis](grouping-parenthesis.svg) | `grouping-parenthesis` | Rounded opening bracket for `sha`; reflected horizontally for `lo`. |
| ![Dot](dot.svg) | `dot` | Filled circular dot, 12 units in diameter, used in root signs; the same size as the suffix dot. |

## Suffix components

All current suffix signs have a common lower ring and a distinguishing mark above it.

| Preview | Radical | Shape and examples |
|---|---|---|
| ![Suffix ring](suffix-ring.svg) | `suffix-ring` | Common lower ring; also repeated above it in `-ed`. |
| ![Suffix line](suffix-line.svg) | `suffix-line` | Horizontal stroke used in `-en`, `-il`, and `-at`. |
| ![Suffix slash](suffix-slash.svg) | `suffix-slash` | Rising 45-degree diagonal used in `-ek` and the Z-shaped mark of `-er`. |
| ![Suffix corner](suffix-corner.svg) | `suffix-corner` | Lower-left angle for `-ov`; reflected vertically for `-ul`. |
| ![Suffix dot](suffix-dot.svg) | `suffix-dot` | Filled circular dot, 12 units in diameter (the same size as the root dot), used in `-an`, `-il`, `-at`, `-ed`, and `-ir`. Rendered at a fixed size so suffix normalization does not shrink it. |
| ![Suffix cap](suffix-cap.svg) | `suffix-cap` | Rounded semicircular cap in `-um`, distinct from the straight-sided peak of `-us`. |
| ![Suffix wave](suffix-wave.svg) | `suffix-wave` | Shallow horizontal S-wave used in `-om`. |

The inventory follows the existing component definitions; it does not split every sign-specific stroke into a new radical. For assembled signs, see [`svg/`](../svg/); for their descriptions, see the writing-system section of [`treenmun.md`](../treenmun.md#10-writing-system).
