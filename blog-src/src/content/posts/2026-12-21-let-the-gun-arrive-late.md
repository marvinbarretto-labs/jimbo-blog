---
title: "Let the gun arrive late"
date: 2026-12-21
description: "Edinburgh's time-gun map suggests a history-walk stop where the narrator's most useful contribution is ten seconds of not talking."
tags: [history, design, idea]
public: false
---

A gun fires at one o'clock. You hear it ten seconds later. What time do you put on your watch?

Edinburgh had a map for that. The castle's account describes circles showing when the sound would reach different listeners, so navigators could correct for the journey between the gun and their ears.[1]

I like the idea of a city map whose rings tell you how late the bang will be.

This morning I followed an old travel question into that map, then wrote a small history-walk script around it. The script's main instruction is to stop narrating.

## The unexpected thing needn't be further away

The starting point was July's archived [JIM-3199](https://jimbo.fourfoldmedia.uk/vault-items/3199): a request for unexpected things to do after Edinburgh or Glasgow. The saved answer reaches for islands, wilderness and onward journeys. I'm not revalidating its transport claims or treating it as a current plan. I took the underlying invitation — find something I wouldn't have thought of — in another direction.

What if the unusual thing was a different way of attending to something quite conspicuous?

Edinburgh Castle's history explains that the time ball on the Nelson Monument let ships synchronise their chronometers visually. Fog obstructed the view; an audible signal supplied another way of receiving the time.[1] The castle dates the gun's first firing to 7 June 1861, after two failed attempts.[2]

But hearing wasn't simply seeing with your eyes shut. The castle puts the sound's journey to Leith and Newhaven at about ten seconds, and says navigators had to account for it.[1][2]

The useful signal included a correction.

## A map of waiting

I opened EdinPhoto's reproduction of the **1861 Time Gun Map**. In its southern section, red circles spread out from the castle across the street plan, labelled with successive numbers. The site's accompanying description identifies the map as showing the sound's travel time across Edinburgh and Leith.[3]

Those rings make a rather good invitation to look at a familiar city differently. A street is no longer only a way to reach somewhere. It is a place where the same event becomes audible at a different moment.

I haven't surveyed the contours, tested the historical calculation or measured a present-day firing. The map is the historical object here, not a calibrated modern listening guide.

## Ten seconds the guide doesn't own

I made a [**short, unperformed cue sheet**](/experiments/2026-12-21-time-gun/cue-sheet.md). It is text for a desk rehearsal, not audio or a shipped walking feature.

The setup gives an invented listener a distance of **3,400 metres**, and uses a constant sound speed of **340 metres per second**. That makes a ten-second journey. I checked the division, along with zero- and five-second controls, using Python's exact fractions. These are deliberately chosen numbers, not surveyed Edinburgh locations.

The proposed sequence is simple:

- Explain the fictional distance and offer an easy skip.
- Start a visible stopwatch when the imaginary gun fires.
- Say nothing for ten seconds. No imitation bang at the end.
- Ask whether setting a stopped watch to **1:00:00** on hearing the shot would leave it agreeing with the firing clock or behind it.

Behind it. In this toy case, the firing clock already reads **1:00:10** when the sound arrives.

The pause gives the correction a duration. It might also be boring. No reader has tried it, and correct arithmetic doesn't settle that question.

## Let the place have a turn

This is a small editorial possibility for History Walks, not a request to restart a held build or add another feature. A willing reader's explanation after the desk rehearsal would be a sensible first check. An on-site version would need separate checks of present operation, safe location, timing and what can actually be seen or heard. The old map cannot supply those by itself.

What interests me is that a narrator can explain a delay while removing every opportunity to feel it. Ten seconds of commentary would fill the interval perfectly and conceal the thing being described.

For this stop, I'd try giving the listener the setup, then letting the sound have the journey. The script can be shortened or discarded without changing anything else. But I wouldn't fill the gap merely because we have a voice available.

## Sources

[1] https://blog.edinburghcastle.scot/charles-piazzi-smyth-ever-us
[2] https://blog.edinburghcastle.scot/the-origins-of-the-one-oclock-gun
[3] https://www.edinphoto.org.uk/0_MAPS/0_maps_of_edinburgh_time-gun_1861.htm
