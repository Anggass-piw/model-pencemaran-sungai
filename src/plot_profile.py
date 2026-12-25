"""Plot profil longitudinal BOD dan DO sungai (analitik + numerik)."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import yaml
from streeter_phelps import oxygen_profile, critical_point
from bod_do_ode import simulate_reach

ROOT = Path(__file__).resolve().parents[1]


def make_plot(out=ROOT / "profil_sungai.png"):
    cfg = yaml.safe_load((ROOT / "configs/discharge_sources.yaml").read_text())
    seg = pd.read_csv(ROOT / "data/river_segments.csv").sort_values("km")
    p = cfg["river"]
    x = seg["km"].to_numpy()
    L0 = cfg["upstream"]["bod_mg_l"]; do0 = cfg["upstream"]["do_mg_l"]
    D0 = p["do_sat"] - do0
    do_ana, _ = oxygen_profile(x, p["velocity_mps"], p["do_sat"], L0, D0, p["k1_20"], p["k2_20"])
    L_num, _, do_num = simulate_reach(x, cfg["sources"], p, [L0, D0])
    t_crit = critical_point(L0, D0, p["k1_20"], p["k2_20"])
    fig, axes = plt.subplots(2, 1, figsize=(11, 7), sharex=True)
    axes[0].plot(x, L_num, color="#8d6e63", lw=2, label="BOD (ODE numerik)")
    axes[0].axhline(3.0, color="red", ls="--", lw=1, label="baku mutu BOD 3 mg/L")
    axes[0].set_ylabel("BOD (mg/L)"); axes[0].legend(); axes[0].grid(alpha=0.3); axes[0].set_title("Profil Kualitas Air Sungai")
    axes[1].plot(x, do_num, color="#1565c0", lw=2, label="DO (ODE numerik)")
    axes[1].plot(x, do_ana, color="#90caf9", ls="--", label="DO (Streeter-Phelps analitik)")
    axes[1].axhline(4.0, color="red", ls="--", lw=1, label="batas kritis DO 4 mg/L")
    for s in cfg["sources"]:
        axes[1].axvline(s["km"], color="#ef6c00", ls=":", lw=1)
        axes[1].text(s["km"] + 0.3, 6.2, f"{s['name']}\n({s['bod_mg_l']} mg/L)", fontsize=7, color="#ef6c00")
    axes[1].set_xlabel("Jarak dari hulu (km)"); axes[1].set_ylabel("DO (mg/L)"); axes[1].legend(loc="lower right"); axes[1].grid(alpha=0.3)
    fig.tight_layout(); fig.savefig(out, dpi=120); plt.close(fig)
    return out, {"do_min_mg_l": round(float(do_num.min()), 2), "do_min_km": round(float(x[int(np.argmin(do_num))]), 1), "critical": t_crit}


if __name__ == "__main__":
    out, info = make_plot()
    print("DO minimum (mg/L):", info["do_min_mg_l"], "pada km:", info["do_min_km"])
    print("gambar:", out)
