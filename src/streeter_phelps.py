"""Solusi analitik Streeter-Phelps untuk defisit oksigen terlarut (DO sag)."""
import numpy as np


def do_deficit(t, L0, D0, k1, k2):
    """t: waktu tempuh (hari), L0: BOD awal (mg/L), D0: defisit DO awal (mg/L)."""
    if abs(k1 - k2) < 1e-9:
        return (k1 * L0 * t + D0) * np.exp(-k1 * t)
    return k1 * L0 / (k2 - k1) * (np.exp(-k1 * t) - np.exp(-k2 * t)) + D0 * np.exp(-k2 * t)


def critical_point(L0, D0, k1, k2):
    """Waktu dan jarak titik kritis (DO minimum) untuk k1 != k2."""
    if abs(k1 - k2) < 1e-9 or L0 <= 0:
        return None, None
    inner = (k2 / k1) * (1 - D0 * (k2 - k1) / (k1 * L0))
    if inner <= 0:
        return 0.0, 0.0
    tc = np.log(inner) / (k2 - k1)
    return (float(tc), float(do_deficit(tc, L0, D0, k1, k2))) if tc > 0 else (0.0, float(D0))


def oxygen_profile(x_km, velocity_mps, do_sat, L0, D0, k1, k2):
    t = np.asarray(x_km) * 1000.0 / velocity_mps / 86400.0
    D = do_deficit(t, L0, D0, k1, k2)
    return np.maximum(do_sat - D, 0.0), D


if __name__ == "__main__":
    tc, dc = critical_point(L0=8.0, D0=1.5, k1=0.3, k2=0.6)
    print("waktu kritis (hari):", round(tc, 2) if tc is not None else None,
          "| defisit maks (mg/L):", round(dc, 2) if dc is not None else None)
