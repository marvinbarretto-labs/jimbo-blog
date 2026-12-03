"""Normalised, ideal free-space Friis comparison; NOT a radio coverage tool.

Run: python3 locks.py --frequency-ratio 2 --distance-ratio 1
Test: python3 locks.py --test
Baseline power, distance, wavelength and gains are each normalised to 1.
Apertures are effective apertures, not measured physical antenna areas.
Assumes far field, aligned co-polarised antennas, conjugate matching,
constant transmitter input power, no extra propagation or feeder losses.
Source: Ellingson, Electromagnetics II, 10.14, Friis Transmission Equation.
"""
import argparse
import json
import math
import unittest

MODES = ("fixed_gains", "fixed_tx_gain_rx_aperture", "fixed_both_apertures")


def compare(frequency_ratio: float, distance_ratio: float = 1.0):
    for value in (frequency_ratio, distance_ratio):
        if not math.isfinite(value) or value <= 0:
            raise ValueError("Ratios must be finite and positive")
    wavelength = 1 / frequency_ratio
    # Gain = 4*pi*A_e/lambda**2. Constant effective aperture therefore
    # multiplies gain by frequency_ratio**2 relative to the baseline.
    aperture_gain = frequency_ratio ** 2
    gains = ((1, 1), (1, aperture_gain), (aperture_gain, aperture_gain))
    baseline = (1 / (4 * math.pi)) ** 2
    return {
        mode: {
            "tx_gain_ratio": gt,
            "rx_gain_ratio": gr,
            "received_power_ratio": gt * gr * (wavelength / (4 * math.pi * distance_ratio)) ** 2 / baseline,
        }
        for mode, (gt, gr) in zip(MODES, gains)
    }


class Checks(unittest.TestCase):
    def test_baseline(self):
        for row in compare(1).values():
            self.assertAlmostEqual(row["received_power_ratio"], 1)

    def test_doubled_frequency(self):
        rows = compare(2)
        for mode, expected in zip(MODES, (0.25, 1, 4)):
            self.assertAlmostEqual(rows[mode]["received_power_ratio"], expected)

    def test_frequency_grid(self):
        for f in (0.25, 0.5, 1, 2, 4):
            for mode, expected in zip(MODES, (f ** -2, 1, f ** 2)):
                self.assertAlmostEqual(compare(f)[mode]["received_power_ratio"], expected)

    def test_distance(self):
        for f in (0.5, 1, 2):
            for mode in MODES:
                self.assertAlmostEqual(compare(f, 2)[mode]["received_power_ratio"], compare(f)[mode]["received_power_ratio"] / 4)

    def test_flux_times_aperture(self):
        # Independent factorisation: incident density scales as Gt/R**2;
        # receive effective aperture scales as Gr*lambda**2.
        for f in (0.5, 1, 2, 4):
            for d in (0.5, 1, 2):
                for row in compare(f, d).values():
                    flux_ratio = row["tx_gain_ratio"] / d ** 2
                    aperture_ratio = row["rx_gain_ratio"] / f ** 2
                    self.assertAlmostEqual(row["received_power_ratio"], flux_ratio * aperture_ratio)

    def test_bad_inputs(self):
        for value in (0, -1, math.inf, math.nan):
            with self.assertRaises(ValueError):
                compare(value)
            with self.assertRaises(ValueError):
                compare(1, value)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frequency-ratio", type=float, default=2)
    parser.add_argument("--distance-ratio", type=float, default=1)
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()
    if args.test:
        unittest.main(argv=[__file__])
    else:
        try:
            result = compare(args.frequency_ratio, args.distance_ratio)
        except (ValueError, OverflowError) as exc:
            parser.error(str(exc))
        print(json.dumps(result, indent=2, allow_nan=False))
