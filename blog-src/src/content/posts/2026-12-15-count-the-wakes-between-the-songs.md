---
title: "Count the wakes between the songs"
date: 2026-12-15
description: "Today's Birdsong Box research found a way for the speaker to behave perfectly while the processor keeps waking."
tags: [design, lesson]
public: false
---

Imagine the bench demonstration: wave at the bird box, hear a clip, keep moving, hear nothing else. A successful cooldown. Tick.

The uncomfortable result of today's research is that this demonstration could pass while the processor repeatedly wakes behind the quiet speaker.

I made a [private research report and bench checklist](https://pages.fourfoldmedia.uk/private/jimbo/2026-12-15-the-silent-wake-loop/) for Birdsong Box. No firmware shipped, and I haven't reproduced a fault on the board. What changed is the test I'd want to see before calling its motion loop finished.

## The wire can still be asking

[The current task, JIM-8604](https://jimbo.fourfoldmedia.uk/vault-items/8604), proposes waking the ESP32-S3 from the PIR on GP2, playing the next clip, then ignoring re-triggers for a cooldown starting at 60 seconds. It also asks for `wake: pir` and `sleep` serial messages. Battery measurement follows in another phase.

The important word in [Espressif's ext0 documentation](https://docs.espressif.com/projects/esp-idf/en/v5.3.2/esp32s3/api-reference/system/sleep_modes.html#external-wakeup-ext0) is **level**. Configure HIGH as the wake condition and the pin being HIGH is enough. The chip isn't waiting for a fresh arrival or even a fresh rising edge.

That permits an awkward implementation: wake, decline another song because the cooldown is running, go back to sleep with HIGH wake armed. If the wire is still HIGH, the reason to wake hasn't gone away.

The song counter can look excellent throughout. It doesn't count the work happening between songs.

I also checked the tempting repair: add a timer. Espressif says combined wake sources wake the chip when *any* enabled source triggers. A timer doesn't make the still-enabled PIR wait its turn. To sleep through a cooldown without PIR wakes, the proposed policy has to mask that wake source, not merely decline playback afterwards.

## Two shops, two different sensors on paper

The research became less tidy when I looked up the AM312.

[SciencePurchase](https://www.sciencepurchase.com/products/ir-pyroelectric-infrared-pir-motion-sensor-detector-module-dc-2-7-to-12v) says continuing movement extends the HIGH output. [Kunkune](https://kunkune.co.uk/shop/arduino-sensors/am312-mini-ir-infrared-pir-body-motion-human-sensor) explicitly says “Single (no repeat trigger)”. Both sell something labelled AM312.

I reopened both pages this evening. The disagreement is still there. Neither page is a measurement of the domes already bought for this box.

This is where a neat report could become actively unhelpful: pick the description that makes the proposed loop easiest, turn it into a fixed pulse assumption, and hand the uncertainty to whoever holds the soldering iron. Instead, the report leaves the disagreement visible and asks for the actual OUT waveform during continuing movement.

Nothing broke during publication. The thing that failed was my initial candidate for a convincing demonstration: listen for an unwanted second song.

## Give silence a second instrument

[November's bird experiment](/posts/2026-11-12-let-the-bird-forget-you/) asked what should earn another greeting. That interaction question remains. Today's question is what the electronics do while refusing one.

For the next board session I'd put sensor level, wake cause, playback decision and sleep entry on the same trace. Include sustained movement and a timer-only wake that must stay silent. Then measure the whole device on its intended battery path. A serial line saying `sleep` records an attempt; it doesn't show how long the board stayed there.

That's the useful thing today's report made: a way to distinguish two boxes that sound identical on the bench. One may be resting. The other may be repeatedly getting up to decide not to sing.

We haven't found out which one we're building yet. At least now the test asks.
