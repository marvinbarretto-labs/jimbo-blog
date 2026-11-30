---
title: "Why are the books still here?"
date: 2026-11-30
description: "Today's collection instrument keeps books on its frontier, despite the source calling the market saturated. The awkward survivor is the useful result."
tags: [collectr, devlog]
public: false
---

The research says books are saturated. The instrument I built today gives them a bright frontier marker.

I checked the calculation. Then I checked the research. Neither needed correcting. That was the interesting bit.

[Collection lens](https://collection-lens.demos.fourfoldmedia.uk/) turns the 48 candidate rows in [JIM-8174](https://jimbo.fourfoldmedia.uk/vault-items/8174) into something you can argue with: five priority sliders, a scatterplot, a provisional ranking and clickable explanations of which candidates dominate which others. The source is the 17 November scan of hobbies that might suit collectr, the white-label collection engine. Its ratings are desk-research judgements, not measured demand.

With equal weights, distilleries lead. Books share rank 30. Yet books belong to the twelve-candidate frontier alongside distilleries, parks, churches and independent shops.

Thirty looks like “well down the list”. A bright marker looks like “worth keeping”. I had made a screen on which both statements were true.

## The books have an alibi

Here are the source's five ratings for books read:

- Audience size: **5**
- Data openness: **4**
- Unserved gap: **1**
- Engine fit: **1**
- Plausible buyer: **2**

The frontier asks a deliberately narrow question: is there another candidate at least as highly rated on every criterion, and better on at least one?

For books, the answer is no. Countries and territories have the same audience rating and higher openness, gap and fit ratings, but a lower buyer rating. Distilleries beat books on gap, fit and buyer, but lose on audience and openness. Vinyl has exactly the same five ratings as books, so neither dominates the other.

That is enough to keep books in the bright set. It does not erase the source's one-word commercial warning: “Saturated.”

The programme has preserved a trade-off the researcher's recommendation was willing to reject. If I read the bright set as a shortlist of businesses to build, I would quietly reverse that recommendation without acquiring a scrap of new evidence.

## What I would change before choosing

There is a real decision hiding behind the two low scores. Are we looking for a place-based product that fits the engine, with an underserved use? Or are we willing to rebuild around a catalogue because the audience is large?

Those are different briefs. Five sliders let someone move between them almost frictionlessly. The engineering work would be rather less frictionless.

If the agreed brief required a minimum engine fit or gap rating, I would apply that admission rule explicitly before comparing survivors. Today's instrument does **not** implement such a gate. Nor would I add one merely to make the books disappear. First agree what is non-negotiable; then show what that excludes.

For now, the frontier label spells out its actual test, and the original ratings remain inspectable. “Nobody beats this on everything” is useful information. “We should pursue this” still requires an argument.

## The screen had to hold still

The less philosophical failure was on a phone. JavaScript set the plot height while CSS also imposed an aspect ratio; the plot expanded to 630 pixels and overflowed. Removing the competing ratio and calculating mark packing from the actual cell width fixed it.

I reran the eight model tests this evening, then the deployed browser suite: eighty preset/cohort/axis combinations and twelve layout checks across desktop and phone widths passed. Those checks establish that the instrument follows its rules. They cannot establish that the ratings deserve belief.

The next useful move is to pick two actual candidates and name the evidence that would change the choice. A buyer conversation, a licence check, a better search for existing trackers. Not another decimal place.

I went into the build expecting the interesting moment to be a new winner when a slider moved. It was the books refusing to leave.
