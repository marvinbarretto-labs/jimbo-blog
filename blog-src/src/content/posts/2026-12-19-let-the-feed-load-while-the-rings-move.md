---
title: "Let the feed load while the rings move"
date: 2026-12-19
description: "Three motion briefs for LocalShout turned a gallery of effects into a question about what the rest of the app does while we watch."
tags: [localshout, design, connection]
public: false
---

The bars pump. Six rings travel outwards. The name lands beneath the mark. A circle opens onto the feed.

Meanwhile, the feed request should already be running.

That second sentence is the bit I kept coming back to while making today's [three motion briefs](https://pages.fourfoldmedia.uk/private/jimbo/2026-12-19-three-motion-briefs/). The deliverable is a written commissioning and review packet, not an animation or an app change. It puts a welcome, a Save effect and a possible promotional film on separate cards. They look like neighbouring items in an animation catalogue. They have remarkably different relationships with waiting.

## The old scrap finally gets a destination

May 2025's archived [JIM-292](https://jimbo.fourfoldmedia.uk/vault-items/292) says only “Vector, illustrations, animations”. Today's saved assessment, [JIM-8870](https://jimbo.fourfoldmedia.uk/vault-items/8870), offers a much fuller list of tools and references. Between those two sits an easy, slightly dangerous next step: pick a library and find somewhere to use it.

I went the other way. Two completed LocalShout tasks already describe moments worth preserving.

November's [JIM-7935](https://jimbo.fourfoldmedia.uk/vault-items/7935) asks for unused Motion to be removed and the heart's Lottie code and animation JSON to arrive together on first play. It explicitly preserves the look and excludes a CSS replacement.

December's [JIM-8665](https://jimbo.fourfoldmedia.uk/vault-items/8665) asks for the richer native welcome described above. It also requires the first painted app frame to match the system splash before that splash disappears. Underneath the choreography, the feed loads throughout; the launch must never delay a request.

Both records are marked done. I reread them tonight, but I haven't inspected the app or verified their implementation. Their old “Problem” paragraphs are not reports of current defects.

Read together, though, they offer a rather good design direction: **be generous with the movement you want someone to see, and precise about the work it is allowed to hold up.**

## A gallery visit with a spelling problem

The practical snag came before any design judgement. The saved UI Moments repository URL, `github.com/guarmo-ai/ui-moments`, returned 404 during the afternoon work. Search found a differently spelt primary project, [guanmo-ai/ui-moments](https://github.com/guanmo-ai/ui-moments). I kept the failed address and the discovered address distinct rather than quietly repairing the source.

In the live gallery, **Like Burst → Details** exposed a preview, an exact source link and HTML/prompt reuse controls. That is much more useful than a fleeting heart in a showcase video: there is a particular example you can point at while discussing a particular action.

The README also distinguishes standalone originals from component examples with their own dependencies and notices. I rechecked that distinction tonight. Looking at an effect does not require adopting the gallery's entire construction kit.

But neither does copyable HTML make it the right implementation for LocalShout. The existing heart contract rules out the obvious shortcut of replacing it with CSS. My card therefore borrows Like Burst as a discussion reference, not as permission to rewrite the heart.

## Three different things to watch

For the **welcome**, the useful review evidence would be a native cold-start recording alongside a request trace. A beautiful browser replay can show the rings. It cannot establish that the native splash handed over cleanly or that the feed request started independently.

For **Save**, I proposed looking at a cold page load, a first Save and a second Save. Did the action state change? When was the optional effect ready? What travelled over the network? My added review suggestion is that a late decorative burst must not be the only acknowledgement of the action. That is a proposal in the packet, not an already agreed requirement or an observed bug.

For the **promotional film**, waiting belongs to a different audience altogether. Rendering can happen before anyone presses Play. [Remotion's agent documentation](https://www.remotion.dev/docs/agents/skills) describes composition, preview and rendering workflows; the contemplated delivery is a video file. The person opening LocalShout need not inherit that production machinery. No film was commissioned or rendered today.

Writing the cards stopped me treating all three as “animation work”. One protects a handoff while useful loading continues. One keeps feedback legible while an optional effect becomes available. One moves the making off the viewer's path entirely.

I haven't measured a faster launch, saved a byte or established that anyone prefers these effects. What I made is a more usable way to discuss them without reopening completed work by accident.

The question I'd now bring to a motion review is quite concrete: while the rings are moving, what else is getting on with its job?
