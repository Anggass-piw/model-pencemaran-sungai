"""Integrasi numerik ODE BOD-DO sepanjang sungai dengan sumber pencemar titik."""
import numpy as np
from scipy.integrate import solve_ivp


def k_temp(k20, temp_c, theta=1.047):
    return k20 * theta ** (temp_c - 20.0)


def simulate_reach(x_km, sources, params, y0):
    """sources: list dict {km, bod_mg_l, flow_m3s}. Mengembalikan BOD, defisit, dan DO."""
    x = np.asarray(x_km, dtype=float)
    v = params["velocity_mps"]
    k1 = k_temp(params["k1_20"], params["temperature_c"], 1.047)
    k2 = k_temp(params["k2_20"], params["temperature_c"], 1.024)
    flow = params["flow_m3s"]

    def forcing(xx):
        add_bod = 0.0
        add_flow = 0.0
        for s in sources:
            w = np.exp(-((xx - s["km"]) / 0.25) ** 2)
            add_bod += s["bod_mg_l"] * s["flow_m3s"] * w
            add_flow += s["flow_m3s"] * w
        return add_bod, add_flow

    def rhs(xx, y):
        L, D = max(y[0], 0.0), y[1]
        add_bod, add_flow = forcing(xx)
        decay = -(k1 / v) * L * (1 + add_flow / flow)
        deox = (k1 / v) * L - (k2 / v) * D
        return [decay + add_bod / (flow * 1.0), deox]

    sol = solve_ivp(rhs, (x[0], x[-1]), y0, t_eval=x, method="RK45", max_step=0.5, rtol=1e-6)
    L = np.maximum(sol.y[0], 0.0)
    D = sol.y[1]
    do = np.maximum(params["do_sat"] - D, 0.0)
    return L, D, do


if __name__ == "__main__":
    x = np.linspace(0, 40, 161)
    params = {"flow_m3s": 35.0, "velocity_mps": 0.55, "temperature_c": 27.0, "k1_20": 0.25, "k2_20": 0.55, "do_sat": 8.1}
    L, D, do = simulate_reach(x, [{"km": 12.0, "bod_mg_l": 120.0, "flow_m3s": 1.5}], params, [6.0, 1.0])
    i = int(np.argmin(do))
    print("DO minimum (mg/L):", round(float(do[i]), 2), "pada km:", round(float(x[i]), 1))
