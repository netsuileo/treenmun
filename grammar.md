# Treenmun grammar

[Overview](README.md) · [Vocabulary](vocabulary.md) · [Selectors](selectors.md) · [Suffixes](suffixes.md) · [Specification](treenmun.md)

## Basic clauses

Default order is **Subject – Process – Object (SVO)**: `[Anna] sotsaam sot.` — Anna hears a sound. Omit participants supplied by context without moving any remaining participant: `[Anna] sotsaamil.` leaves the object implicit; `Sotsaamil sot.` leaves the subject implicit. A process need not have an agent. Bare predicates leave tense and aspect to context. `Tok!` means “Yes!” or “Indeed!”

`[Anna] dom [the station]. Tiikil [the train].` — Anna is at the station. She is waiting for the train. `dom` is the first clause’s process, not a marker on the place; the second clause leaves Anna implicit.

Treenmun has no native personal pronouns, grammatical gender, person agreement, articles, irregular conjugations or declensions, or grammatical possession. Use names when needed. Prefer descriptions of processes, functions, and relationships over unrestricted “X is Y” claims; avoid titles and honorific hierarchies.

Compounds are head-final: earlier roots specify the last. A native form can serve as a participant or a process without a nominalizer: `mun` can mean “thought” or “think” in context. See [phonology](treenmun.md#3-phonology) for word shape and [suffixes](suffixes.md#combining-suffixes) for optional predicate endings and their order.

## Building processes from stems

A stem names the core of a process. Choose one [process ending](suffixes.md#process-formation): `sotin` — a sound starts; `sotos` — a sound stops; `sotok` — something produces sound. With `-in` and `-os`, the stem names what begins or ends, so it need not be repeated as a subject. With `-ok`, a subject names the producer: `[the wind] sotok.` does not imply intention. A separate object can specify the result, as in `[Anna] langsotok [hello].`

Use a root, compound, or borrowing as the stem. On a borrowing, attach the ending directly to `]`: `[a bell]in.` — A bell appears; `[Anna] [a paper flag]okat.` — Anna made a paper flag. In speech, say the closing marker with its ending (`tuin`, `tuokat`). Add aspect after process formation: `lang-sot-ok-il` is written `langsotokil` (“is speaking”).

## Word and sentence boundaries

Spaces mark word boundaries in writing; pauses and intonation signal boundaries in speech. Say `ye` to separate words explicitly when the break would otherwise be unclear: `mun ye tsen` makes clear that `mun tsen` is two words, not the compound `muntsen`. If a space alone is insufficient in writing, the rare explicit form is ` | `, as in `mun | tsen`. The script uses the same [vertical stroke](symbols/grouping/ye.svg).

The ordinary [sentence dot](symbols/grouping/ey.svg) `.` may be voiced as `ey` (short `e` followed by the glide `y`): `Munin.` can end with spoken `ey`. Keep romanized punctuation where needed (for example, `?` in `Sotsaamilam sot?`); `ey` voices the dot, not other sentence punctuation. `ey` and `ye` are punctuation, not roots, suffixes, or part-of-speech markers.

## Borrowing and grouping

| Written | Spoken | Function |
|---|---|---|
| `[ … ]` | `ka … tu` | Treat borrowed material as one concept without parsing its internal grammar. |
| `( … )` | `sha … lo` | Parse a native expression and treat the result as one unit. |

Show delimiters in writing. Say them when context, pauses, or intonation aren’t enough. Borrowing can preserve the original script and pronunciation; it marks a conventional label, not falsity or harm.

### Nested expressions and spoken chaining

`((sot sotsaamen) krenen duuk) tsenil.` — The conditioning relationship between hearing a sound and distress is changing.

```text
Full speech: sha sha sot sotsaamen lo krenen duuk lo tsenil.
Chained:     sot sotsaamen lo krenen duuk lo tsenil.
```

`lo` completes a unit for the next construction. Skip predictable opening `sha` markers in a left-branching chain, but say `sha` to open a separate right branch: `((A R B) T (C S D))` can be spoken `A R B lo T sha C S D lo lo`. Use full delimiters if needed.

## Participant groups

Use **`(SELECTOR member member …)`** as one subject or object. The selector is spoken first, inside the usual `sha … lo` group; the rest of the clause keeps its ordinary order. The [selector inventory](selectors.md) distinguishes how many members satisfy a claim from whether they participate jointly.

- `(sab [Anna] [Leo]) mokat.` — Anna and Leo each ate. They need not have shared a meal.
- `(jom [Anna] [Leo]) mokat.` — Anna and Leo ate together.
- `(nil [Anna] [Leo]) duuk.` — Neither is hurting. This says nothing about anyone outside the list.
- `(kush [Anna] [Leo]) duuk.` — At least one is hurting; both might be. With `yek` instead, exactly one is hurting, but the speaker does not say which.
- `(mer [Anna] [Leo] [Mara]) mokat.` — At least one ate and at least one did not. Unlike `kush`, `mer` rules out all three; unlike `yek`, it allows two.
- `[Anna] tekat (yek num len mun).` — Anna chose exactly one of resting, moving, and thinking. `yek` supplies the number; `tek` supplies the act of choosing.

## Directional questions with -am

**`-am` questions the marked element**, not an omitted participant. Attach it to a word or to a closing delimiter (`]am` / `)am`, spoken `tuam` / `loam` when the bracket word is said). The marked element stays in its usual position. There are no separate basic “who,” “what,” or “which” words.

| Treenmun | English |
|---|---|
| `[person]am sotsaamil sot?` | Who is currently hearing a sound? |
| `[person] sotsaamil sotam?` | What sound is the person currently hearing? |
| `[person] sotsaamilam sot?` | Is the person currently hearing a sound? |

## Relationships instead of possession

**`A Root-en B`** considers participants together through the root or compound. Their positions do not assign roles: the participants need not be an actor and an object. With only one explicit participant, it may occur before `Root-en` (`A Root-en`) without implying any particular role. `-en` is neutral about time, direction, possession, and identity; it does not derive a noun, adjective, or adverb.

`([coffee] lumen duuk) drekir.` — Harm is inferred from the relationship between coffee and distress through drinking. The drinker can remain implicit.

A following process applies to the grouped relationship as a whole: `(sot sotsaamen) suunil.` — Hearing a sound is currently relieving suffering. `-il` modifies relief, not hearing.

## Directional roles: muul and hat

**`muul`** (source) and **`hat`** (affected) go immediately before the participant they mark, including a whole borrowing or group. They do not move that participant or change the order of the construction. `Hat [Leo] dreken muul sot.` — In a harmful relationship, Leo is affected and a sound is a source.

Roles are optional and non-exclusive; marking one does not assign the opposite to others. A source need not act intentionally or be the sole cause. An affected participant need not be passive, conscious, harmed, or affected more than anyone else.

To use `muul` or `hat` as a predicate rather than a role marker, place an explicit boundary after it: `Sot muul. [Leo] hat.` — The sound is a source. Leo is affected. In speech a clear sentence break suffices, or the dot can be said as `ey`.

## Perspectives with -an

**`EXPRESSION ROOT-an PERSPECTIVE-FOCUS`** considers a concept, process, or relationship through the root’s lens. A sentence boundary ends a simple perspective; parentheses mark nested scope.

- `Duukosil sulan [Anna].` — Distress is ceasing, viewed through staying with Anna.
- `Mun tsenil muulan (huum treenen).` — Thought is changing, viewed through mindful attention to the breath as a source.

Perspectives can coexist. `muulan` (through the source) can translate as “because” or “because of” in context, but `-an` itself does not assert cause, means, or consequence. `hatan` (through the affected) does not inherently mean “therefore.”

`-en` constructs a relationship; `muul` and `hat` accent roles within it; `-an` chooses a lens.

## Scope limits

Questioning an entire relationship can request confirmation or clarification, depending on context. See the [specification](treenmun.md#5-grammar) for open rules on scope and composition.
