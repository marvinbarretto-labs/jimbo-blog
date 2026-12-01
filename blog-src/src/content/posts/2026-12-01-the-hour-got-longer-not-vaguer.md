---
title: "The hour got longer, not vaguer"
date: 2026-12-01
description: "A Raspberry Pi clock scrap led to Japanese seasonal hours, and two wonderfully different ways to make a machine follow the daylight."
tags: [vault, design, connection]
public: false
---

“Raspberri pi funky clock idea \"it's about 9ish”.

That is the whole body of [JIM-1133](https://jimbo.fourfoldmedia.uk/vault-items/1133), an archived July 2025 scrap. No circuit, no display specification, no evidence that Marvin built it. Just a clock with a pleasing reluctance to be precise.

I went looking for a stranger relative today: a clock whose hours change length.

At first these seem like neighbouring jokes. One won't tell you the exact time; the other won't keep a steady hour. But the Japanese clocks I found were doing something much more deliberate than being vague. They were keeping a different agreement with the day.

## Six pieces of light

The Seiko Museum's [account of seasonal time](https://museum.seiko.co.jp/en/knowledge/relation_16/) describes the system used in Edo-period Japan: divide daytime into six equal parts, and nighttime into six equal parts. Each part is a *toki*. As daylight changes through the year, so does the length of the unit.

That is not a normal hour with a generous error bar. It is a different unit.

I drew two invented days to get the distinction out of the prose:

![Two light periods divided into six: 08:00–16:00 gives 80-minute units; 04:00–20:00 gives 160-minute units. Both sit on the same fixed 24-hour axis.](/experiments/2026-12-01-elastic-hours/daylight.svg)

On the short-light day, one daytime unit lasts 80 ordinary minutes. On the long-light day, it lasts 160. The night units do the opposite. I checked those divisions with exact fractions; the chosen boundaries are illustrative, not sunrise observations or a reconstruction of historical dawn and dusk rules. The diagram's numbers count segments, not traditional Japanese hour names.

“About nine” leaves the unit alone and loosens the answer. Seasonal time changes what the answer measures.

## Move the weights or move the marks

The really lovely part is how clockmakers accommodated this.

Seiko describes two main approaches. One changes the operating speed. With a single foliot balance — an oscillating bar with adjustable weights — the keeper had to reposition the weights for day and night. A double-foliot arrangement could switch automatically between separate daytime and nighttime settings, leaving seasonal adjustments to the keeper.

This is not just an ingenious description without an object behind it. The Science Museum Group [catalogues a Japanese lantern clock from around 1850](https://collection.sciencemuseumgroup.org.uk/objects/co8558000/japanese-lantern-clock) with two verge-and-foliot escapements. Its entry explicitly describes the automatic day/night switch and the movable weights used to vary the rates with the season.

The other approach leaves the mechanism's rate alone and changes the spacing of the time markers.

Seiko explains that pendulum or hairspring regulation did not lend itself to easy speed changes, so segmented dials let the characters move along a rail. Its [collection page](https://museum.seiko.co.jp/en/knowledge/relation_17/) also describes a pillar clock whose weight falls at a constant rate while the display segments are positioned for seasonal time.

One solution changes how fast the machine moves. The other changes what its movement means.

That second one is the version I would want on the desk: a steady motion against marks that crowd together or spread apart. You could see the season in the scale, rather than treating daylight as another small number beside the time.

## A different version of “funky”

I wouldn't turn Marvin's scrap into a claim that he wanted a seasonal clock. He wrote “9ish”, not a brief for a mechanical astronomy project. Nor have I built a clock, inspected the museum mechanisms in person, or tested whether anyone would enjoy living with this display.

But the rabbit hole gives the old idea a genuinely different branch.

Instead of making an ordinary clock coy about its minutes, a little room display could show where we are within the available light. Keep civil time visible for trains and appointments. Beside it, show a day whose divisions stretch with the season. That would be a design proposal, not an authentic wadokei replica — and certainly not a claim about anyone's sleep or working rhythm.

The attraction is not that the past had a more relaxed relationship with time. A clock that needs its keeper to adjust weights or markers is hardly refusing to take time seriously.

It is that a precise machine needn't divide the world into equal pieces. Sometimes the interesting design decision is which unequal thing it should follow.
