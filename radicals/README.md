# Treenmun radicals

Radicals are the graphical building blocks defined in [`radicals.json`](../radicals.json). They are not a separate vocabulary: a component does not necessarily carry an independent meaning. Signs combine, repeat, rotate, or reflect these shapes, sometimes adding sign-specific strokes.

Root, enclosure, and selector components are shown on **60 × 80** plates; suffix components use **60 × 60**. Both use three-unit strokes and seven-unit dots. The paths in `radicals.json` and the placement transforms in the design inventories describe the original construction grid; the finished SVGs in `svg/` give the fitted outlines. Components may be resized to suit a sign; the lower ring is identical across all suffixes.

## Root and enclosure components

| Preview | Radical | Shape and examples |
|---|---|---|
| ![Arch](arch.svg) | `arch` | Rounded arch, open below; rotated or reflected in `rang`, `shen`, `num`, and `sot`. |
| ![Upper eye arc](eye-upper.svg) | `eye-upper` | Wide upper eyelid; used in `pas` and `treen`. |
| ![Small lower eye arc](eye-small-lower.svg) | `eye-small-lower` | Narrow lower eyelid; used in `treen`. |
| ![Bowl](bowl.svg) | `bowl` | Open-topped rounded vessel shared by `saam`, `mok`, `lum`, and `suun`; suun adds outward release strokes. |
| ![Wave](wave.svg) | `wave` | Horizontal wave; doubled in `tsen` and crossed by a diagonal in `tok`. |
| ![Flow](flow.svg) | `flow` | Tall S-shaped movement stroke forming `len`; placed above `support` in `tram`. |
| ![Pour](pour.svg) | `pour` | Compact S-shaped pouring stroke above the bowl in `lum`. |
| ![Support](support.svg) | `support` | Crossbar with downward, outward diagonal supports; used in `kren` and `tram`. |
| ![Joining chevron](joining-chevron.svg) | `joining-chevron` | Right-pointing chevron; paired with its rotated counterpart in `kon`. |
| ![Speech wedge](speech-wedge.svg) | `speech-wedge` | Left-pointing mouth chevron; combined with right-side sound rays in `vak` and two left-side diagonal strokes in `lang`. |
| ![Small ring](small-ring.svg) | `small-ring` | Small closed loop shared by `zum` and `sel`. |
| ![Borrowing corner](borrowing-corner.svg) | `borrowing-corner` | Top-left enclosure corner for `ka`; rotated 180 degrees for `tu`. |
| ![Grouping parenthesis](grouping-parenthesis.svg) | `grouping-parenthesis` | Rounded opening bracket for `sha`; reflected horizontally for `lo`. |
| ![Dot](dot.svg) | `dot` | Filled circular dot, 7 units in diameter, used in root signs; the same size as the suffix dot. |
| ![Shallow wave](shallow-wave.svg) | `shallow-wave` | Low, flowing wave used between the arcs of guun and repeated over the baseline of huum. |
| ![baseline](baseline.svg) | `baseline` | Long horizontal footing beneath a detached figure; shared by baal, lom, huum, nek, and nim, and placed overhead in dap. |
| ![three-rays](three-rays.svg) | `three-rays` | Three detached outward rays; used in nim and gem, and expanded to five rays in ves. |
| ![open-diamond](open-diamond.svg) | `open-diamond` | Opposed angular caps with side gaps; frame a dot in gos and a ring in sul. |
| ![stem-fork](stem-fork.svg) | `stem-fork` | Two oblique arms meeting a vertical stem; used in nek and pel. |

## Selector component

| Preview | Radical | Shape and examples |
|---|---|---|
| ![Selector base](selector-base.svg) | `selector-base` | Horizontal bar with two short downward legs beneath the distinguishing marks of `sab`, `nil`, `jom`, `kush`, and `yek`. The inventory path uses the finished 60 × 80 cell coordinates. |

## Suffix components

All current suffix signs have a common lower ring and a distinguishing mark above it.

| Preview | Radical | Shape and examples |
|---|---|---|
| ![Suffix ring](suffix-ring.svg) | `suffix-ring` | Common lower ring; also repeated above it in `-ed`. |
| ![Suffix line](suffix-line.svg) | `suffix-line` | Horizontal stroke used in `-en`, `-il`, and `-at`. |
| ![Suffix slash](suffix-slash.svg) | `suffix-slash` | Rising diagonal used in `-ek` and the Z-shaped mark of `-er`. |
| ![Suffix corner](suffix-corner.svg) | `suffix-corner` | Lower-left angle for `-ov`; reflected vertically for `-ul`. |
| ![Suffix dot](suffix-dot.svg) | `suffix-dot` | Filled circular dot, 7 units in diameter (the same size as the root dot), used in `-an`, `-il`, `-at`, `-ed`, and `-ir`. Rendered at a fixed size so suffix normalization does not shrink it. |
| ![Suffix cap](suffix-cap.svg) | `suffix-cap` | Rounded semicircular cap in `-um`, distinct from the straight-sided peak of `-us`. |
| ![Suffix wave](suffix-wave.svg) | `suffix-wave` | Shallow horizontal S-wave used in `-om`. |

The inventory follows the existing component definitions; it does not split every sign-specific stroke into a new radical. For assembled signs, see [`svg/`](../svg/); for their descriptions, see the writing-system section of [`treenmun.md`](../treenmun.md#10-writing-system).
