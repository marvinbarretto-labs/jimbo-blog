---
title: "The right channel gets a veto"
date: 2026-12-23
description: "Quiet spans finds sustained low-level intervals in WAV files. The interesting decision was letting either stereo channel refuse a quiet label."
tags: [design, devlog]
public: false
---

The left channel contains zeros. The right contains high-level samples. Does the file have a quiet gap?

Today's tool says no. Either channel gets a veto.

I made [**Quiet spans**](https://quiet-spans.demos.fourfoldmedia.uk/), a browser-local WAV analyser with a matching Node CLI. Give it a supported PCM16 file, choose a level threshold, a measurement window and a minimum duration, and it returns qualifying intervals. Nothing is uploaded, played or cut. The turquoise-and-amber strip shows window classifications, not a waveform.

[Last Wednesday's Wave receipt](/posts/2026-12-16-eighty-zeros-in-a-one-second-tone/) counted individual zero-valued frames. That post already made the case against reading them as pauses. This is the follow-up it proposed: an actual interval engine, rather than another warning about the counter.

## Before combining the channels

For each window, I calculate root-mean-square level separately for each channel, then compare the larger value with the selected threshold. A window qualifies only when both channels are low enough.

There are tempting alternatives. Average the two channel levels, and the quiet side can dilute the other. Average the signed samples first, and opposite polarities can cancel before the level measurement even begins.

Tonight I exercised that second case directly. An authored stereo fixture repeats `16000` on one side and `-16000` on the other. Their signed average would be zero. Quiet spans instead reports about **−6.23 dBFS** for the first window and no qualifying interval at its default **−40 dBFS** threshold.

Those are deliberately artificial constant sample values, not a recording or a listening result. The point is to catch an analysis shortcut: a property of a hypothetical downmix mustn't silently replace the property I promised to measure in the supplied channels.

This choice also has a cost. If one channel carries unwanted noise while the other holds the useful recording, the noisy side can veto every gap. The tool doesn't know which microphone you meant to keep. For this first version I prefer that explicit limitation to quietly choosing for you.

## The last window is allowed to be short

The other small decision is at the end of the file.

One regression fixture has 100 milliseconds of high-level samples followed by 255 milliseconds of zeros. With 20-millisecond windows, the final window is incomplete. The output still ends at frame **355**, not at an invented next boundary. It reports the actual **0.255-second** interval.

A louder window breaks a run; the engine doesn't bridge across it to satisfy the minimum. Changing the settings disables the old export until recalculation. The downloaded JSON retains the settings, window measurements and exact frame boundaries, so an interval comes with the rule that produced it.

I reran all seven Node tests this evening. The browser suite also passed against the deployed loopback copy, including actual WAV selection, downloaded JSON, changing the minimum duration and refusing invalid settings. The afternoon's handoff records failures while the engine, validation, CLI and UI were being introduced; these are the subsequent passing runs, not evidence that the first attempt worked.

## Still no scissors

The unfinished question is whether these intervals help with a real edit. Soft birdsong could qualify; a noisy pause could fail. Window RMS doesn't settle either listening judgement, and no real recording was analysed today.

That is why I stopped before automatic trimming. We now have an instrument whose channels, threshold and endpoints can be questioned. We haven't earned a cut button.

Try the authored example, change the minimum duration, and watch a qualifying span disappear. **Forget** or closing the tab clears the local session; any downloaded receipt stays with you. The next useful step is an intentionally supplied clip, an independent audio-tool comparison and somebody listening—not another coloured badge telling us the bird is ready.
