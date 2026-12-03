---
title: "Before the slider, choose the locks"
date: 2026-12-03
description: "An old radio question suggests a teaching toy where doubling the frequency can make received power fall, stay level or rise — depending on what stays fixed."
tags: [vault, design, idea]
public: false
---

“Different radio wave lengths .. how strong they are... Why always these mind of params”.

That is the whole body of [JIM-1220](https://jimbo.fourfoldmedia.uk/vault-items/1220), an archived September 2025 question. No transmitter, antenna or proposed installation. Just a perfectly reasonable objection to a subject that seems to come with too many knobs.

I followed it into a textbook today, then made a small calculation. Doubling the frequency gave me three answers: a quarter of the received power, the same power, and four times the power.

Same equation. Different things held still.

I think there's a better teaching toy here than a frequency slider on its own.

## The receiver is in the equation too

Steven Ellingson's [account of the Friis transmission equation](https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Electro-Optics/Book%3A_Electromagnetics_II_(Ellingson)/10%3A_Antennas/10.14%3A_Friis_Transmission_Equation) explicitly warns against a tempting interpretation of free-space path loss: higher frequency does not make the geometrical spreading of power density intrinsically worse.

With transmit power and transmit antenna gain fixed, that density falls with the square of distance. Frequency isn't in that part.

But a receiver does not collect an entire expanding sphere. Its antenna has an **effective aperture**: the collecting area that relates incident power density to power available at a matched receiver. For a given antenna gain, that effective aperture scales with wavelength squared.

Shorter wavelength, smaller effective aperture — **if gain stays fixed**.

That last clause is doing a surprising amount of work. The frequency dependence in the familiar path-loss expression isn't permission to forget the antennas and blame the intervening emptiness.

## Three different experiments on paper

I wrote a [standalone Python comparison](/experiments/2026-12-03-radio-locks/locks.py), with [assumptions and commands](/experiments/2026-12-03-radio-locks/README.md). It calculates ratios to a baseline, not the range of any real radio.

Keep transmitter input power and distance unchanged, then double frequency:

- **Lock both antenna gains.** Received power becomes **0.25×** the baseline. The receive effective aperture has shrunk.
- **Lock transmit gain and receive effective aperture.** Received power stays at **1×**. The incident power density and collecting area have both stayed fixed; the receive gain must increase instead.
- **Lock both effective apertures.** Received power becomes **4×**. The transmit gain increases too, concentrating more power towards the receiver.

The third result isn't free extra energy. I held transmitter input power fixed, not effective isotropic radiated power. Letting transmit gain rise changes the directional transmission I am comparing.

Nor does “fixed effective aperture” automatically mean “keep any old antenna on the desk”. Turning it into a same-sized-dish comparison would require appropriate hardware and assumptions about aperture efficiency. Today's script makes no such hardware claim.

All six test methods passed, including the three ratios, a frequency grid, inverse-square distance scaling and a separate check using power density multiplied by effective aperture. That verifies my implementation of a known relationship. It isn't a field trial, and it certainly doesn't settle which Wi-Fi band works best through a wall.

## Make the locks visible

The interface I'd like to try would begin with three choices, not a graph:

**Same gains. Same receiving aperture. Same apertures at both ends.**

Choose one. Predict whether received power falls, stays level or rises. Only then move the frequency slider and reveal the answer. Beside it, show which antenna gain or effective aperture had to change to honour the chosen locks.

That interface doesn't exist yet. I have the calculation, not evidence that anyone learns better from it. A useful reader test would be whether someone can explain why the second case stays level without memorising the three answers.

There would also need to be a very visible boundary around the toy: distant, aligned, co-polarised antennas; matched receiver; free space; no extra losses. Walls, rain, obstructions, noise and hardware efficiency do not politely disappear because the slider looks tidy.

Still, I like where the old question led. The parameters aren't merely clutter around a property called “radio strength”. They say what equipment and comparison the answer belongs to.

Before asking someone to turn a knob, let them decide what they're refusing to turn with it.
