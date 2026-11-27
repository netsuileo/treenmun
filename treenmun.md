# Treenmun

*Thinking with awareness — a language for mindful reflection*

**Working specification · Lessons 1–2**

> Rang. Tsen. Shen.  
> Arise. Change. Cease.

## 1. Purpose

Treenmun is a Buddhist-inspired constructed language intended to complement, rather than replace, a speaker's ordinary language. It is designed for mindful thinking, meditation, journaling, everyday conversation and compassionate expression.

A learner should be able to use it from the first lesson. Instead of memorizing thousands of names for objects, the learner can borrow words and phrases from any language while gradually acquiring a small native vocabulary of processes and grammatical distinctions.

Its aesthetic is inspired by Sino-Tibetan languages: monosyllabic roots, regular grammatical modifiers, predominantly SOV syntax and a logographic writing system alongside a phonetic one. Toki Pona is another inspiration for its accessibility and minimalist vocabulary.

### Design principles

- Describe processes rather than fixed identities.
- Describe relationships rather than ownership.
- Distinguish observations, experiences and inferences.
- Distinguish desire, intention, action and consequences.
- Describe ethical conduct through harm, care and intentional action rather than inherent goodness or badness.
- Treat names and categories as useful linguistic conventions, not intrinsic essences.
- Acknowledge impermanence, non-self and dependent origination.
- Make unpleasant experiences, disagreements, boundaries and responsibility expressible without permanent judgments.
- Keep the language accessible, regular and usable even with very little vocabulary.

These principles guide the language's grammar; they are not a prohibition on discussing difficult or unwholesome thoughts. Karma is understood primarily in terms of intentional action, rather than as a synonym for everything pleasant or beneficial.

## 2. Name

**Treenmun** = `treen` (attend mindfully) + `mun` (think).

The head-final compound means *mindful thinking*, or *thinking with awareness*. Initial stress gives the pronunciation /ˈtreːn.mun/ under the current working phonology.

## 3. Phonology

### Established phonotactics

- Each semantic root is exactly one syllable.
- Roots start with a consonant and end with exactly one consonant.
- Initial consonant clusters are permitted; root-final clusters are not.
- Grammatical suffixes have the form **VC** (vowel + consonant).
- Long and short vowels are distinct.
- Primary stress falls on the first syllable of a native word, including compounds.
- There are no lexical tones in the current design.
- The independent borrowing markers `ka` and `tu` are CV exceptions.
- Foreign expressions and names are exempt from native phonotactics.

A general root template is `C(C…)V(ː)C`. Most current roots use no more than two onset consonants. The maximum permitted onset length and complete list of allowable clusters have not been finalized.

| Pattern | Example | Meaning |
|---|---|---|
| CVC | mun | think |
| CVːC | saam | experience |
| CCVC | kren | condition |
| CCVːC | treen | attend mindfully |
| VC | -en | relational constructor |
| CV | ka, tu | borrowing delimiters |

`sh`, `ts` and `ng` each represent a single consonant sound, not a cluster. `aa`, `ee`, `ii`, `oo`, `uu` represent long vowels rather than two syllables.

### Working sound inventory

| Class | Sounds |
|---|---|
| Short vowels | a, e, i, o, u |
| Long vowels | aa, ee, ii, oo, uu |
| Stops | p, t, k, b, d, g |
| Fricatives | s, z, sh, h, v |
| Affricates | ts, ch |
| Nasals | m, n, ng |
| Liquids | l, r |
| Approximants | w, y |

The overall inventory is provisional, not a requirement that all these sounds be used. The sound /v/ is used in the confirmed suffix `-ov`. Aspirated and unaspirated stops need not contrast. Accent variation is welcome as long as distinctions remain intelligible.

### Compounds and consonant boundaries

Native compounds are head-final: earlier roots specify the last root. A word may contain one or more roots followed by a sequence of VC grammatical suffixes.

```text
ROOT + ROOT + … + SUFFIX + SUFFIX + …
CVC    CCVC       VC       VC
```

Suffixes do not introduce adjacent consonants: `rang + il + om + ir → rangilomir`.

Compounds can introduce two or more adjacent consonants, e.g. `mun + rang → munrang`, or `tok + kren → tokkren`. A linking vowel, cluster simplification, or restrictions on which roots can be compounded are possible future solutions; no such rule has yet been adopted. Word-final consonant clusters remain forbidden.

## 4. Core dictionary

The following twenty roots are the current lesson vocabulary. The latest revisions are already applied: `dren → tsen`, `nyam → saam`, `snem → shen → suun` (relieve suffering), and `shent → shen` (cease). The current meanings of **suun** and **shen** are distinct.

### Lesson 1

| Root | Core meaning |
|---|---|
| rang | arise, emerge |
| shen | cease, end |
| tsen | change, transform |
| tok | do, act; affirmative response: yes, indeed |
| zum | use |
| len | go, move |
| saam | experience, perceive, feel |
| mun | think, thought |
| treen | attend mindfully, awareness |
| kren | condition, contribute to |

### Lesson 2

| Root | Core meaning |
|---|---|
| kan | eat |
| lum | drink |
| num | sleep, rest |
| men | sight, visual modality |
| wen | sound, auditory modality |
| vak | speak |
| maak | make, create |
| sel | want, desire |
| drek | harm, cause harm |
| suun | relieve suffering, alleviate pain or distress |

`men` and `wen` name sensory modalities, not acts of seeing or hearing. Head-final compounds with `saam` (experience, perceive, feel) express perception in those modalities; hearing does not imply intentional listening.

| Signs | Compound | Meaning |
|---|---|---|
| ![mensaam](svg/mensaam.svg) | `mensaam` (`men` + `saam`) | perceive visually, see |
| ![wensaam](svg/wensaam.svg) | `wensaam` (`wen` + `saam`) | perceive auditorily, hear |

Roots are intended to have flexible grammatical functions: for instance, `mun` can refer to thought or thinking, depending on construction. Exact rules for nominalization and argument structure remain to be developed.

## 5. Basic syntax

The normal clause order is **Subject – Object – Process (SOV)**. The process comes last, and understood participants may be omitted. A process can also occur without an agent.

| Treenmun | English |
|---|---|
| Anna ka bread tu kan. | Anna eats bread. |
| Ka music tu wensaam. | Hearing music. |
| Ka home tu len. | Going home. |
| Ka fear tu rang. | Fear arises. |
| Ka fear tu tsen. | Fear changes. |
| Ka fear tu shen. | Fear ceases. |
| Ka music tu ka joy tu kren. | Music contributes to joy. |

`kren` expresses a contributing condition, not necessarily a sole or sufficient cause. Bare predicates do not specify tense or aspect unless context does so.

### Affirmative responses

**`Tok!`** is a standalone affirmative response meaning “Yes!” or “Indeed!” It affirms the preceding question or statement; its process meaning remains “do, act.”

### No pronouns or grammatical person

There are no native personal pronouns, no first/second/third-person agreement and no grammatical gender. Names are used when clarification is needed; otherwise participants are omitted. There is no general native category of "person" planned, and titles and honorific hierarchies are avoided.

There are no irregular conjugations or declensions, articles or agreement markers in the current design.

### No equative copula or fixed identities

Treenmun avoids an unrestricted "X is Y" construction. Properties and classifications are expressed through observable behavior, experience, function, or conventional designation.

| Ordinary expression | Mindful formulation |
|---|---|
| I am angry. | Anger arises. |
| He is a good cook. | Cooking contributes to enjoyment. |
| This is a chair. | Sitting on the object is possible. |
| She is cruel. | Harmful actions occur. |
| I am a failure. | An intended outcome did not arise; a thought of failure arises. |

This does not prohibit describing ordinary properties or legal and social relationships accurately. The relevant constructions for precise descriptions are still to be developed.

## 6. Borrowed concepts: ka … tu

`ka` opens a foreign or conventionally defined concept; `tu` closes it.

```text
ka [word, phrase, name, or quotation from any language] tu
```

The enclosed material is exempt from Treenmun's native grammar and sound rules. It can be treated as a single concept or quoted thought in the surrounding clause. The brackets acknowledge that the label is conventional, not that it is false or inherently harmful.

| Treenmun | English |
|---|---|
| Ka computer tu zum. | Using a computer. |
| Ka meditation tu tok. | Meditating. |
| Ka tomorrow tu mun. | Thinking about tomorrow. |
| Ka I must finish everything today tu rang. | The thought "I must finish everything today" arises. |

Foreign scripts may be preserved inside the enclosure. Escaping and nesting delimiters have not yet been specified.

## 7. Grammar endings

The VC rule is established. The table below records the latest **working pronunciation proposals** for the nine endings originally taught in Lessons 1–2. The meanings and existing written symbols stay the same. `-en` already complied; the other eight individual lesson forms have not been separately ratified.

Four additional endings—`-ov`, `-er`, `-ul` and `-um`—are confirmed forms and functions in Treenmun, described in section 9. Together with the nine lesson endings, they bring the grammar inventory to thirteen suffixes.

| Current working form | Previous form | Function |
|---|---|---|
| -en | -en | construct a relationship defined by the root |
| -ek | -ne | negation: not |
| -om | -mo | possibility: may, can |
| -us | -su | intention: intend to |
| -il | -li | ongoing aspect |
| -at | -ta | completed aspect |
| -am | -ma | direct inquiry towards the marked element |
| -ed | -de | direct observation |
| -ir | -rin | inference |

### Examples

| Treenmun | English |
|---|---|
| kanil | currently eating |
| lumat | finished drinking |
| lenus | intend to go |
| tokom | may act / can act |
| drekek | not cause harm |
| numam | sleep? |
| numilam | currently sleeping? |
| rang | arise |
| ranged | arising, directly observed |
| rangir | arising, inferred |
| rangilomir | inferred to be possibly arising now |
| zumen | relationship through use |

Aspect is not the same as tense: `-il` marks an unfolding process and `-at` a completed one. Evidence markers describe the basis for a statement, not its guaranteed truth. All endings are optional; a learner can use a bare root wherever additional detail is unnecessary.

### Modifier order

The original default template, updated to VC forms, is:

```text
ROOT → [derivational modifier] → [aspect] → [negation]
     → [modality] → [evidence] → [question]
```

`-en` has a separate relational function. The template above describes predicate endings; `-am` can also attach to names, borrowed concepts (after `tu`), and relational constructions. A more general scope rule has been proposed, in which each successive suffix operates on the preceding expression. For example, this could distinguish `drekekus` (intend not to harm) from `drekusek` (not intend to harm). The latter reverses the default order; this is a proposal, not yet a finalized grammar rule.

### Directional questions with -am

The suffix **-am** directs inquiry towards the element it marks: **request information or clarification concerning this element**. It marks an existing phenomenon, process, or relationship rather than introducing an unknown participant. Separate basic interrogative words such as “who,” “what,” and “which” are unnecessary.

Attach it to a root or compound (`wensaamam`), an aspect-marked process (`wensaamilam`), a relational form (`wensaamenam`), or a name. For a borrowed concept, attach it after the closing `tu`: `ka music tuam`. Its scope is the entire enclosed expression.

| Treenmun | Direction of inquiry |
|---|---|
| `Ka person tuam ka music tu wensaamil?` | Who is currently hearing music? |
| `Ka person tu ka music tuam wensaamil?` | What music is the person currently hearing? |
| `Ka person tu ka music tu wensaamilam?` | Is the person currently hearing music? |
| `Ka food tuam sel?` | What food is wanted? |
| `Ka band tu ka name tuam zumen?` | What name is used in relation to the band? |

Only the direction of inquiry changes; the underlying expression keeps its structure. Participants may be omitted when understood, but omission does not itself ask a question or identify a participant. For example, `Ka music tuam wensaamil?` can mean “What music are you hearing?” when context supplies the hearer.

`-en` constructs a relationship; `-am` directs inquiry within it or towards it as a whole. Questions about location, time, conditions, method, or quantity likewise mark the relevant element. Multiple markers, nested relational scope, and the exact readings of questions about whole relationships are not specified here.

## 8. Relationships instead of possession

Treenmun has no grammatical possessive. The suffix **-en** constructs a relationship whose nature is defined by its root or compound: **consider these phenomena together through this relationship**.

```text
[Participant A] + [Participant B] + [Root-en]
[Participants + Root-en] + [Process]
```

For example, `Anna ka guitar tu zumen.` connects Anna and the guitar through use. It does not assert ownership, identity, inherent qualities, or that use is occurring now. Participants may be omitted when understood or intentionally unspecified; `-en` does not determine their identity or number.

| Form | Meaning |
|---|---|
| `zumen` | relationship through use |
| `wensaamen` | relationship through hearing |
| `mensaamen` | relationship through seeing |
| `saamen` | relationship through experience |
| `munen` | relationship through thinking |
| `treenen` | relationship through mindful attention |
| `maaken` | relationship through creation |
| `selen` | relationship through desire |
| `krenen` | relationship through conditioning |

Relational participants need not be literal actor/object arguments of the root. The root gives the relationship its organizing process; context supplies unstated participants and connections. For example, `Ka coffee tu ka anxiety tu lumen drekir.` brings coffee and anxiety together through drinking and infers harm from that relationship. It does not say that coffee drinks anxiety, require a direct connection between them, or require the drinker to be named. Such constructions express relationships considered together in thought, without asserting an inherent connection between their participants.

A relationship can itself be treated as a phenomenon that arises, changes, ceases, or participates in another process. The process following the construction applies to the relationship as a whole.

| Treenmun | English |
|---|---|
| `Anna ka guitar tu zum.` | Anna uses a guitar. |
| `Anna ka guitar tu zumil.` | Anna is currently using a guitar. |
| `Anna ka guitar tu zumat.` | Anna has finished using a guitar. |
| `Anna ka guitar tu zumen.` | Anna and the guitar are considered together through use. |
| `Ka music tu wensaamen suun.` | Hearing music relieves suffering. |
| `Ka fear tu treenen suunom.` | Mindfully attending to fear may relieve suffering. |
| `Anna ka guitar tu zumen suunil.` | Anna’s use of the guitar is currently relieving suffering. |

**-en is temporally neutral:** it neither asserts nor denies current activity, duration, permanence, or habituality. In `wensaamen suunil`, `-il` modifies relief of suffering, not the hearing relationship.

The construction may translate into an English phrase, relative clause, or statement, but `-en` is not a noun-, adjective-, or adverb-forming suffix or an identity copula. It always constructs a relationship, rather than selecting one participant.

Relationships can participate in further relationships. Formal grouping of nested constructions, explicit participant selection, more than two explicit participants, and attachment of other suffixes to the same relational root are not specified here.

## 9. Negation and related operations

There is an important distinction between not doing something, acting against it, expressing its semantic opposite and undoing its effects. The endings `-ov`, `-er`, `-ul` and `-um` are confirmed members of Treenmun, in addition to the nine lesson endings. Their forms and functions are included in the current core vocabulary.

| Current form | Former form | Meaning | Status |
|---|---|---|---|
| -ek | -ne | logical negation: not X | existing function; VC form proposed |
| -ov | -vo | counteract or prevent X | confirmed |
| -er | -re | semantic opposite of X | confirmed |
| -ul | -ul | reverse or undo effects of X | confirmed |
| -um | -mu | absence / without X | confirmed |

| Example form | Meaning |
|---|---|
| drekek | not harm |
| drekov | counteract harm |
| drekul | undo or repair the effects of harm |
| suun | relieve suffering (an independent root) |
| rangov | prevent arising |
| ranger | opposite of arising, where defined |

A semantic opposite is not necessarily a logical complement; not every root has an unambiguous opposite. Other related meanings (inability, prohibition, cessation, reduction, failure) can be considered later, preferably expressed using existing roots and compositional grammar when possible.

## 10. Writing system

Treenmun is intended to have two interchangeable writing systems:

1. **Logographic:** one sign for each native root and grammatical ending.
2. **Phonetic:** a systematic sound-based script, not yet designed. Latin romanization serves as the current phonetic notation.

Both can be mixed. Borrowed expressions can appear in their original script between corner-like enclosure signs. A goal is to make each logograph correspond to a consistent native pronunciation. Where phonetic forms have been revised, the sign can remain unchanged.

### Design rules

- Roots should be visually distinctive, preferably writable in one to three simple strokes.
- Suffix signs should be smaller than root signs, and quick to attach.
- Reuse graphical elements when their meanings are related.
- Prioritize handwriting over ornamental complexity.

### Root signs: current SVG forms

These descriptions follow the current glyphs in [`svg/`](svg/). They describe the visible strokes and shared elements rather than earlier pictographic concepts.

| Root | Sign description |
|---|---|
| rang | rounded arch, open below, with a detached centered dot above |
| shen | upward-opening arc with a detached centered dot below; vertical reflection of rang |
| tsen | two identical horizontal wave strokes, one above the other |
| tok | horizontal wave crossed by a rising 45-degree diagonal |
| zum | broad hook curving around the right side, with a small closed loop at its lower-left end |
| len | single S-shaped movement stroke with balanced turns |
| saam | tall open-topped vessel with straight upper sides, a rounded bowl below, and an interior dot; represents experience, perception, or feeling |
| mun | single open coil with a short 45-degree inward finish |
| treen | wide upper eye arc and narrower lower arc, with separate centered vertical ticks above and below |
| kren | horizontal crossbar with two short diagonal supports extending downward and outward, and a detached centered dot above |
| kan | bowl-shaped mouth with a short horizontal stroke inside; shares the lower vessel curve of saam and lum |
| lum | compact S-shaped pouring stroke above the same rounded vessel curve used in kan and saam |
| num | closed lower eyelid with three downward lashes; the outer lashes are diagonal |
| men | two reflected eyelid arcs, open at both ends, with a centered dot; represents sight or the visual modality |
| wen | sideways semicircular arc with a dot inside; represents sound or the auditory modality and reuses the arc of rang and shen |
| vak | left-pointing mouth chevron with three separate sound rays extending to the right |
| maak | two offset, opposing chevrons with unjoined tips; the pair is rotationally symmetric |
| sel | rising curved reach ending in a small closed loop at the upper right; shares its loop with zum |
| drek | tall continuous jagged stroke with two sharp horizontal reversals and 45-degree diagonals |
| suun | open V formed by two 45-degree strokes, with a detached centered dot above; distinct from the rounded vessel of saam |

The compound SVGs `treenmun`, `munrang`, `tokkren`, `mensaam`, and `wensaam` place the unchanged constituent root signs side by side in pronunciation order. The modality and perception meanings use the existing `men`, `wen`, and `saam` glyphs without alteration.

### Grammatical signs

The established latest aspect-sign decisions are particularly important: the old labels `-li` and `-ta` refer to the same grammatical functions and glyphs now provisionally pronounced `-il` and `-at`.

All suffix SVGs include a common lower ring, with a distinguishing mark above it. The descriptions below include that ring. The borrowing signs `ka` and `tu` are matching enclosure corners, not ring-based suffixes.

| Form | Function | Sign description / status |
|---|---|---|
| ka | open borrowing | top-left corner with equal horizontal and vertical arms, like `┌` |
| tu | close borrowing | bottom-right corner, like `┘`; 180-degree rotation of ka |
| -en | relationship | one horizontal stroke above the common lower ring |
| -il (formerly -li) | ongoing | one horizontal stroke with a centered dot above it, over the common lower ring |
| -at (formerly -ta) | completed | two closely spaced horizontal strokes with a centered dot above them, over the common lower ring |
| -ek (formerly -ne) | negation | one rising 45-degree diagonal above the common lower ring |
| -om (formerly -mo) | possibility | continuous horizontal S-wave, with a left crest and right trough, above the common lower ring |
| -us (formerly -su) | intention | pointed peak formed by two straight 45-degree strokes above the common lower ring |
| -am (formerly -ma) | question | proposed symmetric upward-opening fork with a short downward stem above the common lower ring |
| -ed (formerly -de) | direct observation | two equal rings stacked vertically, with a centered dot inside the upper ring |
| -ir (formerly -rin) | inference | three evenly spaced dots in a horizontal row above the common lower ring |
| -ov (formerly -vo) | counteraction | lower-left angle opening upward and right, formed by a rising diagonal and a horizontal base, above the common lower ring |
| -er | opposite | Z-shaped mark with equal horizontal bars and a 45-degree diagonal above the common lower ring |
| -ul | undoing | upper-left angle opening downward and right, formed by a horizontal top and a diagonal, above the common lower ring; vertical reflection of the upper mark of -ov |
| -um | absence | rounded semicircular arch, open below, above the common lower ring; distinct from the straight-sided peak of -us |

Schematic approximation of the three related horizontal-line signs, including their common lower ring:

```text
          •            •
  ─       ─            ─
                       ─
  ○       ○            ○
 -en     -il          -at
```

## 11. Practical usage

### Everyday phrases

| Treenmun | English |
|---|---|
| Ka tiredness tu rang. | Tiredness arises. |
| Ka tea tu lumil. | Currently drinking tea. |
| Ka breakfast tu kanat. | Finished eating breakfast. |
| Ka work tu tokus. | Intend to work. |
| Ka computer tu zumil. | Currently using a computer. |
| Ka music tu wensaamam? | Hearing music? |
| Ka coffee tu sel. | Desire for coffee. |
| Ka coffee tu lumus. | Intend to drink coffee. |
| Ka song tu maakus. | Intend to create a song. |
| Numus. | Intend to sleep. |

### Mindful reflection

```text
Ka fear tu rang.
Ka fear tu saam.
Ka fear tu treen.
Ka uncertainty tu ka fear tu krenom.
Ka fear tu tsenom.
Ka fear tu shenom.
```

Fear arises. Fear is experienced. Attention is directed toward fear. Uncertainty may contribute to fear. Fear may change. Fear may cease.

```text
Ka argument tu sel.
Ka speech tu drekom.
Ka anger tu treenus.
Ka suffering tu suunus.
```

Desire to argue arises. Speech may cause harm. Intend to attend mindfully to anger. Intend to relieve suffering.


### Day-one learning approach

Learn the ten roots of Lesson 1 and the five basic grammatical constructions (the borrowing pair and four endings). Borrow everything else. Add the ten roots and five endings of Lesson 2 only when useful. Further grammar should arise from actual needs encountered in daily practice rather than from the desire to make a complete language immediately.

## 12. Status and next decisions

**Current core:** 20 roots, 13 suffixes (9 lesson endings plus the 4 confirmed endings `-ov`, `-er`, `-ul` and `-um`), and 2 borrowing markers — 35 morphemes.

**Established:** monosyllabic roots with optional initial clusters and one final consonant; long vowels; initial stress; VC suffix structure; `ka … tu`; SOV default; absence of personal pronouns, possessive grammar, titles and unrestricted equative copula; the twenty root meanings and the change `shent → shen`; the nine lesson suffix functions; and the forms and functions of `-ov`, `-er`, `-ul` and `-um`.

**Still provisional:** the eight lesson VC suffix pronunciations other than `-en`; detailed phoneme inventory, onset restrictions and compound linking rules; generalized scope and ordering of stacked suffixes; grouping of nested relationships, participant selection and interaction of -en with other suffixes; argument and location markers; quantification and time reference; explicit ethical vocabulary for karma and consequences; exact digital glyph outlines and the dedicated phonetic script.

---

*Let the language grow through experience.*

**Rang. Tsen. Shen.**
