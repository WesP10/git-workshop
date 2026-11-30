"""Checks for telemetry.py. Run with:  python check_telemetry.py"""

import telemetry


def _close(a, b, tolerance=0.05):
    return abs(a - b) <= tolerance


def run_checks():
    """Return a list of (function name, bug owner, passed) tuples."""
    checks = [
        ("mps_to_mph", "Awan", lambda: _close(telemetry.mps_to_mph(100), 223.69)
            and _close(telemetry.mps_to_mph(0), 0.0)),
        ("average", "Emily", lambda: _close(telemetry.average([10, 20, 30]), 20.0)
            and _close(telemetry.average([]), 0.0)),
        ("is_overheating", "Kavya", lambda: telemetry.is_overheating(75) is True
            and telemetry.is_overheating(25) is False),
        ("battery_percent", "Aaron", lambda: _close(telemetry.battery_percent(58.8), 100.0)
            and _close(telemetry.battery_percent(50.4), 50.0)
            and _close(telemetry.battery_percent(42.0), 0.0)),
    ]
    results = []
    for name, owner, check in checks:
        try:
            passed = bool(check())
        except Exception:
            passed = False
        results.append((name, owner, passed))
    return results


def main():
    results = run_checks()
    print()
    print("  TELEMETRY CHECKS")
    print("  " + "-" * 44)
    for name, owner, passed in results:
        status = "PASS" if passed else "FAIL"
        note = "" if passed else "  <- %s, this one is yours" % owner
        print("  [%s] %-18s%s" % (status, name + "()", note))
    passing = sum(1 for _, _, passed in results if passed)
    print("  " + "-" * 44)
    print("  %d of %d passing" % (passing, len(results)))
    if passing == len(results):
        print("  All systems nominal. Nice work.")
    print()


if __name__ == "__main__":
    main()
