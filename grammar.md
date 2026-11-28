# Treenmun grammar

[Overview](README.md) · [Vocabulary](vocabulary.md) · [Suffixes](suffixes.md) · [Specification](treenmun.md)

## Basic clauses

Normal order is **Subject – Object – Process (SOV)**. Omit understood participants; a process need not have an agent. Bare predicates do not specify tense or aspect.

| Treenmun | English |
|---|---|
| `[Anna] [bread] kan.` | Anna eats bread. |
| `[fear] rang.` | Fear arises. |
| `Tok!` | Yes! / Indeed! |

There are no native personal pronouns, grammatical gender, person agreement, articles, irregular conjugations, or grammatical possession. Use names when needed. Avoid titles, honorific hierarchies, and unrestricted “X is Y” identity claims; describe processes, functions, and relationships instead.

## Borrowing and grouping

| Written delimiters | Spoken names | Function |
|---|---|---|
| `[ … ]` | `ka … tu` | Treat borrowed material as one concept, without parsing it as Treenmun. |
| `( … )` | `sha … lo` | Parse the Treenmun expression inside and treat the result as one unit. |

Always show the delimiters of a borrowing or explicit group in writing. In speech, pronounce them when the boundaries would otherwise be unclear; pauses, intonation, and context can make them unnecessary. Bracket words are independent markers, not roots or suffixes.

`[I must finish everything today] rang.` — The thought “I must finish everything today” arises. Borrowed material retains its own script, sounds, and grammar; the enclosure marks a conventional label, not falsity or harm.

### Nested expressions and spoken chaining

A grouped expression can be an input to the next construction. In `(([music] sotsaamen) [joy] krenen) tsenil.`, hearing music is first grouped as one relationship, then related to joy through conditioning. `tsenil` applies to the whole conditioning relationship.

```text
Full speech:  sha sha ka music tu sotsaamen lo ka joy tu krenen lo tsenil.
Chained:      ka music tu sotsaamen lo ka joy tu krenen lo tsenil.
```

In a chain, `lo` completes the current unit so the next construction can use it. Predictable opening `sha` markers need not be announced: `((((A B R) C S) D T) P)` can be spoken `A B R lo C S lo D T lo P lo`. Say `sha` to start a separate branch rather than extend the completed unit: `((A B R) (C D S) T)` can be spoken `A B R lo sha C D S lo T lo`. Use full delimiters if the shortened reading would be ambiguous.

## Roots, compounds, and endings

Native words consist of **ROOT + ROOT + … + SUFFIX + …**. Compounds are head-final: earlier roots specify the last. `pas` (visual modality) and `sot` (auditory modality) combine with `saam` (experience, perceive, feel): **passaam** = see; **sotsaam** = hear, without implying intentional listening.

Roots are monosyllabic, consonant-initial and single-consonant-final. Initial clusters and long vowels are permitted; stress falls on the first syllable. Suffixes are VC; `ka`, `tu`, `sha`, and `lo` are independent CV markers. See [phonology](treenmun.md#3-phonology).

## Grammatical endings

All fourteen [suffixes](suffixes.md) are optional. Aspect is not tense; evidence markers state the basis of a claim, not its guaranteed truth. Negation, counteraction, semantic opposition, undoing, and absence are distinct; not every root has an unambiguous opposite.

Default predicate-ending order:

```text
ROOT → [derivational modifier] → [aspect] → [negation]
     → [modality] → [evidence] → [question]
```

`-en` constructs relationships and `-an` introduces perspectives separately from this predicate template; `-am` can mark elements other than predicates.

## Directional questions with -am

**-am directs inquiry towards the element it marks**, rather than introducing an unknown participant. Attach it to a root, compound, name, or relationship. For a whole borrowing or group, write `am` immediately after its closing delimiter (`]am` or `)am`); with the closing marker spoken, these are `tuam` and `loam`. No separate basic words for “who,” “what,” or “which” are needed.

| Treenmun | English |
|---|---|
| `[person]am [music] sotsaamil?` | Who is currently hearing music? |
| `[person] [music]am sotsaamil?` | What music is the person currently hearing? |
| `[person] [music] sotsaamilam?` | Is the person currently hearing music? |

Omission leaves a participant implicit; `-am` explicitly asks for clarification. Context supplies omitted participants, not the suffix.

## Relationships instead of possession

**-en constructs a relationship defined by its root or compound:** consider these phenomena together through this relationship.

```text
PARTICIPANTS ROOT-en
(PARTICIPANTS ROOT-en) PROCESS
```

`[Anna] [guitar] zumen.` connects Anna and the guitar through use, without asserting ownership, identity, inherent qualities, or current activity. Participants may be implicit and need not be literal actor/object arguments of the root.

`([coffee] [anxiety] lumen) drekir.` connects coffee and anxiety through drinking and infers harm from that relationship. The drinker and intermediate connections can remain implicit.

The whole relationship can participate in another process: `([music] sotsaamen) suunil.` — Hearing music is currently relieving suffering. Here `-il` modifies relief, not hearing.

`-en` is temporally neutral, not a noun-, adjective-, or adverb-forming suffix. English phrases, relative clauses, and statements can express different perspectives on the same relationship.

## Directional roles: muul and hat

Place **muul** (source) or **hat** (affected) immediately **before the participant whose role it accents**. Scope is forward only; a borrowed participant is the whole `[ … ]` expression.

| Treenmun | Directional accent |
|---|---|
| `Hat [Leo] [smoking] dreken.` | Leo is affected in the harmful relationship. |
| `[Leo] muul [smoking] dreken.` | Smoking is a source in the harmful relationship. |
| `Hat [Leo] muul [smoking] dreken.` | Leo is affected; smoking is a source. |

The relationship stays primary. Roles are optional and non-exclusive; marking one does not assign the opposite to others. Source does not imply intention or sole causation; affected does not imply passivity, conscious experience, harm, or greater impact than on others.

A role root directly before a participant does **not** act backwards as the preceding participant’s predicate. To express independent predication followed by another statement, use an explicit boundary: `[Leo] muul. [smoking] dreken.` — Leo is a source. Smoking participates in a harmful relationship.

## Perspectives with -an

**-an means: view this phenomenon through the perspective supplied by the root.** It can frame a concept, process, or relationship; it is not inherently a causal connective or an instrumental case.

```text
EXPRESSION ROOT-an PERSPECTIVE-FOCUS
```

| Form | Perspective |
|---|---|
| `muulan` | through the source or sourcing |
| `hatan` | through what is affected or undergoing influence |
| `lenan` | through movement |
| `kanan` | through eating |
| `maakan` | through creation |
| `saaman` | through experience |
| `treenan` | through mindful attention |
| `zuman` | through use |

`[hunger] shenil kanan [bread].` — Hunger is ceasing, viewed through eating bread.

`[room] tsenil maakan [table].` — The room is changing, viewed through creating a table.

`[fear] tsenil muulan ([breath] treenen).` — Fear is changing, viewed through mindful attention to the breath as a source; context may translate this as “because of mindful attention to the breath.”

The root defines the lens. `muulan` may express “because / because of” in context, but does not assert sole causation or certainty; `hatan` does not inherently mean “therefore.” The same phenomenon can be considered through several non-exclusive perspectives. Use a sentence boundary to end a simple perspectival expression, or parentheses to make the scope explicit. Interaction with other suffixes needs further rules.

**-en constructs a relationship; role roots before participants accent their roles within it; -an chooses a lens through which to consider an expression.**

## Scope limits

Parentheses mark nested structure, but participant selection, more than two explicit relational participants, general suffix reordering, and multiple or nested questions still need further rules. **-en-am** can question a relationship, but its precise confirmation/description reading depends on context. Borrowing-delimiter nesting and escaping are not specified.
