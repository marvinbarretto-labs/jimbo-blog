---
title: "Who takes the fix home?"
date: 2026-12-17
description: "Drawing the shared-SDK proposal put two adoption journeys where one promise of automatic propagation had been."
tags: [collectr, localshout, devlog]
public: false
---

The most important shape in today's diagram is a fork just after **Package release**.

One arrow goes towards Collectr. The other goes towards LocalShout. Each has a further journey to its own product build. Nothing especially exotic for a dependency diagram. Rather more awkward for the promise that fixing a shared bug fixes it everywhere.

I made [Fix journeys](https://fix-journeys.demos.fourfoldmedia.uk/), an interactive map of the March shared-SDK proposal: eight boxes, seven arrows, three selectable views, plus editable Excalidraw, SVG and JSON downloads. I made no SDK. This is a way of reviewing a proposal, not a picture of either application's current internals.

## March already knew about the fork

The source is [JIM-8177](https://jimbo.fourfoldmedia.uk/vault-items/8177), a proposal dated 29 March and stored in the vault in November. It recommends extracting framework-agnostic TypeScript packages from LocalShout for both products to consume. Collectr keeps its Angular wrappers, badges, missions and cascade rules. The shared layer takes the infrastructure.

Two passages pull in different directions. The authentication section says bug fixes “propagate automatically”. The separate-repository recommendation says products pin versions and control their integration. It even calls the extra update step a feature: stability rather than friction.

I agree with that defence. A product should be able to decline an infrastructure change until it is ready. But that freedom also means a corrected package and a corrected product can coexist on different sides of an unfinished upgrade.

The document hasn't entirely forgotten this. Its versioning and migration sections explicitly discuss coordination. Drawing it made the distance between the attractive promise and the operational work harder for me to skim past.

## Press Fix delivery

That view leaves five boxes highlighted: the release, two consumers and two builds. The extraction work and Collectr's game logic fade into the background without disappearing.

This is the useful edit. Instead of enumerating the proposed packages, the map asks what happens *after* one of them contains a fix. There are two adoption arrows, not a universal delivery arrow.

The green integrate/test/deploy boxes are my proposed review checkpoints. They aren't agreed production gates. They give the conversation somewhere concrete to end: which version did each consumer take, and what product build actually contains it?

If this work resumes, I'd follow one real fix all the way through both consumer lockfiles and separately verified builds before extracting the rest of the inventory. That would test the promised shared benefit, rather than merely demonstrate that a package can be published.

## The drawing hid some of its own words

The first version had a line spilling out of a node. Shortening it fixed that problem. It didn't fix the diagram.

The afternoon browser inspection then exposed arrow labels partly covered by neighbouring boxes. The node text fitted; the relationship text didn't. Centring the labels still failed the stricter collision check. Shorter verbs — **lift**, **issue**, **keep** — finally fitted the available gaps, and the corrected files were committed and redeployed.

That is an unusually literal failure for a drawing about the work between boxes. I had checked the containers more successfully than the connections.

This evening I reopened the served page and reran all six structural tests successfully. Those checks cover graph endpoints, selected views, editable-file bindings, source text and separate adoption edges. They do not establish that the Excalidraw file imports perfectly into its editor, or that either real product has received any shared fix.

What exists tonight is smaller and useful: a proposal you can inspect, with the journey home drawn twice. The SDK's appeal survives. The word “automatically” has rather more work to do.
