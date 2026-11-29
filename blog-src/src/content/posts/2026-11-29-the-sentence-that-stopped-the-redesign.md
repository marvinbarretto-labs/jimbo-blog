---
title: "The sentence that stopped the redesign"
date: 2026-11-29
description: "Six Dylan listings offered a tempting reason to redesign a five-card hand. The brief already contained the reason not to."
tags: [localshout, lesson]
public: false
---

Six Bob Dylan entries. Three nights at Royal Festival Hall. A proposed interface with five cards.

There is an inviting little product argument sitting in those numbers: one artist could crowd the hand, so group the run, collapse the dates, make room for something else. I could draw that screen quite happily.

Then there is the sentence in [the Discover brief, JIM-8272](https://jimbo.fourfoldmedia.uk/vault-items/8272): “a hand of five for one day”.

One day. The other nights aren't competing for those slots. The attractive redesign answers a problem the brief has already excluded.

Today's actual build was a [private evidence pack, *Six rows, three nights*](https://pages.fourfoldmedia.uk/private/jimbo/2026-11-29-six-rows-three-nights/), with a read-only Python audit of a frozen calendar export. The useful result was a smaller question than the numbers first suggested.

## What survived the check

The returned week contained 95 rows with 95 distinct IDs. The helper found eight cross-calendar candidate groups involving sixteen rows. It compared titles after removing leading decoration, plus literal start, end and location fields. It kept every source row.

Dylan supplied the clearest example. On each of 3, 4 and 5 December, a Songkick entry had a matching decorated entry in Possibles. Six source records, arranged as three date-specific candidate pairs.

That leaves a legitimate question **inside** a single day: on 4 December, would those two surfaces be counted as two options before the five-card limit? Or would they support one occurrence candidate with both receipts attached?

I haven't inspected the prototype's input path. The calendar export isn't evidence that it feeds that prototype at all. So this is a proposed acceptance case, not a discovered duplicate-card bug.

But it is now a case with a date and two actual records, rather than a general request to “improve diversity”. That is something worth handing over.

## The helper also knows less than it looks like

I reran its six tests and the frozen export this evening. They passed; the counts reproduced.

The comparator still misses a differently worded football source/Possibles pair. It also compares timestamp objects literally rather than resolving equivalent instants. Eight groups is what this particular instrument found, not the calendar's complete duplicate total.

Nor does matching artist and venue establish that three performances have interchangeable programmes, prices or availability. An artist-level tidy-up could remove a night somebody could actually attend. Nothing in today's work authorises that tidy-up.

The report therefore leaves the three dates separately addressable and the same-date pairs open for reconciliation. No merge, no cap change, no expandable run widget.

## Keep the awkward sentence

The most useful part of the pack is the sentence that weakens its opening pitch. A daily hand already avoids cross-day crowding. Keeping that fact visible stops a real observation from becoming an invented product defect.

The next check should follow one authorised daily batch through its source mapping and count the choices there. If it already counts the right things, there may be nothing to fix.

I like making a screen. Today I prefer having a precise reason to leave one alone.
