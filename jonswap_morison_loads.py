import numpy as np

RHO = 1025.0  # Seawater density (kg/m^3)
G = 9.81      # Gravitational acceleration (m/s^2)


def jonswap_spectrum(
    frequencies: np.ndarray, hs: float, tp: float, gamma: float = 3.3
) -> np.ndarray:
    """
    Compute the JONSWAP spectral density S(f) [m^2/Hz] for a given
    significant wave height Hs (m) and peak period Tp (s).
    """
    fp = 1.0 / tp
    sigma = np.where(frequencies <= fp, 0.07, 0.09)
    alpha = 0.0624 / (0.230 + 0.0336 * gamma - 0.185 / (1.9 + gamma))

    r = np.exp(-((frequencies - fp) ** 2) / (2.0 * (sigma ** 2) * (fp ** 2)))
    pm = (
        alpha
        * (hs ** 2)
        * (fp ** 4)
        * (frequencies ** -5)
        * np.exp(-1.25 * ((fp / frequencies) ** 4))
    )
    return pm * (gamma ** r)


def morison_inline_force_per_meter(
    diameter: float,
    u_vel: float,
    du_dt: float,
    cd: float = 1.05,
    cm: float = 2.0,
) -> dict:
    """
    Calculate inline hydrodynamic drag and inertia forces (kN/m) on a
    vertical cylindrical member (e.g., offshore wind monopile or riser).
    """
    area = np.pi * (diameter ** 2) / 4.0
    drag_force = 0.5 * RHO * cd * diameter * abs(u_vel) * u_vel
    inertia_force = RHO * cm * area * du_dt
    return {
        "drag_kN_m": round(drag_force / 1000.0, 2),
        "inertia_kN_m": round(inertia_force / 1000.0, 2),
        "total_kN_m": round((drag_force + inertia_force) / 1000.0, 2),
    }


if __name__ == "__main__":
    freqs = np.linspace(0.04, 0.5, 500)
    s_f = jonswap_spectrum(freqs, hs=4.2, tp=11.0)
    m0 = np.trapezoid(s_f, freqs)
    hs_recovered = 4.0 * np.sqrt(m0)

    loads = morison_inline_force_per_meter(diameter=6.5, u_vel=2.4, du_dt=1.35)

    print("=== JONSWAP Spectrum & Monopile Wave Load Analysis ===")
    print(f"Peak Spectral Density: {s_f.max():.2f} m^2/Hz")
    print(f"Recovered Hs (4*sqrt(m0)): {hs_recovered:.2f} m (Input: 4.20 m)")
    print(
        f"Monopile Loads (D=6.5m): Drag = {loads['drag_kN_m']} kN/m | "
        f"Inertia = {loads['inertia_kN_m']} kN/m | Total = {loads['total_kN_m']} kN/m"
    )
