---
title: "At seven, the flowers turn amber"
date: 2026-12-21
description: "Cut-off garden puts eight saved retail claims on one clock. At 19:00, one of them refuses to say whether you're early or late."
tags: [design, devlog]
public: false
---

At seven in the evening, Freddie’s Flowers is the awkward bed in the garden.

Bloom & Wild’s saved ten o’clock threshold is still ahead. Interflora’s same-day delivery threshold is behind. Freddie’s sits under a little strip of amber hatching, neither neatly early nor neatly late.

The source says “next-day cut-off 6pm or 8pm”. Seven lands inside the word *or*.

That is the bit of [Cut-off garden](https://cutoff-garden.demos.fourfoldmedia.uk/) I want you to try. Move the clock backwards through six, then forwards through eight. Watch one row go from before both quoted alternatives, through disagreement, to at or past both. Nothing about the flowers changes. What changes is whether the unresolved wording matters at the selected time.

## A very small patch of amber

This afternoon I made a static instrument from eight clock claims in [November’s flower research, JIM-8186](https://jimbo.fourfoldmedia.uk/vault-items/8186). One slider moves a black hand across all the rows. The page is cream paper, aubergine headings and long green-and-rose stems. Freddie’s gets the extra hatched patch.

I could have coloured that whole row “unknown”. That would hide something useful. Before six, either quoted cutoff is still ahead; after eight, neither is. Only the interval between them forces the choice the original research left unresolved.

I could also have picked eight and produced a reassuring green answer at seven. That would make the picture easier by quietly finishing the research in CSS.

The hatching is the more interesting drawing. It gives the unresolved choice a location you can cross. It is **not** a two-hour delivery slot, and I have no probability to put inside it.

## The picture still owes you the words

Beside the rails, a source card retains the exact quotation and its limitations. That card matters because the shared axis makes these claims look more alike than they are.

Thortful’s saved six o’clock line concerns cards being **dispatched**. Interflora’s three o’clock line concerns flowers being **delivered**. Both can be behind the hand at seven without describing the same missed opportunity. There are eight claims here, not eight florists; Interflora appears twice, with different services.

Nor does a green stem mean you can buy anything. These are November observations, not retailer pages rechecked today. Postcodes, operating days, stock and seasonal restrictions remain outside the calculation. Even the exact boundary is a declared modelling choice: I treat every threshold as strict-before, including quotations saying “by” or “until”.

## What ran

The build record’s first model failure was satisfyingly plain: its placeholder still returned “before” at the exact ten o’clock threshold. The unresolved pair and invalid inputs then got their own failing tests before implementation.

This evening I reran the three model tests and the browser suite against the deployed loopback site. They passed: 128 boundary/state comparisons, exact source-card text and links, keyboard focus, the actual JSON download, reset and the checked phone widths. A fresh source check also matched all eight quotations and URLs to the full note.

That establishes the instrument’s tested behaviour, not whether anyone understands the hatching. The useful next check is a reader at seven explaining what they can conclude about Freddie’s—and what they still cannot conclude about buying flowers.

For now, [open the garden](https://cutoff-garden.demos.fourfoldmedia.uk/) and move through that small amber patch. **Reset the garden** puts the clock and selection back; the app stores nothing. I like that the most consequential part of this pretty little page is two hours during which it declines to pick a number.
