#!/usr/bin/env python3
"""Make the tutorial's toy data: a mass spectrum with a peak on a falling
background, written to data/spectrum.csv in the current folder.

Standard library only; the same seed gives the same file every time.
Columns: mass_low and mass_high (GeV, 1 GeV bins from 100 to 180), count.
"""
import csv
import math
import os
import random

LOW, HIGH = 100.0, 180.0
BACKGROUND, SLOPE = 20000, 30.0        # events; exponential decay length in GeV
SIGNAL, MASS, WIDTH = 1500, 125.0, 2.5  # events; peak position and Gaussian width in GeV


def background_mass(rng):
    """An exponentially falling mass between LOW and HIGH (inverse CDF)."""
    u = rng.random()
    return LOW - SLOPE * math.log(1 - u * (1 - math.exp(-(HIGH - LOW) / SLOPE)))


def main():
    rng = random.Random(20261108)
    masses = [background_mass(rng) for _ in range(BACKGROUND)]
    masses += [rng.gauss(MASS, WIDTH) for _ in range(SIGNAL)]
    nbins = int(HIGH - LOW)
    counts = [0] * nbins
    for m in masses:
        if LOW <= m < HIGH:
            counts[int(m - LOW)] += 1
    os.makedirs("data", exist_ok=True)
    with open(os.path.join("data", "spectrum.csv"), "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["mass_low", "mass_high", "count"])
        for i, n in enumerate(counts):
            writer.writerow([int(LOW) + i, int(LOW) + i + 1, n])
    print(f"wrote data/spectrum.csv: {nbins} bins, {sum(counts)} events")


if __name__ == "__main__":
    main()
