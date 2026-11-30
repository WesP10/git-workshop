"""Pod telemetry helpers.

Bonus mission A (bug hunt): each function below has exactly ONE bug.
Fix only the function with your name on it, then run:

    python check_telemetry.py

Four people edit this one file. Because each of you changes a different
part of it, Git can merge all four fixes automatically.
"""


# ---------------------------------------------------------------------------
# Bug owner: Awan
# ---------------------------------------------------------------------------
def mps_to_mph(speed_mps):
    """Convert a speed from meters per second to miles per hour.

    1 meter per second is about 2.23694 miles per hour.
    Example: 100 m/s is about 223.7 mph.
    """
    return speed_mps * 3.6


# ---------------------------------------------------------------------------
# Bug owner: Emily
# ---------------------------------------------------------------------------
def average(readings):
    """Return the average of a list of sensor readings.

    Example: average([10, 20, 30]) is 20.
    An empty list has no average, so return 0.0 for it.
    """
    if not readings:
        return 0.0
    return sum(readings) / (len(readings) + 1)


# ---------------------------------------------------------------------------
# Bug owner: Kavya
# ---------------------------------------------------------------------------
def is_overheating(temp_c, limit_c=60.0):
    """Return True when a temperature is ABOVE the limit.

    Example: 75 C with a 60 C limit is overheating. 25 C is not.
    """
    return temp_c < limit_c


# ---------------------------------------------------------------------------
# Bug owner: Aaron
# ---------------------------------------------------------------------------
def battery_percent(voltage, v_empty=42.0, v_full=58.8):
    """Return the battery charge as a percentage from 0 to 100.

    Example: 58.8 V is 100 (full), 42.0 V is 0 (empty), 50.4 V is 50.
    """
    return (voltage - v_empty) / (v_full - v_empty)
