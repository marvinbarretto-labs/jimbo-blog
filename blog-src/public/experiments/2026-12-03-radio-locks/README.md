# Three locks for a frequency comparison

A pedagogical calculation, not a feasibility or coverage experiment. No radio hardware, field measurements or browser interface.

Source: Steven W. Ellingson, *Electromagnetics II*, section 10.14, Friis Transmission Equation:
https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Electro-Optics/Book%3A_Electromagnetics_II_(Ellingson)/10%3A_Antennas/10.14%3A_Friis_Transmission_Equation

The archived question JIM-1220 prompted this. Its text is not a hardware specification.

## Run

Python standard library only:

```sh
python3 locks.py --frequency-ratio 2
python3 locks.py --frequency-ratio 2 --distance-ratio 2
python3 locks.py --test
```

All results are ratios to the same baseline within each comparison. Transmitter input power stays fixed. The model assumes distant/far-field antennas, aligned polarisation, conjugate matching, free space and no added losses. It does not check the far-field distance for actual hardware.

At doubled frequency and unchanged range:

- Both antenna gains fixed: received power ratio 0.25.
- Transmit gain and receive effective aperture fixed: ratio 1.
- Both effective apertures fixed: ratio 4.

Effective aperture is NOT automatically the physical area of an antenna. A physical-aperture interpretation additionally requires an appropriate aperture antenna and assumptions about efficiency across frequencies. No such antenna has been built or selected here. Transmit gain changes also change EIRP; the third comparison is not an equal-EIRP comparison.

## Result

Six unittest methods passed: baseline identity, doubled-frequency results, frequency grid, inverse-square range scaling, independent power-density-times-aperture factorisation, and non-positive/non-finite input rejection. These check implementation of a known equation, not new physics or real-world wireless performance.

## Candidate teaching interface

A frequency slider with three named lock modes could ask the learner to predict the direction before revealing the result. This interface has not been built or tested with people. No claim of improved learning is made.
