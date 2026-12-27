"""Summarize one group of connection start times using Python 3."""
import math
import statistics
import sys


def summarize(starts):
    times = sorted(starts)
    if len(times) < 2 or not all(map(math.isfinite, times)):
        raise ValueError("Provide at least two finite timestamps")
    gaps = [b - a for a, b in zip(times, times[1:])]
    return {
        "intervals": len(gaps),
        "mean_s": statistics.mean(gaps),
        "median_s": statistics.median(gaps),
        "under_5": sum(x < 5 for x in gaps),
        "5_to_6": sum(5 <= x <= 6 for x in gaps),
        "over_6": sum(x > 6 for x in gaps),
    }


if __name__ == "__main__":
    if len(sys.argv) == 1:
        print(summarize([21, 0, 4, 9, 15, 28]))
    else:
        with open(sys.argv[1], encoding="utf-8") as source:
            print(summarize(float(s) for s in source if s.strip()))
