"""Observation window planner for EU ground-based observatories."""
import math


def airmass(elevation_deg):
    """Return relative airmass for an elevation above the horizon."""
    if not 0 < elevation_deg <= 90:
        raise ValueError("elevation must be in (0, 90]")
    return 1.0 / math.sin(math.radians(elevation_deg))


def plan_windows(samples, min_elevation=30.0):
    """Return contiguous [start, end] minute windows at or above min_elevation."""
    if not 0 < min_elevation <= 90:
        raise ValueError("min_elevation must be in (0, 90]")
    windows = []
    start = None
    last = None
    for minute, elev in samples:
        ok = elev >= min_elevation
        if ok and start is None:
            start = minute
        elif not ok and start is not None:
            windows.append([start, last])
            start = None
        if ok:
            last = minute
    if start is not None:
        windows.append([start, last])
    return windows
