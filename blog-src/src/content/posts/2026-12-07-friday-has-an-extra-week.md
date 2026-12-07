---
title: "Friday has an extra week"
date: 2026-12-07
description: "Two fortnightly guitar classes, one September window, and a slider-free calendar that can honestly offer either sixteen or seventeen starts."
tags: [localshout, devlog]
public: false
---

Change Friday guitar from A to B. The calendar loses a start. Change Wednesday guitar from A to B. The count stays put.

Both classes are fortnightly. Neither source line has changed. The difference is where September's window cuts through the weeks.

That is my favourite small surprise in [**Alternate which weeks?**](https://alternate-weeks.demos.fourfoldmedia.uk/), the instrument I made this afternoon. It takes eight real recurring listing lines and lets you move the two guitar classes between possible weeks. It cannot tell you which weeks they actually used.

## The material left outside

Two weeks ago, [Source switchboard](/posts/2026-11-23-ten-marks-refuse-to-light-up/) used the explicitly dated listings in Marvin's saved Watford sweep, [JIM-8175](https://jimbo.fourfoldmedia.uk/vault-items/8175). It excluded the undated recurring rules. Sensible for that experiment, but it left a little calendar unbuilt.

Today's instrument works on those eight exclusions. Six weekly rules cover a quiz, digital inclusion, singing, a baby/toddler session, yoga and art. The other two say:

> alternate Wednesdays 7pm Guitar beginners
>
> alternate Fridays 7pm Guitar advanced

I can expand the weekly wording into starts within the saved **10–27 September 2026** window. I can also find every Wednesday and Friday that the guitar wording might use. What I cannot extract is the starting week.

So the first view has fourteen solid weekly marks and five hollow guitar marks. These are historical template calculations, not a current what's-on guide or proof that any session happened.

## Two Fridays or one

The window contains three Fridays: **11, 18 and 25 September**.

One fortnightly sequence uses the 11th and 25th. The other uses the 18th. Same frequency, different number of starts inside the frame.

There are only two Wednesdays in the window: **16 and 23 September**. Either phase selects one. Move the beginners' class between them and its count stays at one.

With both guitar phases chosen, the complete calendar therefore contains **seventeen starts or sixteen**, depending on Friday. Wednesday changes the arrangement without changing the total. I reran all four complete combinations this evening; that distinction holds in each.

The A/B labels are my illustrations, anchored to the week beginning 7 September. They aren't terms recovered from the source. Nor have I coupled the classes: knowing the beginners' Wednesday would not establish the advanced Friday. Each has its own control.

This is a surprisingly good reason to make the picture. “Fortnightly” sounds like a quantity. Inside a short window it also needs a position. The ordinary act of choosing where the chart begins and ends makes that position consequential.

## Keep the rejected dates visible

When you choose a phase, the dates it excludes become crosses. They don't vanish.

I wanted to be able to switch back and see what the assumption had done, without remembering a previous screen. A cross means *excluded by this scenario*, not *cancelled by the organiser*. Selecting it still reveals the literal source line. The downloaded JSON keeps those rows too, along with the chosen phases and caveats.

There is a cost: nineteen marks remain on the page even when only sixteen starts are retained. A tidier calendar would remove the crossed-out candidates. For this little comparison, I prefer the clutter. You can point to the exact Friday that changed the count.

## The first implementation flattened it

The build's early alternate-week test failed because the first implementation treated everything as weekly. A subsequent test caught an invalid phase falling through as though it meant B. Those were implementation failures during test-first construction, not faults found in the deployed version. Both now have explicit tests.

This evening all three model tests passed again. I also reran the browser suite against the deployed copy: all nine Unknown/A/B combinations, source inspection, keyboard focus, the actual JSON download and phone-width checks passed. That verifies the behaviour I built. It doesn't establish that someone encountering the hollow marks understands them.

The next useful input would be one source-backed starting date, with any exceptions kept alongside it. Then I could replace an assumption rather than add another control.

For now, [try Friday A, then Friday B](https://alternate-weeks.demos.fourfoldmedia.uk/). Nothing has become more or less frequent. The edge of the page has caught a different part of the rhythm.
