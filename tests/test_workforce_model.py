"""Deterministic mathematical, dataset, accessibility, and metadata tests for rt-workforce-planner."""

from __future__ import annotations

import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX_HTML = ROOT / "index.html"
CITATION_CFF = ROOT / "CITATION.cff"
LICENSE_FILE = ROOT / "LICENSE"


def rhu(x: float) -> int:
    """Round half up, matching JavaScript Math.floor(x + 0.5) for non-negative values."""
    return math.floor(x + 0.5)


def compute_national_rows(
    *,
    vn_inc: dict[int, int] | None = None,
    inc2025: float = 182485,
    inc_growth_pct: float = 2.01,
    linac_now: float = 82,
    mp_now: float = 227,
    linac_slope: float = 4.61,
    mp_slope: float = 9.19,
    util_pct: float = 50,
    fx_course: float = 25,
    op_hours: float = 8,
    down_pct: float = 0,
    pts_per_mp: float = 200,
    growth_mult: float = 1.0,
) -> list[dict[str, int]]:
    """Reference Python implementation of calcNat() in index.html."""
    util = util_pct / 100.0
    down = down_pct / 100.0
    inc_growth = inc_growth_pct / 100.0
    fx_per_linac = 8000.0 * (op_hours / 8.0) * (1.0 - down)
    courses_per_linac = fx_per_linac / fx_course

    rows: list[dict[str, int]] = []
    for yr in (2025, 2030, 2035, 2040, 2045):
        dt = yr - 2025
        inc = vn_inc[yr] if vn_inc is not None else rhu(inc2025 * ((1.0 + inc_growth) ** dt))
        pts = rhu(inc * util)
        req_l = max(1, rhu((pts * fx_course) / fx_per_linac))
        req_m = max(1, rhu(pts / pts_per_mp))
        sup_l_1x = rhu(linac_now + linac_slope * dt)
        sup_l = rhu(linac_now + linac_slope * growth_mult * dt)
        sup_m = rhu(mp_now + mp_slope * growth_mult * dt)
        cov_l = rhu((sup_l / req_l) * 100.0)
        cov_m = rhu((sup_m / req_m) * 100.0)
        fleet_courses = min(pts, sup_l * courses_per_linac)
        ipem_lo = rhu(sup_l * 1.0 + (fleet_courses / 100.0) * 0.1)
        ipem_hi = rhu(sup_l * 1.0 + (fleet_courses / 100.0) * 0.2)
        rows.append(
            {
                "yr": yr,
                "inc": inc,
                "pts": pts,
                "reqL": req_l,
                "supL": sup_l,
                "supL_1x": sup_l_1x,
                "covL": cov_l,
                "reqM": req_m,
                "ipemLo": ipem_lo,
                "ipemHi": ipem_hi,
                "supM": sup_m,
                "covM": cov_m,
            }
        )
    return rows


def compute_hospital_staffing(
    *,
    linacs: int = 2,
    simulators: int = 1,
    patients: int = 800,
    imrt_pct: float = 60.0,
    brachy: int = 0,
    nm: int = 0,
) -> dict[str, float]:
    """Reference Python implementation of calcHosp() in index.html."""
    imrt_share = imrt_pct / 100.0
    simple_pts = patients * (1.0 - imrt_share)
    complex_pts = patients * imrt_share
    mp_equip = linacs * 1.0
    mp_simple = (simple_pts / 100.0) * 0.1
    mp_complex = (complex_pts / 100.0) * 0.2
    mp_brachy = brachy * 0.5
    mp_rec = max(2.0, mp_equip + mp_simple + mp_complex + mp_brachy)
    tech_rec = (
        linacs * 0.5
        + simulators * 1.0
        + (simple_pts / 100.0) * 0.1
        + (complex_pts / 100.0) * 0.2
    )
    pts_per_l = patients / linacs
    law_min = linacs + (1 if brachy > 0 else 0) + (1 if nm > 0 else 0)
    return {
        "mpRec": mp_rec,
        "techRec": tech_rec,
        "ptsPerL": pts_per_l,
        "lawMin": float(law_min),
    }


def _extract_vn_inc(html: str) -> dict[int, int]:
    match = re.search(r"const\s+VN_INC\s*=\s*\{([^}]+)\}", html)
    assert match is not None, "VN_INC constant not found in index.html"
    pairs = re.findall(r"(\d{4})\s*:\s*(\d+)", match.group(1))
    return {int(k): int(v) for k, v in pairs}


def test_vietnam_base_case_2025_to_2045_exact() -> None:
    """Verify exact Vietnam GLOBOCAN 2024 deterministic trajectory (2025-2045)."""
    html = INDEX_HTML.read_text(encoding="utf-8")
    vn_inc = _extract_vn_inc(html)
    assert vn_inc == {
        2025: 182485,
        2030: 207418,
        2035: 231385,
        2040: 253054,
        2045: 271399,
    }

    rows = compute_national_rows(vn_inc=vn_inc)
    r25, r30, r35, r40, r45 = rows

    # Audited 2025 baseline checks
    assert r25["pts"] == 91243
    assert r25["reqL"] == 285
    assert r25["supL"] == 82
    assert r25["covL"] == 29
    assert r25["reqM"] == 456
    assert r25["supM"] == 227
    assert r25["covM"] == 50
    assert r25["ipemLo"] == 108
    assert r25["ipemHi"] == 134

    # Monotonic demand growth across 2025 -> 2045
    assert [r["reqL"] for r in (r25, r30, r35, r40, r45)] == [285, 324, 362, 395, 424]
    assert [r["reqM"] for r in (r25, r30, r35, r40, r45)] == [456, 519, 578, 633, 679]

    # 2045 base-case checks (1x historical trend)
    assert r45["pts"] == 135700
    assert r45["reqL"] == 424
    assert r45["supL"] == 174
    assert r45["covL"] == 41
    assert r45["supM"] == 411
    assert r45["covM"] == 61
    assert r45["ipemLo"] == 230
    assert r45["ipemHi"] == 285


def test_tornado_sensitivity_bounds_and_order() -> None:
    """Verify 2045 LINAC sensitivity tornado ranges and descending span order."""
    inc45 = 271399

    def calc_l(u: float, fx: float, h: float, d: float) -> int:
        return max(1, rhu((rhu(inc45 * u) * fx) / (8000.0 * (h / 8.0) * (1.0 - d))))

    base = calc_l(0.50, 25, 8, 0.0)
    assert base == 424

    items = [
        ("util", calc_l(0.25, 25, 8, 0.0), calc_l(0.64, 25, 8, 0.0)),
        ("hours", calc_l(0.50, 25, 16, 0.0), calc_l(0.50, 25, 8, 0.0)),
        ("fx", calc_l(0.50, 15, 8, 0.0), calc_l(0.50, 30, 8, 0.0)),
        ("down", calc_l(0.50, 25, 8, 0.0), calc_l(0.50, 25, 8, 0.25)),
    ]
    spans = {name: hi - lo for name, lo, hi in items}
    assert items[0] == ("util", 212, 543)
    assert items[1] == ("hours", 212, 424)
    assert items[2] == ("fx", 254, 509)
    assert items[3] == ("down", 424, 565)
    # RT utilization (span 331) is the largest sensitivity lever under base-case parameters
    ranked = sorted(spans.items(), key=lambda kv: kv[1], reverse=True)
    assert [k for k, _ in ranked] == ["util", "fx", "hours", "down"]


def test_hospital_ipem_2017_and_decree_332() -> None:
    """Verify IPEM 2017 hospital staffing equations, floor logic, and Decree 332."""
    default = compute_hospital_staffing()
    assert math.isclose(default["mpRec"], 3.28, rel_tol=0.0, abs_tol=1e-12)
    assert math.isclose(default["techRec"], 3.28, rel_tol=0.0, abs_tol=1e-12)
    assert math.isclose(default["ptsPerL"], 400.0, rel_tol=0.0, abs_tol=1e-12)
    assert default["lawMin"] == 2.0

    # Small single-LINAC department must still enforce IPEM >= 2.0 WTE floor
    small = compute_hospital_staffing(linacs=1, simulators=1, patients=200, imrt_pct=0, brachy=0, nm=0)
    assert math.isclose(small["mpRec"], 2.0, rel_tol=0.0, abs_tol=1e-12)
    assert small["lawMin"] == 1.0

    # Complex center with brachytherapy + unsealed nuclear medicine service
    tertiary = compute_hospital_staffing(linacs=4, simulators=2, patients=2000, imrt_pct=80, brachy=2, nm=1)
    assert math.isclose(tertiary["mpRec"], 8.6, rel_tol=0.0, abs_tol=1e-12)
    assert math.isclose(tertiary["techRec"], 7.6, rel_tol=0.0, abs_tol=1e-12)
    assert tertiary["lawMin"] == 6.0


def test_vietnam_2025_regional_atlas_conservation() -> None:
    """Verify audited regional counts and institutional depth bins conserve exact totals."""
    html = INDEX_HTML.read_text(encoding="utf-8")

    reg_matches = re.findall(
        r'\{\s*r:\s*"([^"]+)",\s*l18:\s*(\d+),\s*l25:\s*(\d+),\s*m18:\s*(\d+),\s*m25:\s*(\d+),\s*grad:\s*([\d.]+),\s*gn:\s*"(\d+)/(\d+)"\s*\}',
        html,
    )
    assert len(reg_matches) == 5
    assert sum(int(m[1]) for m in reg_matches) == 48
    assert sum(int(m[2]) for m in reg_matches) == 82
    assert sum(int(m[3]) for m in reg_matches) == 149
    assert sum(int(m[4]) for m in reg_matches) == 227

    grad_num = sum(int(m[6]) for m in reg_matches)
    grad_den = sum(int(m[7]) for m in reg_matches)
    assert grad_num == 103
    assert grad_den == 227
    assert round((grad_num / grad_den) * 100, 1) == 45.4

    # Verify each region's postgraduate percentage matches numerator / denominator
    for region, _, _, _, m25, grad_pct, gn_num, gn_den in reg_matches:
        assert int(m25) == int(gn_den), f"Mismatch in {region} denominator"
        assert round((int(gn_num) / int(gn_den)) * 100, 1) == float(grad_pct)

    # Verify institutional depth bins sum to 65 institutions and 227 MPs
    bin_matches = re.findall(
        r'\{\s*lbl:\s*"([^"]+)",\s*inst:\s*([\d.]+),\s*mp:\s*([\d.]+),\s*ni:\s*(\d+),\s*nm:\s*(\d+)\s*\}',
        html,
    )
    assert len(bin_matches) == 5
    assert sum(int(b[3]) for b in bin_matches) == 65
    assert sum(int(b[4]) for b in bin_matches) == 227
    small_team_inst = int(bin_matches[0][3]) + int(bin_matches[1][3])
    assert small_team_inst == 41
    assert round((small_team_inst / 65) * 100, 1) == 63.1


def test_html_seo_accessibility_security_and_cleanup() -> None:
    """Verify canonical SEO, valid JSON-LD, WCAG ARIA roles, zero trackers, and blob cleanup."""
    html = INDEX_HTML.read_text(encoding="utf-8")

    # Canonical & meta description
    assert '<link rel="canonical" href="https://thanhtaiduong.com/rt-workforce-planner/">' in html
    assert '<meta name="description"' in html
    assert 'property="og:url" content="https://thanhtaiduong.com/rt-workforce-planner/"' in html

    # Valid Schema.org JSON-LD
    ld_match = re.search(
        r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>',
        html,
        flags=re.DOTALL,
    )
    assert ld_match is not None, "JSON-LD script block missing"
    ld = json.loads(ld_match.group(1))
    assert ld["@type"] == "WebApplication"
    assert ld["url"] == "https://thanhtaiduong.com/rt-workforce-planner/"
    assert ld["author"]["url"] == "https://thanhtaiduong.com/"
    assert "https://orcid.org/0000-0001-7276-8105" in ld["author"]["sameAs"]

    # Semantic landmarks & WCAG tablist/tabpanel roles
    assert '<main class="container">' in html
    assert 'role="tablist"' in html
    assert html.count('role="tab"') == 3
    assert html.count('role="tabpanel"') == 3
    assert 'aria-pressed="false"' in html
    assert 'aria-label="Select regional workforce metric"' in html

    # Every SVG must carry role="img" and aria-label
    svg_tags = re.findall(r"<svg\b[^>]*>", html)
    assert len(svg_tags) == 9
    for tag in svg_tags:
        assert 'role="img"' in tag, f"Missing role=img in {tag}"
        assert 'aria-label="' in tag, f"Missing aria-label in {tag}"

    # Zero external script/CDN dependencies and zero local path leaks
    assert not re.search(r"<script\b[^>]*\bsrc=", html, flags=re.IGNORECASE)
    assert "C:\\Users\\" not in html and "G:\\" not in html
    assert "URL.revokeObjectURL" in html


def test_open_science_metadata_files_present() -> None:
    """Verify MIT LICENSE and CFF 1.2.0 CITATION.cff integrity."""
    lic = LICENSE_FILE.read_text(encoding="utf-8")
    assert "MIT License" in lic
    assert "Thanh Tai Duong" in lic

    cff = CITATION_CFF.read_text(encoding="utf-8")
    assert "cff-version: 1.2.0" in cff
    assert "orcid: \"https://orcid.org/0000-0001-7276-8105\"" in cff
    assert "https://thanhtaiduong.com/rt-workforce-planner/" in cff
    assert "license: MIT" in cff
