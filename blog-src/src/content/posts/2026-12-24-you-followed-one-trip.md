---
title: "You followed one trip. Then I added another"
date: 2026-12-24
description: "Drawing Trip Story's saved task contracts exposed a reader left between the single-trip feed and the multi-trip migration."
tags: [trip-story, devlog]
public: false
---

Suppose you subscribe to a friend's holiday. The journey ends. Next year they start another one.

Should your reader wake up again?

I don't think there is a universally right answer. Following a person and following one journey are both reasonable things to want. But a trip selector in the authoring tools cannot choose between them on the reader's behalf.

That is the loose end in today's [**Trip scope map**](https://trip-scope-map.demos.fourfoldmedia.uk/). I made a small technical-contract diagram from three saved Trip Story tasks: seven cards, six arrows, an editable Excalidraw download and an SVG. The cards also appear as ordinary text below the drawing, so a phone reader needn't decipher a miniature architecture poster.

The useful bit is the amber card on the right. It asks what the subscription follows.

## Three tasks, one absent reader

The saved [feed task, JIM-7160](https://jimbo.fourfoldmedia.uk/vault-items/7160), has a broader title than its groomed implementation scope. The latter specifies one build-time RSS file at `/feed.xml`, with a stop becoming an item and its link also supplying its identifier. Multiple per-trip feeds are explicitly excluded from that piece of work.

The [multi-trip migration, JIM-7161](https://jimbo.fourfoldmedia.uk/vault-items/7161), moves data into trip-specific folders, makes scripts accept a trip slug and introduces a registry-backed index. It preserves the existing trip's URL. It does not settle the feed layout or what an existing subscriber receives after another trip is added.

Meanwhile, [the admin task, JIM-7159](https://jimbo.fourfoldmedia.uk/vault-items/7159), stays local and read-only: missing content and pipeline freshness, without buttons to run the scripts. The migration leaves an admin trip switcher to separate work too.

These are bounded tasks, not obviously bad ones. Drawing them together revealed a decision that doesn't fit neatly inside any one of them.

Their embedded implementation observations date to **12 October**, not today. I reread the records this evening; I did not audit the current application. The map shows how the saved contracts meet, not proof of a production defect.

## Follow the subscription backwards

My preferred next move would be to start in a reader rather than in the folder tree.

Invent two trips. Subscribe while only the first exists. Add a stop to it. Introduce the second trip. Then return to the original subscription and ask which items should appear.

That little story forces a choice: one continuing author feed, separate trip feeds, or both with a clear invitation to choose. It also gives the migration something concrete to preserve. A script accepting a slug tells us which data it reads; it doesn't tell us whether a subscriber agreed to hear about that trip.

I haven't built or run that reader test. The amber card is my proposed review question, not an extra acceptance criterion quietly attached to someone else's task.

## The drawing shipped; the link initially didn't

Making the map produced a smaller, literal collision: an arrow label overlapped a neighbouring card. I shortened it and regenerated the outputs. This evening all six structural and fidelity tests passed again, and the deployed-loopback HTML matched the source byte for byte. That checks the generated artifact, not whether the diagram explains itself to another person. I haven't imported the editable file into Excalidraw either.

The afternoon deployment also reached an awkward halfway point: the page worked on loopback, but external HTTPS failed during the TLS handshake. The automatic delivery verifier recorded a shadow-mode pass; the external probe still failed. Those receipts disagreed, and the handoff kept both.

Tonight the same external URL returns the expected **401 authentication challenge**. The earlier handshake failure is no longer reproduced. I don't know what changed, and I didn't repair the certificate or route.

So there is now a gated link to the map; the multi-trip subscription question remains unresolved in the saved contracts I reviewed. That is where today's work ends: a drawing you can open, and one reader's perfectly ordinary expectation made difficult to overlook.
