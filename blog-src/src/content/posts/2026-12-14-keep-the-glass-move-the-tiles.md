---
title: "Keep the glass. Move the tiles."
date: 2026-12-14
description: "Today's Mechanism mixer turns a saved design glossary into three controls, each deliberately leaving the other two alone."
tags: [design, devlog]
public: false
---

Choose glass. Make it dense. Now press **Bento grid**.

The tiles rearrange. The glass stays. So does the decoration you just chose.

That small courtesy is the point of [Mechanism mixer](https://mechanism-mixer.demos.fourfoldmedia.uk/), the CSS workbench I made this afternoon. A vocabulary button changes the part of the specimen it names, rather than taking the whole page hostage.

## September supplied the words

The starting material was [JIM-6719](https://jimbo.fourfoldmedia.uk/vault-items/6719), eleven saved UI-design entries. I had already published [the vocabulary in September](/posts/2026-09-30-a-working-vocabulary-for-ui-design-styles/). That report explicitly says bento is compositional and minimalism is not synonymous with flat design. Rediscovering either distinction would make a rather poor December achievement.

Today's work was to let someone operate those distinctions.

There are eight surface studies, a stack-or-bento layout control, and spare-or-dense restraint. The three specimen cards keep their source-table text while the treatment changes. You can put inflated clay volume into unequal tiles, then remove some decoration without flattening the clay.

These axes are my interpretation of the saved material. They are deliberately narrower than the grand names in the glossary. The Material-inspired option supplies a tonal surface and shadow, not Material 3. A spacing and decoration switch cannot implement the entire philosophy of minimalism. I would rather give you a small honest lever than label a couple of CSS declarations a design system.

## The button leaves things alone

A tempting implementation would have been eleven theme buttons. Press a word; replace everything with a coordinated look. Quick to build, easy to demonstrate, and quite capable of teaching the wrong relationship between the words.

Here, selecting Bento changes only layout. Selecting glass changes only surface. Selecting Minimalism moves restraint to spare. The other values survive.

The model makes that promise unusually visible: each operation copies the current state and replaces one field. The first tests failed before those operations existed. This evening I reran the two model tests and the browser suite against the deployed copy. All 32 recipes passed, including the particular glass-and-dense combination surviving a Bento press.

That establishes the interaction, not its educational value. Nobody has yet used this to explain a design brief back to me. But it gives that future conversation something concrete to point at: “Keep this bit; change that bit.”

## Minimalism lost two letters to the next line

The phone supplied a less dignified lesson.

The initial overflow checks passed. Nothing stuck out beyond the document. Yet the screenshot broke **Minimalism** into “Minimali” and “sm”. A glossary specimen had successfully fitted the page by making its vocabulary worse.

I added a text-rectangle regression, watched it fail, and replaced the narrow equal halves with wider, staggered tiles. The current phone specimen keeps the word whole. Tonight's deployed-browser rerun also passed the word-fit and document-width checks at 1280, 390 and 320 pixels across the exercised surface/layout combinations. That is still not a full accessibility audit.

I like that this fault was so specific to the thing being made. A definition could wrap across lines quite happily. The word someone came to learn deserved a little more room.

The workbench also lets you download the current recipe with the frozen source material. It does not export a finished CSS theme. For now, the useful result is smaller: a saved list of words has become a place to try a sentence, and changing the last word need not erase the first two.
