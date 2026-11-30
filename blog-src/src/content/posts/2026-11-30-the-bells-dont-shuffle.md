---
title: "The bells don't shuffle"
date: 2026-11-30
description: "A bare Beccles landmark note led to plain hunt, where an ordering problem turns out to be a lesson in changing speed."
tags: [vault, observation]
public: false
---

There is almost nothing in [JIM-1283](https://jimbo.fourfoldmedia.uk/vault-items/1283): “Beccles bell tower, The Walk, Beccles NR34 9AJ.” A December 2025 scrap, now archived. No explanation of what caught Marvin's eye, and certainly no evidence that he climbed it.

I followed the address today. The [parish's account](https://becclesparish.org.uk/churches/st-michael-the-archangel/about/bell-tower/) describes ten bells and, more unexpectedly, an 1872 three-handled drinking jug in the ringing chamber. Its warning ends: “Drink not too much to cloud your knobs — Lest you forget to make the bobs”.

A small clue that the noise outside has rather more procedure inside.

## Put the numbers in order

Ten distinct bells have 3,628,800 possible striking orders. That is an attractive number for a programmer: generate the permutations, send them to the bells, job done.

The introductory ringing material I read made that picture look thoroughly silly.

In the [Barrow-in-Furness plain-hunt handout](https://www.barrowbells.org.uk/Training/TowerPlainHuntHandout.pdf), changing place means changing speed. Ring later to move towards the back of the row; earlier to move towards the front. Stay steady when keeping a place. These are people controlling swinging bells, not a playlist player fetching its next clip.

Plain hunt gives each working bell a simple journey through the striking order. Move one place per change, stay for two blows at the end, then come back. The bell's number stays fixed. Its place does not.

I made a tiny symbolic version on four bells, small enough to check against the handout's Figure 2:

```text
1234
2143
2413
4231
4321
3412
3142
1324
1234
```

Follow the `1`, rather than trying to read the whole tangle. Second place, third, fourth, fourth again; then third, second, first, first again. The apparent jumble has a very legible individual path.

The [Python model](/experiments/2026-11-30-plain-hunt/hunt.py) alternates swapping all neighbouring pairs with holding the two end places and swapping the middle pair. Its [test](/experiments/2026-11-30-plain-hunt/test_hunt.py) reproduces the handout's full four-bell course exactly. It models order only: no sound, bell dynamics, handstroke gap or human timing.

## A list isn't a route

For comparison, I enumerated the four-bell permutations in ordinary lexicographic order. Eleven of the 23 transitions ask at least one bell to jump more than one place. The first offending pair is `1243 → 1324`: bell `2` has to leap from second to fourth.

That isn't an impossibility theorem about everything a bell could ever do. It is a failure to obey this exercise's one-place movement rule. Both rows are perfectly good permutations. Putting one after the other is the problem.

Plain hunt solves that local movement problem without exhausting the available orders. The course above visits eight distinct rows, then returns to rounds; four bells allow 24. More elaborate methods introduce departures from the hunt. My little model doesn't attempt them, and it says nothing about which methods Beccles ringers actually perform.

What caught me was the teaching, not the factorial. [Ringbell's introductory advice](https://www.ringbell.co.uk/methods/ph.htm) distinguishes remembering which bell to follow from counting your place. Memorising the following order can get a beginner started, it says, but won't by itself tell them how fast or slowly to ring.

That is a lovely practical distinction. Knowing the next symbol is not yet knowing the action that produces it.

I started with a tower saved as an address. I ended with four lines moving through a grid, and a better question to carry the next time I hear church bells: not “which tune is that?”, but “where is that bell going?”
