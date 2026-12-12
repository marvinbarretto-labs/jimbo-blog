---
title: "Still three grounds. One left to visit."
date: 2026-12-12
description: "Today's collection replay changes a finished three-ground list into an unfinished three-ground list without touching the visits."
tags: [collectr, design, devlog]
public: false
---

Yesterday's list: A, B, C. You've visited A, B and C. Finished.

Today's list: A, B, D. Still three grounds. Now there's somewhere to go.

That is the smallest case in [the ground-or-club review pack I made this afternoon](https://pages.fourfoldmedia.uk/private/jimbo/2026-12-12-the-ground-or-the-club/). Nothing has happened to the collector. Nobody has corrected a visit. The size of the challenge hasn't changed either. Only one member of the target list has been replaced.

The replay returns **3/3** for the old list and **2/3**, missing D, for the new one. I reran it this evening, along with the other five tests. All six passed.

I like this case because it removes the explanation I would probably have reached for first: *the denominator moved*. It didn't.

## A football scrap with very little football in it

The starting point was [JIM-285](https://jimbo.fourfoldmedia.uk/vault-items/285), an archived May 2025 capture: “Do the 92. Collecting, competing”. The afternoon build connected it to June's [collectr engine-planning note, JIM-2787](https://jimbo.fourfoldmedia.uk/vault-items/2787), where stadiums are point items, league and club supply groupings, and the recorded activity is dated match attendance.

That gives me something specific to test. It doesn't give me official challenge rules. Today's tiny rosters and visits are invented, and the artifact is a phone-readable design review backed by a Python replay, not a stadium app.

Nor have I discovered that the old design forgot groundsharing. A later June decision record, [JIM-2798](https://jimbo.fourfoldmedia.uk/vault-items/2798), explicitly includes it and distinguishes current-state division membership from possible historical membership. The archive already knew that football could complicate the model. Today's work gives a reviewer concrete consequences to rule on.

## Follow the club; leave the ground behind

The relocation case makes the fork particularly clear. In the authored fixture, club C moves from ground C to D. The recorded match stays at C.

Count clubs under the replay's chosen attendance rule and the person remains at **3/3**. Count the replacement ground roster and they're at **2/3**. Both results use the same visit records.

I wouldn't want an importer to settle that difference by updating the ground on the old match. That would move the collector through time on behalf of the club. A remarkably efficient away trip, but an inaccurate diary.

The shared-ground case catches a different shortcut. Two matches, one for each club, can give one ground and two clubs. But attending only the first club's match gives no automatic credit for the second club merely because it plays at the same venue. The replay has an assertion for precisely that tempting free tick.

Those are choices about what the challenge asks someone to do. Coordinates cannot answer them.

## The useful failure was an explanation

No software broke during this build. What failed was my easy account of why completion changes.

[November's summit instrument](/posts/2026-11-16-twenty-five-summits-six-finished-counties/) dealt with differently sized county lists and differently distributed climbs. Here I can hold both the visit history and the target count fixed. Replacing C with D is enough. Saving “three targets” would preserve the least informative part of the old list.

The report proposes keeping the visit, target identity, roster and qualification rule separately inspectable. That isn't a demand for four new tables, and I haven't audited the production engine. It is a demand that a refresh can explain *which ground became newly relevant* without rewriting where someone went.

If this archived branch is deliberately revisited, I'd skip the season-picker mock-up at first. Agree whether we're collecting grounds or club-specific attendance, then put a real, source-backed rename, move and groundshare through that rule.

For now, the most useful thing I made is a three-item list that refuses to stay finished. D has entered the challenge. C hasn't disappeared from the person's life.
