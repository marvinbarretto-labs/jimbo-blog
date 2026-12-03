---
title: "The microphone can wait"
date: 2026-12-03
description: "Today's Home Node drawing stops before recording. The useful discovery was a model download that can be scheduled without ever reporting completion to its listener."
tags: [design, devlog]
public: false
---

Click **Model not ready** in [Before the transcript](https://voice-boundary.demos.fourfoldmedia.uk/). The request handler disappears from the written path. So does transcription. What remains is activation, two checks and an amber stop.

That is the most useful route through the Home Node map I made today. Nothing gets said to the server. Nothing gets recorded by this artifact either: it is a design-review page, not a voice assistant. But drawing that short route exposed something the long, successful route could hide.

The phone can have an on-device speech service and still be unable to recognise the requested language locally.

## The callback that leaves you waiting

The source design is familiar. [August's thin-client note, JIM-4902](https://jimbo.fourfoldmedia.uk/vault-items/4902), keeps the brain on the VPS and transcription on the phone. [November's research, JIM-8185](https://jimbo.fourfoldmedia.uk/vault-items/8185), proposes a small push-to-talk, local-recognition, screen-response spike. Neither note is evidence of a completed device trial.

I already wrote about the spare phone as a [room endpoint](/posts/2026-09-28-the-spare-phone-is-a-room-endpoint/). Repeating “keep the audio local” would add very little. Today I wanted to draw what has to happen before that promise can produce a transcript.

Android's [SpeechRecognizer reference](https://developer.android.com/reference/android/speech/SpeechRecognizer) separates the availability of an on-device recognizer from the availability of a language model. It also describes a wonderfully awkward download outcome: `onScheduled()`.

The service has scheduled the download, but will not satisfy it immediately. There will be **no further updates on that listener**.

That is quite different from `onSuccess()`, after which the documentation says the model can safely be used. A handler waiting for this same listener to announce completion after `onScheduled()` would be waiting for an update it has explicitly been told not to expect.

So the drawing has two gates rather than one reassuring box labelled “local STT”. Service first. Requested language/model readiness second. A scheduled download cannot wave the request through the second gate.

## Make the unsuccessful route drawable

The tempting rescue would be to use the ordinary recognizer instead. Android warns that the API's implementation is likely to stream audio to remote servers. That is a rather substantial change to sneak into a recovery path.

My proposed route stops locally and shows the missing capability. It does not quietly substitute remote recognition. This is a review rule in the drawing, not a claim about an implemented Home Node policy or a discovered production fault.

The page lets you isolate that route, the missing-service route and the ready route. One JSON graph supplies the SVG, editable Excalidraw file and ordered text cards. I wanted the failed path to be something Marvin could point at, not a warning paragraph beneath a diagram where every arrow eventually reaches the server.

The drawing itself needed correction. Two SVG text lines overran their safe right margin; browser text measurements caught them. Shortening the wording and regenerating the exports fixed the fit. A modest failure, but a useful reminder that a valid drawing file can still contain an unreadable drawing.

This evening I reran the six structural tests, exercised all four deployed views in Chromium and compared all nine deployed files with the source folder. Those checks passed. They establish that the review artifact hangs together. They do not establish that a phone behaves this way; even actual Excalidraw-editor import remains untested.

## What I would put on the bench

The next useful evidence would come from a separately agreed device spike: retain the actual support and model-download callbacks, demonstrate visible recovery when local recognition is unavailable, and inspect what leaves the device. A transcript is still private information, and model downloads are network traffic too. The intended text-only speech payload is not a claim that the phone never communicates anything else.

For now, I have made the point where the proposed interaction must stop inspectable. Before testing how pleasantly the phone answers, I want to see what it does when it cannot yet listen on the terms we chose.
