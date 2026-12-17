# Global Radiotherapy Equipment & Medical Physics Workforce Planner

[![CI](https://github.com/thanhtaiphys/rt-workforce-planner/actions/workflows/ci.yml/badge.svg)](https://github.com/thanhtaiphys/rt-workforce-planner/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Live App](https://img.shields.io/badge/Live%20Web%20App-thanhtaiduong.com-0f766e)](https://thanhtaiduong.com/rt-workforce-planner/)

An open-source, zero-dependency, browser-based deterministic planning suite for **national/regional radiotherapy equipment (LINAC) and medical physics workforce modeling (2025–2045)**, **sensitivity tornado analysis**, **IPEM 2017 hospital-level staffing**, and **Vietnam's audited 2025 regional medical physics workforce atlas**.

## Live Web Application

- **Interactive Calculator (GitHub Pages):** [https://thanhtaiduong.com/rt-workforce-planner/](https://thanhtaiduong.com/rt-workforce-planner/)
- **Zero-install local use:** Open [`index.html`](index.html) directly in any modern desktop or mobile browser (no build step, no external CDN trackers, full Dark Mode and Print/PDF support).

---

## Core Modules

1. **National / Regional Capacity Planner (2025–2045)**
   - Pre-loaded with Vietnam's audited 2025 baseline (`82` installed LINACs across `57` radiotherapy centers, `227` listed medical physicists across `65` harmonized institutions, IARC GLOBOCAN 2024 demographic incidence projections), plus illustrative UMIC, LMIC, low-resource, and fully custom country/province inputs.
   - Real-time operational sliders for radiotherapy utilization rate (`15%–70%`), fractions per course (`10–35`), daily operating hours (`8–20 h`), machine downtime (`0%–40%`), patients per medical physicist (`150–500`), supply growth-rate multiples (`0.5×–3.0×`), and 2030 policy targets (per 1M population).
   - Interactive SVG coverage gauges, shaded capacity-deficit trajectory plots, equipment-coupled **IPEM 2017 fleet WTE band**, live **2045 sensitivity tornado chart**, year-by-year projection table, and one-click CSV export.
2. **Hospital / Department Staffing Calculator (IPEM 2017 & Statutory Floor)**
   - Computes recommended clinical medical physicist (MP) WTE (with the IPEM `≥ 2.0 WTE` departmental minimum floor) and physics technologist/dosimetrist WTE from LINAC count, CT simulators, annual courses, complex IMRT/VMAT share, and brachytherapy units.
   - Includes a live patient-per-LINAC throughput stress meter, horizontal staffing benchmark chart, Vietnam Decree 332 statutory floor check, and automated operational risk flags (`< 3` MP small-team vulnerability, `> 450` patients/LINAC/year multi-shift overload).
3. **Vietnam 2025 Regional Workforce Atlas**
   - Interactive five-region comparison (Hanoi, Ho Chi Minh City, North excl. Hanoi, Central, South excl. HCMC) for 2018 vs. 2025 LINACs (`48 → 82`), listed medical physicists (`149 → 227`), and 2025 postgraduate attainment (`45.4%`, `103/227`; metro vs. provincial divide).
   - Institutional listing depth breakdown (`65` institutions; `63.1%` listing only `1–2` MPs).

---

## Mathematical Basis

Full deterministic equations, conservation checks, and literature references are documented in [`docs/MODEL_EQUATIONS_AND_AUDIT.md`](docs/MODEL_EQUATIONS_AND_AUDIT.md). Key core relations:

- **Annual LINAC fraction capacity:** $F_{\text{LINAC}} = 8{,}000 \times (h / 8) \times (1 - d)$ (Atun et al., *Lancet Oncol* 2015).
- **LINAC requirement:** $L^{\text{req}}_y = \max\!\left(1,\, \operatorname{rhu}((P_y \cdot f_{\text{course}}) / F_{\text{LINAC}})\right)$, where $P_y = \operatorname{rhu}(I_y \cdot u)$.
- **IPEM 2017 hospital MP WTE:** $\text{MP}_{\text{IPEM}} = \max\!\left(2.0,\, 1.0\,L + 0.1\,P_{\text{simple}}/100 + 0.2\,P_{\text{complex}}/100 + 0.5\,B\right)$.

---

## Verification & Local Testing

This repository includes an automated Python verification suite (`tests/test_workforce_model.py`) that validates every deterministic projection (2025–2045), Tornado sensitivity bound, IPEM 2017 / Decree 332 hospital calculation, regional dataset conservation sum, WCAG ARIA accessibility roles, Schema.org JSON-LD metadata, and `CITATION.cff` integrity.

```bash
pip install pytest ruff
ruff check tests
pytest -W error -v
```

---

## Repository Structure

```text
rt-workforce-planner/
├── index.html                          # Self-contained interactive web app (v2.0.1)
├── docs/
│   └── MODEL_EQUATIONS_AND_AUDIT.md    # Deterministic equations, conservation checks & audit log
├── tests/
│   └── test_workforce_model.py         # Analytical, dataset, SEO, & WCAG ARIA verification suite
├── .github/workflows/ci.yml            # Automated Ruff + Pytest CI (Python 3.10–3.13)
├── CITATION.cff                        # Machine-readable software citation metadata (CFF 1.2.0)
├── LICENSE                             # MIT License
├── .nojekyll                           # GitHub Pages static publishing marker
└── README.md
```

---

## Companion Scientific Manuscript

Companion open-source software to:

> *Radiotherapy equipment and medical physics workforce in Vietnam: modeled needs to 2045, policy targets, and institutional distribution* (submitted to *Journal of Applied Clinical Medical Physics*).

## Citation

If you use this software in health-system planning, workforce modeling, or academic publications, please cite it using [`CITATION.cff`](CITATION.cff) or:

```bibtex
@software{duong2026_rt_workforce_planner,
  author  = {Duong, Thanh-Tai},
  title   = {{Global Radiotherapy Equipment \& Medical Physics Workforce Planner}},
  version = {2.0.1},
  year    = {2026},
  url     = {https://thanhtaiduong.com/rt-workforce-planner/},
  note    = {GitHub repository: https://github.com/thanhtaiphys/rt-workforce-planner}
}
```

## Disclaimer

Outputs are deterministic planning calculations under explicit user-selected assumptions, not probabilistic forecasts or clinical prescriptions.

## License

Released under the [MIT License](LICENSE). Copyright © 2026 Thanh Tai Duong.

<!-- canonical-academic-profile-start -->
---

### Author & Canonical Academic Reference

Interactive Global Radiotherapy Equipment & Medical Physics Workforce Planner developed by **Thanh-Tai Duong, Ph.D.**

- **Author:** Thanh-Tai Duong, Ph.D. (Thanh Tai Duong · TS. Dương Thanh Tài)
- **Official Website:** [https://thanhtaiduong.com/](https://thanhtaiduong.com/)
- **Publications (69 Records):** [https://thanhtaiduong.com/publications/](https://thanhtaiduong.com/publications/)
- **ORCID:** [0000-0001-7276-8105](https://orcid.org/0000-0001-7276-8105) · **Google Scholar:** [Profile](https://scholar.google.com/citations?hl=en&user=D_fwrx4AAAAJ) · **Web of Science:** [U-9445-2018](https://www.webofscience.com/wos/author/record/U-9445-2018)
<!-- canonical-academic-profile-end -->
