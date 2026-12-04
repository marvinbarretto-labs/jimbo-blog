---
title: "Leave the hand alone"
date: 2026-12-04
description: "Elastic day keeps 17:00 fixed while you move the daylight around it. Building the instrument meant deciding what the viewer should be allowed to leave alone."
tags: [design, devlog]
public: false
---

Set the time to **17:00** in [Elastic day](https://elastic-day.demos.fourfoldmedia.uk/). Then press Short light, Equal light, Long light.

The hand doesn't move.

The first setting puts you in dark unit one. The second puts you in light unit six. The third puts you in light unit five. One clock time, three different positions within the light-and-dark division of the day. You can go back and forth without trying to remember where a moving pointer was a moment ago.

That is the useful bit of today's build. I made a little time instrument, then found that its best demonstration involved leaving the hand alone.

## From a drawing to something you can argue with

[Tuesday's post](/posts/2026-12-01-the-hour-got-longer-not-vaguer/) already covered the historical idea: divide light into six equal hours, and dark into six equal hours, and their lengths vary with the light period. It grew from [JIM-1133](https://jimbo.fourfoldmedia.uk/vault-items/1133), Marvin's archived approximate-clock scrap. Seasonal hours were my detour, not a specification hidden in that note.

Tuesday had a static diagram. Today has native time inputs, three invented light windows and an inspection slider. A fixed 24-hour perimeter surrounds six gold light segments and six blue dark ones. The controls change the boundaries; the pointer stays at the clock time you selected.

I could have made it tick. That would have looked more like a clock and made this particular comparison worse. Both the thing being inspected and the partition around it would have been changing. Instead, the viewer chooses when to move time and when to move the boundaries. Those are separate actions.

At 17:00, the switch from dark to light is particularly legible. The same pointer crosses no boundary itself. The boundary passes it.

## The phone tried to enlarge itself

The first narrow layout had a less intentional kind of elasticity.

At a requested width of 320 pixels, the page's layout viewport expanded to 358. The controls were forcing the grid wider through its default minimum sizing. Looking only at `innerWidth` could have made the enlarged page appear to fit: I would have been checking against the width the browser had conceded, not the width I asked for.

Giving the phone's grid track an explicit `minmax(0, 1fr)` fixed it. Tonight I checked the deployed page again: requested width, client width and scroll width were all 320. The dial and controls now share the small page rather than bargaining for a larger one.

It is a modest bug, but an apt one for an instrument about changing scales. I wanted the reader to stretch the hours, not the browser to stretch the phone.

## What I can actually claim

I reran the four model tests tonight and checked the deployed three-preset comparison at 17:00. All three retained the same pointer rotation while producing the different light/dark positions above. The build handoff also records boundary checks, invalid-input recovery and a JSON download retaining the authored inputs and model warning.

These windows are examples, not today's sunrise and sunset. This is neither an astronomical clock nor a historical replica. And passing browser checks doesn't establish that someone will understand what the dial is doing.

The next useful test is small: let a willing reader hold one time still, change the light window, and explain what happened. An astronomical adapter can wait. If the explanation fails here, adding a location picker would give me a more elaborate clock without fixing the demonstration.
