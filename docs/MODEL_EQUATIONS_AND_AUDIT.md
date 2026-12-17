# Deterministic Model Equations & Verification Audit (`rt-workforce-planner` v2.0.1)

This document records the exact mathematical equations implemented in `index.html`, their literature basis, internal consistency checks on the audited Vietnam 2025 regional dataset, and the zero-alteration software modernization audit.

---

## 1. National / Regional Capacity Model (2025–2045)

All discrete rounding uses round-half-up for non-negative values:

$$\operatorname{rhu}(x) = \lfloor x + 0.5 \rfloor$$

### 1.1 Cancer Incidence and Radiotherapy Demand

For evaluation years $y \in \{2025, 2030, 2035, 2040, 2045\}$ with $\Delta t = y - 2025$:

- **Vietnam Base Case (`useExactVietnamInc = true`):** Uses IARC GLOBOCAN 2024 (*Cancer Tomorrow*, demographic change only):
  $$I_{2025}=182{,}485,\quad I_{2030}=207{,}418,\quad I_{2035}=231{,}385,\quad I_{2040}=253{,}054,\quad I_{2045}=271{,}399$$
- **Other Presets / Custom Countries:** Compound annual growth rate $g$:
  $$I_y = \operatorname{rhu}\!\left(I_{2025}(1 + g)^{\Delta t}\right)$$
- **Modeled Radiotherapy Patients:** Given RT utilization fraction $u \in [0.15, 0.70]$:
  $$P_y = \operatorname{rhu}(I_y \cdot u)$$

### 1.2 Linear Accelerator (LINAC) Throughput & Requirement

Following the Atun et al. (*Lancet Oncol* 2015) standard of $8{,}000$ fractions/year on an $8\text{-hour}$ clinical day, scaled by daily operating hours $h \in [8, 20]$ and fractional machine downtime $d \in [0, 0.40]$:

$$F_{\text{LINAC}} = 8{,}000 \cdot \left(\frac{h}{8}\right) \cdot (1 - d), \qquad C_{\text{LINAC}} = \frac{F_{\text{LINAC}}}{f_{\text{course}}}$$

where $f_{\text{course}} \in [10, 35]$ is fractions per course (base case: $25\text{ fx} \implies C_{\text{LINAC}} = 320\text{ courses/LINAC/year}$ at $8\text{ h/day}$, $0\%$ downtime).

$$L^{\text{req}}_y = \max\!\left(1,\; \operatorname{rhu}\!\left(\frac{P_y \cdot f_{\text{course}}}{F_{\text{LINAC}}}\right)\right)$$

### 1.3 Medical Physicist Requirement, Supply & IPEM 2017 Fleet Band

- **Patient-based RT-only MP requirement** (given $p_{\text{MP}} \in [150, 500]$ patients/MP/year; base case $200$):
  $$M^{\text{req}}_y = \max\!\left(1,\; \operatorname{rhu}\!\left(\frac{P_y}{p_{\text{MP}}}\right)\right)$$
- **Linear supply trajectories** with historical slopes $s_L, s_M$ and growth multiple $m \in [0.5, 3.0]$:
  $$L^{\text{sup}}_y = \operatorname{rhu}(L_{2025} + s_L \cdot m \cdot \Delta t), \qquad M^{\text{sup}}_y = \operatorname{rhu}(M_{2025} + s_M \cdot m \cdot \Delta t)$$
- **Equipment-coupled IPEM 2017 fleet WTE band** (coupled to treatable fleet courses $C^{\text{fleet}}_y = \min(P_y, L^{\text{sup}}_y \cdot C_{\text{LINAC}})$):
  $$\text{IPEM}_{\text{lo},y} = \operatorname{rhu}\!\left(1.0 \cdot L^{\text{sup}}_y + 0.1 \cdot \frac{C^{\text{fleet}}_y}{100}\right), \qquad \text{IPEM}_{\text{hi},y} = \operatorname{rhu}\!\left(1.0 \cdot L^{\text{sup}}_y + 0.2 \cdot \frac{C^{\text{fleet}}_y}{100}\right)$$
- **Coverage percentages:**
  $$\text{Cov}_{L,y} = \operatorname{rhu}\!\left(100 \cdot \frac{L^{\text{sup}}_y}{L^{\text{req}}_y}\right), \qquad \text{Cov}_{M,y} = \operatorname{rhu}\!\left(100 \cdot \frac{M^{\text{sup}}_y}{M^{\text{req}}_y}\right)$$

---

## 2. Hospital / Department Staffing Calculator (IPEM 2017 & Decree 332)

For a radiotherapy department with $L \ge 1$ multi-mode LINACs, $S \ge 0$ CT simulators, $P \ge 0$ annual RT courses, IMRT/VMAT complexity share $\phi \in [0, 1]$, $B \ge 0$ brachytherapy units, and unsealed nuclear medicine service indicator $\mathbb{I}_{\text{NM}} \in \{0, 1\}$:

$$P_{\text{simple}} = P(1 - \phi), \qquad P_{\text{complex}} = P\phi$$

- **Recommended Medical Physicist WTE (IPEM 2017, with $\ge 2.0$ WTE departmental floor):**
  $$\text{MP}_{\text{IPEM}} = \max\!\left(2.0,\; 1.0\,L + 0.1\,\frac{P_{\text{simple}}}{100} + 0.2\,\frac{P_{\text{complex}}}{100} + 0.5\,B\right)$$
- **Recommended Physics Technologist / Dosimetrist WTE:**
  $$\text{Tech}_{\text{IPEM}} = 0.5\,L + 1.0\,S + 0.1\,\frac{P_{\text{simple}}}{100} + 0.2\,\frac{P_{\text{complex}}}{100}$$
- **Vietnam Decree 332 Statutory Floor (2031 transition):**
  $$M_{\text{law}} = L + \mathbb{I}(B > 0) + \mathbb{I}_{\text{NM}}$$

---

## 3. Audited Vietnam 2025 Regional Workforce Conservation Check

The five-region dataset embedded in `index.html` satisfies exact national conservation across all dimensions (verified automatically in `tests/test_workforce_model.py`):

| Metric | Regional Sum | National Total | Verified |
| --- | --- | --- | --- |
| Installed LINACs (2018) | $16 + 19 + 4 + 6 + 3 = 48$ | `48` | Exact |
| Installed LINACs (2025) | $24 + 26 + 13 + 15 + 4 = 82$ | `82` | Exact |
| Listed MPs (2018) | $49 + 53 + 14 + 14 + 19 = 149$ | `149` | Exact |
| Listed MPs (2025) | $55 + 69 + 35 + 41 + 27 = 227$ | `227` | Exact |
| Master's / PhD Holders (2025) | $35 + 38 + 14 + 5 + 11 = 103$ ($45.37\% \to 45.4\%$) | `103/227 (45.4%)` | Exact |
| Harmonized Institutions (Depth Bins) | $12 + 29 + 8 + 12 + 4 = 65$ | `65` | Exact |
| Listed MPs (Depth Bins) | $12 + 58 + 27 + 70 + 60 = 227$ | `227` | Exact |
| Small-Team Institutions (1–2 MPs) | $(12 + 29)/65 = 41/65 = 63.08\% \to 63.1\%$ | `63.1%` | Exact |
| Metro Concentration (Hanoi + HCMC) | LINACs: $50/82 = 61.0\%$; MPs: $124/227 = 54.6\% \to 55\%$ | `61% / 55%` | Exact |

---

## 4. Zero-Alteration Software Modernization Log (v2.0 → v2.0.1)

- **Mathematical outputs preserved 100% unchanged:** Zero changes to `VN_INC`, `presets`, `REG_DATA`, `bins`, `calcNat()`, `drawTornado()`, or `calcHosp()` equations.
- **Resource cleanup fix:** Added `URL.revokeObjectURL(url)` in `exportCSV()` to prevent blob URL leaks on repeated exports.
- **Mobile responsive CSS Grid fix:** Added `min-width: 0` on CSS Grid children (`.grid-main > div`, `.charts-grid > div`, `.kpi-grid > div`, `.gauge-row > div`, `.two-col > div`), `max-width: 100%; height: auto;` on SVGs, `overflow-x: auto` around the hospital IPEM breakdown table, and mobile padding adjustments, eliminating a `168 px` horizontal overflow on `390×844` mobile viewports across all three tabs while preserving desktop layout unchanged.
- **Accessibility (WCAG 2.1 AA) & Semantic HTML:** Added `<main>` landmark, `role="tablist"` / `role="tab"` / `role="tabpanel"` with dynamic `aria-selected`, `aria-pressed` on the Dark Mode toggle, `type="button"` on all non-submit buttons, `:focus-visible` keyboard focus outlines, `aria-label` on `#regMetric`, and `role="img"` + `aria-label` on all 9 inline SVGs.
- **SEO & Academic Discoverability:** Added canonical URL (`https://thanhtaiduong.com/rt-workforce-planner/`), meta description, OpenGraph/Twitter metadata, valid Schema.org JSON-LD (`WebApplication` + `Person`), `CITATION.cff` (CFF 1.2.0), automated `pytest` verification suite, and GitHub Actions CI.

---

## 5. Key Literature References

The deterministic assumptions and benchmarks follow the sources cited in the application footer (`index.html`):

1. **IARC GLOBOCAN 2024 (*Cancer Tomorrow*):** Demographic cancer incidence projections (2025–2045).
2. **Atun et al.** (*Lancet Oncology*, 2015): Global radiotherapy utilization and LINAC throughput benchmarks (`8,000` fractions/LINAC/year on an 8-hour day).
3. **IPEM Policy Statement (2017):** Recommendations for the provision of a medical physics service to radiotherapy (equipment + workload WTE and `≥ 2.0 WTE` departmental minimum floor).
4. **Battista et al.** (*Journal of Applied Clinical Medical Physics*, 2012): Patient-based medical physics staffing benchmark (Ontario experience).
5. **Zhu et al.** (*The Lancet Global Health*, 2024): Global radiotherapy demand and workforce modeling benchmarks.
6. **Nguyen et al.** (*JCO Global Oncology*, 2025): Vietnam radiotherapy equipment baseline context.
