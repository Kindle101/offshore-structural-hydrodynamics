# Offshore Structural Hydrodynamics & Spectral Wave Analysis

Python engineering toolkit for **spectral wave energy modelling** and **hydrodynamic structural load analysis** on offshore wind monopiles, jackets, and subsea risers.

---

### 1. Modules & Physics Implemented

#### `jonswap_morison_loads.py`
* **JONSWAP Wave Energy Spectrum (S(f)):** Models fetch-limited developing sea states (representative of North Sea and Celtic Sea conditions) and verifies zero-th spectral moment energy conservation (\(H_s = 4\sqrt{m_0}\)).
* **Morison's Equation Inline Wave Loads:** Computes depth-specific **hydrodynamic drag** (\(F_D = \frac{1}{2}\rho C_D D \vert{}u\vert{} u\)) and **inertia forces** (\(F_I = \rho C_M \frac{\pi D^2}{4} \frac{du}{dt}\)) in kN/m for slender cylindrical offshore structures.

---

### 2. Sample Output (`H_s = 4.2 m`, `T_p = 11.0 s`, `D = 6.5 m` Monopile)

```text
=== JONSWAP Spectrum & Monopile Wave Load Analysis ===
Peak Spectral Density: 13.79 m^2/Hz
Recovered Hs (4*sqrt(m0)): 4.19 m (Input: 4.20 m)
Monopile Loads (D=6.5m): Drag = 19.70 kN/m | Inertia = 91.84 kN/m | Total = 111.54 kN/m
```

---

### 3. Quick Start

```bash
pip install numpy
python jonswap_morison_loads.py
```

---

### 4. Planned Extensions
* **Linear (Airy) & Stokes 2nd-Order Wave Kinematics:** Depth-integrated total base shear and overturning mudline bending moment calculations.
* **Physics-Informed ML Surrogate:** Fast neural-network approximation of extreme 100-year return-period wave loads for fatigue and ULS screening.
