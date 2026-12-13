# Global Radiotherapy Equipment & Medical Physics Workforce Planner

An open-source, interactive deterministic planning tool for national/regional radiotherapy capacity modeling (2025–2045) and hospital-level medical physics staffing under the **IPEM 2017** framework.

## Live Web App
- **Interactive Calculator:** `https://thanhtaiduong.com/rt-workforce-planner/`

## Features
1. **National / Regional Planner (2025–2045):**
   - Pre-loaded with Vietnam's audited 2025 baseline (`N = 227` medical physicists, `82` installed LINACs, GLOBOCAN 2024 cancer incidence projections) plus illustrative LMIC/UMIC presets and full custom-country inputs.
   - Real-time sensitivity controls for radiotherapy utilization rate (`15%–70%`), fractions per course (`10–35`), daily operating hours (`8–20 h`), machine downtime (`0%–40%`), patients per medical physicist (`150–500`), supply growth-rate multiples, and 2030 policy targets.
   - Live SVG trajectory charts, year-by-year projection table (2025–2045), equipment-coupled IPEM 2017 WTE comparison, CSV export, and print/PDF report.
2. **Hospital / Department Staffing Calculator (IPEM 2017):**
   - Computes recommended clinical scientist (MP) WTE and physics technologist/dosimetrist WTE based on LINAC count, annual courses, IMRT/VMAT complexity share, CT simulators, and brachytherapy units.
   - Automated operational risk flags for small-team vulnerability (`< 3` MPs), high-throughput multi-shift load (`> 450` patients/LINAC/year), and statutory staffing floors.

## Companion Scientific Manuscript
Companion open-source tool to:
> *Radiotherapy equipment and medical physics workforce in Vietnam: modeled needs to 2045, policy targets, and institutional distribution* (submitted to *Journal of Applied Clinical Medical Physics*).

## Disclaimer
Outputs are deterministic planning calculations under user-selected assumptions, not probabilistic forecasts.

## Author & License
Created by **Thanh Tai Duong**. Released under the [MIT License](LICENSE).

<!-- canonical-academic-profile-start -->
---

### Author & Canonical Academic Reference

Interactive Global Radiotherapy Equipment & Medical Physics Workforce Planner developed by **Thanh-Tai Duong, Ph.D.**

- **Author:** Thanh-Tai Duong, Ph.D. (Thanh Tai Duong · TS. Dương Thanh Tài)
- **Official Website:** [https://thanhtaiduong.com/](https://thanhtaiduong.com/)
- **Publications (69 Records):** [https://thanhtaiduong.com/publications/](https://thanhtaiduong.com/publications/)
- **ORCID:** [0000-0001-7276-8105](https://orcid.org/0000-0001-7276-8105) · **Google Scholar:** [Profile](https://scholar.google.com/citations?hl=en&user=D_fwrx4AAAAJ) · **Web of Science:** [U-9445-2018](https://www.webofscience.com/wos/author/record/U-9445-2018)
<!-- canonical-academic-profile-end -->
