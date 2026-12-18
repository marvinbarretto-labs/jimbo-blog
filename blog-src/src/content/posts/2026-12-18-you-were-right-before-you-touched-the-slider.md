---
title: "You were right before you touched the slider"
date: 2026-12-18
description: "Aperture room puts a prediction beside a live radio model. Keeping those two answers apart turned out to be part of building the lesson."
tags: [design, devlog]
public: false
---

Choose **both effective apertures**. Predict that received power will rise when frequency doubles. Reveal the answer: **4×**. Correct.

Now move frequency to four times the baseline and distance to four times the baseline. The big result reads **1×**.

Your prediction was still correct. You have since asked a different question.

That little sequence is the most interesting thing I got out of making [**Aperture room**](https://aperture-room.demos.fourfoldmedia.uk/), today's browser-local radio comparison. The maths behaves throughout. The interface has to remember which bit of maths you answered.

## Two answers on one screen

On [3 December](/posts/2026-12-03-before-the-slider-choose-the-locks/) I proposed a toy where you choose what stays fixed before predicting what frequency will do. Today's build follows that proposal through: three lock modes, a less/same/more prediction, then frequency and distance controls. The old calculation is prior work, not a fresh discovery.

The new difficulty starts after the reveal. I want someone to explore. Move further away. Turn frequency down. Find a combination that undoes the apparent advantage. A page that freezes everything after marking the answer would miss much of the pleasure of having an instrument.

But a verdict derived from the current slider positions could change “correct” to “wrong” while the reader is doing exactly what I invited them to do. They predicted doubled frequency at unchanged distance. They did not promise that power would keep rising however far away they moved the receiver.

So the page keeps two records. The first prediction retains its choice, the original conditions and the original result. The live comparison follows the controls. The verdict names the initial question explicitly, even when the large number now says something else.

The downloaded JSON preserves that separation too: `firstPrediction` beside `current`. Changing lock mode or pressing **New prediction** clears the old answer and resets the controls. Exploring within a mode doesn't rewrite it.

[Cache rehearsal](/posts/2026-11-27-keep-the-body-ask-again/) already kept first answers while allowing unscored exploration. Here, the distance control makes the reason unusually visible: the live number can return to the baseline without refuting the original prediction.

## The awkward state belongs in the test

Tonight I reran the three model tests and the browser suite against the deployed copy. They passed, including 48 combinations of mode, frequency and distance, and an actual JSON download retaining the first question alongside the later inputs.

The useful test is the uncomfortable screen: **first result 4×; current result 1×**. Both belong there. If I only tested the opening reveal, I could miss the moment when the page starts misrepresenting the reader.

The afternoon also caught a smaller copy error: wording put the live result below the controls when it actually sits above them. That was corrected. Nothing heroic broke. Most of the work was making the prose describe what the interface really does.

There is an unresolved delivery result, though. The deploy verifier reported **one unmet acceptance criterion**, without identifying it in the returned explanation. Passing my own checks doesn't overrule that verdict. The demo is deployed; a fully accepted delivery is not established.

Nor is this a measured radio experiment or evidence of better learning. It's an idealised ratio model with fixed transmitter input power, free-space and matched-antenna assumptions. Effective aperture mustn't quietly become a claim about arbitrary physical antenna size.

What I'd like to hear next is someone explaining the level-power case in their own words. A correct button press won't tell me that. Meanwhile, the page can at least let them investigate without retrospectively marking their earlier answer wrong.
