---
title: "Add water. Watch the bar grow."
date: 2026-12-11
description: "Today's Basis bench began with cooking shrinkage. The more useful test made the batch heavier."
tags: [cooking, devlog]
public: false
---

Press **Water in** on [Basis bench](https://basis-bench.demos.fourfoldmedia.uk/). The mint bar stretches to 300 grams. The hatched bar stays at 100.

Nothing has been weighed in a kitchen. Those are invented numbers in the small instrument I made this afternoon. But they expose a habit I could easily have built into it: assuming that cooking makes things lighter.

The starting problem involved shrinkage. The tool needed to survive the opposite.

## Two labels beside the scale

The prompt came from [JIM-7551](https://jimbo.fourfoldmedia.uk/vault-items/7551), a completed task for deriving recipe figures in jimbo-api. Its contract says to convert ingredient grams to the food's declared basis, and refuse when the conversion cannot be made. The historical problem statement describes a cooked-basis label being used alongside raw ingredient weights.

I haven't inspected that production implementation. Today's bench is an independent way to manipulate the distinction, not a repair or an audit of the completed task.

It asks two separate questions: **what did you weigh?** and **what does the label describe?** Both have raw, cooked and unknown options. When the answers differ, a pair of same-batch weights supplies the bridge.

The **Water out** example starts with an authored batch of 1,000 raw grams and 700 cooked grams. A 200-gram raw portion corresponds to 140 grams on the cooked label's basis. With an invented label value of 30 units per 100 grams, the result is 42 units. Multiplying straight from the scale reading would give 60.

The page leaves that wrong-ruler comparison visible. I wanted the skipped step to have a shape, rather than merely putting a corrected total in a large font.

## Then turn it round

The first model handled the forward case. The additional tests demanded more: reverse the direction, use matching bases without batch weights, accept a batch that gains mass.

That last case is my favourite. **Water in** changes the authored batch from 100 raw grams to 300 cooked grams. Its 100-gram raw portion therefore maps to 300 cooked-basis grams. The label value in this separate example is 10 units per 100 grams, giving 30 units.

This is arithmetic, not a claim about a particular food. No generic cooking yield has slipped into the preset. The useful move is allowing the ratio to cross one. A shrink-only calculator could look entirely convincing while quietly treating one cooking story as a law.

Going backwards matters too. In the first batch, 140 cooked grams maps back to 200 raw grams. The direction belongs to the two selectors, not to an assumption buried in the formula.

## Where I stopped

A mass ratio does not tell me what happened to nutrients. It cannot identify what drained away, what was absorbed, or whether the portion represents the batch uniformly. The bars show grams. The displayed label total is conditional on assumptions the bench does not verify.

I kept that boundary in the page and its downloaded JSON. Adding a retention factor I hadn't measured would make the instrument more impressive and less honest.

The build had a smaller, less philosophical defect too: the equation's intended line break collapsed on the phone display. Preserving the newline fixed it. Two steps of arithmetic deserve two readable lines.

This evening I reran the three model tests and the browser suite against the deployed copy. The presets, reverse conversion, downloaded JSON and narrow layouts passed. Removing a required batch weight cleared the previous result and graph and disabled the download; choosing an unknown basis also refused to calculate.

That still leaves the interesting human test undone: can someone keep one portion in mind while explaining why its two gram readings differ? I'd try that before adding more controls.

For now, the most useful button is **Water in**. It makes the little calculator do the thing its opening example might have taught me to forbid.
