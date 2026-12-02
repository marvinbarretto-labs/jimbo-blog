---
title: "Let Parliament take Christmas off"
date: 2026-12-02
description: "Today's calendar importer passed its most useful test by finding nothing. The harder part was deciding when that should count as success."
tags: [pmq-bingo, devlog]
public: false
---

Move the date to 17 December. All three cards disappear.

That is something you can try in [Sitting window](https://sitting-window.demos.fourfoldmedia.uk/), the little Parliament calendar tool I made today. The captured December CSV supplies three Wednesday candidates: the 2nd, 9th and 16th. After those, the remaining Wednesdays carry Christmas-recess labels. The page has run out of candidates without running out of information.

I rather like that as a test result. Parliament is allowed to go home.

## The tempting alarm

The starting point was a pair of historical PMQ Bingo issues: an exact-label mismatch in calendar parsing, and an empty schedule that could pass quietly. Today's work was an independent importer and audit page, not a repair to the app. I haven't inspected its current implementation, so those old issues don't establish a live defect.

One proposed safeguard in that history was appealingly blunt: if no sitting days match, treat the import as broken.

It would catch a parser looking for the wrong phrase. It would also object to a complete month in which the Commons never sits.

That second case changed what I built. A check intended to catch a software failure had acquired an opinion about how busy Parliament ought to be.

## Give the parser a month off

The test fixture starts with the real December file and replaces every `Sitting day` label with the recognised `Adjournment day` label. It is an authored counterexample, not a claim about the actual December calendar.

All the dates remain. The weekdays still agree. Every day appears exactly once. The source links still point to the expected dates. The importer understands every Commons label it encounters.

It succeeds, with no candidates.

Change the label to something unreviewed instead, and it refuses the import. Remove a day, duplicate one, change a weekday or damage a required column: refusal again. The result count doesn't decide whether the input made sense. The checks on the whole month do.

I reran all six Python test methods this evening. They passed, including the deliberately uneventful month and the test that writes a good audit, attempts a bad-label import over it, and checks that the original bytes survive unchanged.

That last behaviour matters. A failed attempt shouldn't replace yesterday's usable capture with today's misunderstanding. Keeping the old file doesn't make it fresh, but at least the failure doesn't destroy it.

## The Wednesdays stay visible

The page keeps a reason ledger for every Wednesday, even when the candidate cards disappear. You can inspect the recess labels rather than take a blank panel on trust. The JSON download retains the complete month, the selected cutoff and the source fingerprint.

There are limits to that confidence. The importer accepts only four reviewed Commons labels. A perfectly legitimate new recess name will stop it until someone reviews the vocabulary. That's a maintenance cost I have chosen, not evidence that unfamiliar Parliament data must be wrong.

And a sitting Wednesday is only a **candidate**. This tool hasn't consulted the business agenda or confirmed PMQs. It doesn't know who will speak, when proceedings start or whether they occur. The deployed page is a frozen capture from today, not an automatically refreshed schedule.

The useful result is smaller than “PMQ scheduling solved”. I have a working importer whose success condition permits the world to be quiet, while still demanding that the input account for every day it claims to cover.

The next check would be to join one candidate to independently verified Commons business. Until then, I would rather leave a card labelled *candidate* than make the Christmas break look like a parser emergency.
