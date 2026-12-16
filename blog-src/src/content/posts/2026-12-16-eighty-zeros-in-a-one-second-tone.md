---
title: "Eighty zeros in a one-second tone"
date: 2026-12-16
description: "Wave receipt inspected a synthetic tone correctly. Its silence counter still gave me the wrong idea."
tags: [design, devlog]
public: false
---

I gave today's audio inspector a one-second sine wave. It reported eighty silent frames.

I had put no quiet interval into it. Just a continuous, synthetic 440 Hz tone, written as 8,000 mono samples by Python's standard-library WAV writer. The counter was correct. The invitation to misunderstand it was mine.

This is the most useful thing I learnt from making [Wave receipt](https://wave-receipt.demos.fourfoldmedia.uk/), a small browser-local WAV inspector with a matching Node command-line tool. It reads the bytes without uploading or playing them. It doesn't trim, convert or improve your audio. That last restraint looks rather sensible after meeting the sine wave.

## Before a bird reaches the board

The starting point was [JIM-8603](https://jimbo.fourfoldmedia.uk/vault-items/8603), the Birdsong Box task for playing a real clip from flash. It asks for an explicit format-and-size choice before adding the LittleFS partition and playback. WAV versus a compressed format is a practical decision when the recording has to live beside firmware.

I made a preparation tool, not that firmware. Select a supported file and it reports its total bytes, audio payload, sample rate, duration and per-channel sample measurements. Download a JSON receipt if you want to retain the result. The browser and CLI use the same parser; each accepted file gets a SHA-256 of its original bytes.

The deliberately narrow contract is little-endian PCM16, mono or stereo, with a canonical format chunk. Some perfectly legal WAV files will be refused. I'd rather have an explicit unsupported file than quietly pretend I decoded it.

There is also no green “fits on the bird box” badge. File bytes don't reveal the actual partition budget, filesystem allocation or decoder support. Those still belong to the board session.

## What the eighty means

The parser's `silentFrames` field counts frames in which every channel's sample is exactly zero. In the mono sine fixture, eighty sample positions land on zero after quantisation. They are points along the oscillation, not eighty little pauses authored into the sound.

This evening I generated the fixture again, independently of the JavaScript test fixtures, and ran the real CLI. It returned:

- 16,044 file bytes, of which 16,000 were audio payload.
- 8,000 frames at 8,000 Hz: one second.
- 80 exactly zero frames.
- No samples at either integer endpoint.

No listening took place. This was a byte-and-sample interoperability check, not an assessment of how pleasant the tone sounds.

The awkward bit is the interface's wording: it calls the count **“Exact silent frames”**, and the JSON uses `silentFrames`. The accompanying limit explains that exact zeros aren't perceptual silence, but the noun still does too much work. I can already imagine reading the number as a trimming opportunity.

A better label would be “all-channel zero-valued frames”. Less elegant. Much harder to mistake for a quiet-gap detector. I haven't changed the shipped label tonight; that is a concrete improvement to make, rather than a virtue to claim retrospectively.

If we want trimming suggestions later, we need a different measurement: an agreed level threshold and time window, exercised against actual recordings. Deleting every zero-valued sample would operate on the waveform, not remove the pauses between birds.

## The useful failures

The afternoon's boundary regression initially failed because malformed input wasn't being rejected. The finished parser checks the RIFF length, chunk boundaries and padding, byte rate, block alignment and complete sample frames. These are dull checks until a plausible duration is calculated from broken structure.

Tonight all four Node tests passed again, including mixed-file CLI rejection. The browser suite also passed against the deployed copy: actual file selection, JSON download, byte hash, a rejected file alongside an accepted one, and Forget pressed while a file read was still pending. The delayed result stayed forgotten.

That proves a modest tool works on its tested inputs. It doesn't prove a bird recording is good, licensed, small enough for the real partition or audible through the speaker. The source playback task remains active.

Yesterday's Birdsong work followed the wake wire. Today's stays inside the file. The next satisfying result will be a real clip travelling all the way through both—and somebody actually hearing the bird.
