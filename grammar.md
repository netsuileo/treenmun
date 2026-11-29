# Treenmun grammar

[Overview](README.md) · [Vocabulary](vocabulary.md) · [Selectors](selectors.md) · [Suffixes](suffixes.md) · [Specification](treenmun.md)

## Basic clauses

Default order is **Subject – Object – Process**: `[Anna] [bread] kan.` — Anna eats bread. Omit participants supplied by context; a process need not have an agent. Bare predicates leave tense and aspect to context. `Tok!` means “Yes!” or “Indeed!”

`[Anna] [the station] dom. [the train] guunil.` — Anna is at the station. She is waiting for the train. `dom` is the first clause’s process, not a marker on the place; the second clause leaves Anna implicit.

Treenmun has no native personal pronouns, grammatical gender, person agreement, articles, irregular conjugations or declensions, or grammatical possession. Use names when needed. Prefer descriptions of processes, functions, and relationships over unrestricted “X is Y” claims; avoid titles and honorific hierarchies.

Compounds are head-final: earlier roots specify the last. See [phonology](treenmun.md#3-phonology) for word shape and [suffixes](suffixes.md#combining-suffixes) for optional predicate endings and their order.

## Borrowing and grouping

| Written | Spoken | Function |
|---|---|---|
| `[ … ]` | `ka … tu` | Treat borrowed material as one concept without parsing its internal grammar. |
| `( … )` | `sha … lo` | Parse a native expression and treat the result as one unit. |

Show delimiters in writing. Say them when context, pauses, or intonation aren’t enough. Borrowing can preserve the original script and pronunciation; it marks a conventional label, not falsity or harm.

### Nested expressions and spoken chaining

`(([music] sotsaamen) [joy] krenen) tsenil.` — The conditioning relationship between hearing music and joy is changing.

```text
Full speech: sha sha ka music tu sotsaamen lo ka joy tu krenen lo tsenil.
Chained:     ka music tu sotsaamen lo ka joy tu krenen lo tsenil.
```

`lo` completes a unit for the next construction. Skip predictable opening `sha` markers in a chain, but say `sha` to open a separate branch: `((A B R) (C D S) T)` can be spoken `A B R lo sha C D S lo T lo`. Use full delimiters if needed.

## Participant groups

Use **`(SELECTOR member member …)`** as one subject or object. The selector is spoken first, inside the usual `sha … lo` group; the rest of the clause keeps its ordinary order. The [selector inventory](selectors.md) distinguishes how many members satisfy a claim from whether they participate jointly.

- `(sab [Anna] [Leo]) [bread] kanat.` — Anna and Leo each ate bread. They need not have shared a meal.
- `(jom [Anna] [Leo]) [bread] kanat.` — Anna and Leo ate bread together.
- `(nil [Anna] [Leo]) duuk.` — Neither is hurting. This says nothing about anyone outside the list.
- `(kush [Anna] [Leo]) duuk.` — At least one is hurting; both might be. With `yek` instead, exactly one is hurting, but the speaker does not say which.
- `[Anna] (yek [bread] [rice] [fruit]) tekat.` — Anna chose exactly one of bread, rice, and fruit. `yek` supplies the number; `tek` supplies the act of choosing.

## Directional questions with -am

**`-am` questions the marked element**, not an omitted participant. Attach it to a word or to a closing delimiter (`]am` / `)am`, spoken `tuam` / `loam` when the bracket word is said). There are no separate basic “who,” “what,” or “which” words.

| Treenmun | English |
|---|---|
| `[person]am [music] sotsaamil?` | Who is currently hearing music? |
| `[person] [music]am sotsaamil?` | What music is the person currently hearing? |
| `[person] [music] sotsaamilam?` | Is the person currently hearing music? |

## Relationships instead of possession

**`A B Root-en`** considers participants together through the root or compound. Roles may be implicit and need not be literal actor/object arguments. `-en` is neutral about time, direction, possession, and identity; it does not derive a noun, adjective, or adverb.

`([coffee] [anxiety] lumen) drekir.` — Harm is inferred from the relationship between coffee and anxiety through drinking. The drinker can remain implicit.

A following process applies to the grouped relationship as a whole: `([music] sotsaamen) suunil.` — Hearing music is currently relieving suffering. `-il` modifies relief, not hearing.

## Directional roles: muul and hat

**`muul`** (source) and **`hat`** (affected) mark the immediately following participant, including a whole borrowing or group. `Hat [Leo] muul [smoking] dreken.` — In a harmful relationship, Leo is affected and smoking is a source.

Roles are optional and non-exclusive; marking one does not assign the opposite to others. A source need not act intentionally or be the sole cause. An affected participant need not be passive, conscious, harmed, or affected more than anyone else.

To use `muul` as a predicate rather than a role marker, end the statement explicitly: `[Leo] muul. [smoking] dreken.`

## Perspectives with -an

**`EXPRESSION ROOT-an PERSPECTIVE-FOCUS`** considers a concept, process, or relationship through the root’s lens. A sentence boundary ends a simple perspective; parentheses mark nested scope.

- `[hunger] shenil kanan [bread].` — Hunger is ceasing, viewed through eating bread.
- `[fear] tsenil muulan ([breath] treenen).` — Fear is changing, viewed through mindful attention to the breath as a source.

Perspectives can coexist. `muulan` (through the source) can translate as “because” or “because of” in context, but `-an` itself does not assert cause, means, or consequence. `hatan` (through the affected) does not inherently mean “therefore.”

`-en` constructs a relationship; `muul` and `hat` accent roles within it; `-an` chooses a lens.

## Scope limits

Questioning an entire relationship can request confirmation or clarification, depending on context. See the [specification](treenmun.md#5-grammar) for open rules on scope and composition.
