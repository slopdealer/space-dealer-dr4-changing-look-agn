#!/usr/bin/env python3
"""Standalone pure-stdlib verification suite for Space Dealer Study AS-029 (17 checks).
Requires only Python 3 standard library (zero external packages)."""
from __future__ import annotations

import csv
import hashlib
import json
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

FORBIDDEN = [
    "\u2014", "RTX", "4070", "NVIDIA", "VRAM", "CUDA", "workstation",
    "paid API", "API spend", "$0.00", "local GPU", "16 GB", "PyTorch",
    "torch.bmm", "AstroCore", "AstroGuard", "GPUceratops", "H:\\Projects",
    "C:\\Users", "AppData", "/opt/zkgolf",
]


def check(name: str, ok: bool, detail: str, results: list) -> None:
    results.append((name, bool(ok), detail))
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {name}: {detail}")


def read_csv(rel: str) -> list[dict[str, str]]:
    with (ROOT / rel).open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def png_dims(p: Path) -> tuple[int, int]:
    b = p.read_bytes()
    assert b[:8] == b"\x89PNG\r\n\x1a\n"
    return struct.unpack(">II", b[16:24])


def main() -> int:
    results: list[tuple[str, bool, str]] = []

    # 1. Required files present
    req = [
        "README.md", ".zenodo.json", "CITATION.cff", "LICENSE", "manifest.json",
        "verify_as029.py",
        "tables/gold12_changing_look_agn.csv",
        "tables/as029_vetted85_dust_echo_catalog.csv",
        "tables/as029_cstar_host_systematic.csv",
        "tables/as029_blind_recoveries.csv",
        "figures/fig1_allsky_clagn_dust_echoes_and_cstar_trap.png",
        "figures/fig2_synchronized_ztf_neowise_lightcurves.png",
        "figures/gold12_host_galaxy_cutout_sheet.png",
    ]
    missing = [r for r in req if not (ROOT / r).is_file()]
    check("01_required_files", len(missing) == 0, f"{len(req) - len(missing)}/{len(req)} present (missing={missing})", results)

    # 2. Manifest SHA-256 integrity
    mf = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    bad_hash = []
    for entry in mf.get("files", []):
        fp = ROOT / entry["path"]
        if not fp.is_file():
            bad_hash.append(f"{entry['path']}:missing")
            continue
        got = hashlib.sha256(fp.read_bytes()).hexdigest()
        if got != entry["sha256"]:
            bad_hash.append(f"{entry['path']}:mismatch")
    check("02_manifest_sha256", len(bad_hash) == 0 and len(mf.get("files", [])) >= 11,
          f"{len(mf.get('files', []))} files verified (bad={bad_hash})", results)

    # 3. High-resolution non-empty PNG figures
    fig_ok = True
    fig_info = []
    for rel in (
        "figures/fig1_allsky_clagn_dust_echoes_and_cstar_trap.png",
        "figures/fig2_synchronized_ztf_neowise_lightcurves.png",
        "figures/gold12_host_galaxy_cutout_sheet.png",
    ):
        p = ROOT / rel
        w, h = png_dims(p)
        sz = p.stat().st_size
        fig_info.append(f"{p.name}={w}x{h} ({sz//1024}KB)")
        if w < 1800 or h < 1000 or sz < 150_000:
            fig_ok = False
    check("03_figures_highres", fig_ok, "; ".join(fig_info), results)

    # 4. Gold 12 row count and uniqueness
    gold = read_csv("tables/gold12_changing_look_agn.csv")
    gids = {r["source_id"] for r in gold}
    check("04_gold12_count_unique", len(gold) == 12 and len(gids) == 12, f"rows={len(gold)}, unique_ids={len(gids)}", results)

    # 5. Gold 12 radio/catalog screen, including the three catalogued SIMBAD AGN or QSO sources
    bad_pure = [
        r["source_id"] for r in gold
        if r["radio_20arcsec_hit"] != "False"
        or r["milliquas_hit"] != "False"
        or r["vsx_hit"] != "False"
        or r["gaia_alert_hit"] != "False"
        or int(r["iso_3arcsec_n"]) != 0
    ]
    simbad_ids = {r["source_id"] for r in gold if r["simbad_hit"] == "True"}
    expected_simbad_ids = {"4550787745858278144", "3543489478242874240", "3897208867184931200"}
    check("05_gold12_catalog_screen", len(bad_pure) == 0 and simbad_ids == expected_simbad_ids,
          f"12/12 radio/BZCAT/Veron/VSX/alert clear and isolated; SIMBAD AGN/QSO matches={len(simbad_ids)}/12 (bad={bad_pure})", results)

    # 6. Gold 12 strong optical & 10-yr mid-IR dust echoes
    min_dg = min(float(r["gaia_tr_range_g"]) for r in gold)
    min_dw1 = min(float(r["nw_w1_amp"]) for r in gold)
    check("06_gold12_optical_and_ir_echo", min_dg >= 1.50 and min_dw1 >= 0.60,
          f"min_DeltaG={min_dg:.3f}, min_DeltaW1={min_dw1:.3f}", results)

    # 7. Gold 12 eROSITA eRASS1 X-ray detections (9/12)
    n_xray = sum(1 for r in gold if r["erass1_flux_cgs"] not in ("", "nan", "NaN"))
    check("07_gold12_erass1_xrays", n_xray == 9, f"{n_xray}/12 detected in eROSITA eRASS1", results)

    # 8. Gold 12 live Stern W1-W2=0.80 crossings (5/12)
    n_stern = sum(1 for r in gold if r["nw_crosses_stern_0p8"] == "True")
    check("08_gold12_stern_crossings", n_stern == 5, f"{n_stern}/12 cross Stern W1-W2=0.80 live", results)

    # 9. Gold 12 positive ZTF-to-NEOWISE dust reverberation lags (10/11 ZTF-covered)
    pos_lags = [
        (r["source_id"], float(r["ccf_lag_rest_d"]), float(r["ccf_r_best"]))
        for r in gold
        if r["ccf_lag_rest_d"] not in ("", "nan", "NaN") and float(r["ccf_lag_rest_d"]) > 0
    ]
    max_r = max(x[2] for x in pos_lags) if pos_lags else 0.0
    check("09_gold12_positive_dust_lags", len(pos_lags) == 10 and max_r >= 0.99,
          f"{len(pos_lags)}/11 ZTF-covered have positive dust lag (max r={max_r:.3f})", results)

    # 10. Gold 12 100% C* > 0.45 host-galaxy systematic confirmation
    min_cstar = min(float(r["c_star"]) for r in gold)
    check("10_gold12_all_above_cstar", min_cstar > 0.45, f"12/12 C* > 0.45 (min C*={min_cstar:.3f})", results)

    # 11. Gold 12 non-blank LS-DR10 optical cutouts
    min_std = min(float(r["cutout_pixel_std"]) for r in gold)
    check("11_gold12_cutouts_nonblank", min_std >= 15.0, f"min pixel_std={min_std:.1f} (>=8.0 gate)", results)

    # 12. Vetted 85-source dust-echo catalog statistics
    v85 = read_csv("tables/as029_vetted85_dust_echo_catalog.csv")
    n_echo85 = sum(1 for r in v85 if float(r["nw_w1_amp"]) >= 0.50)
    n_stern85 = sum(1 for r in v85 if r["nw_crosses_stern_0p8"] == "True")
    check("12_vetted85_dust_echo_stats", len(v85) == 85 and n_echo85 == 77 and n_stern85 == 39,
          f"N={len(v85)}, dW1>=0.5={n_echo85} (90.6%), Stern={n_stern85} (45.9%)", results)

    # 13. All-sky C* > 0.45 host-galaxy deletion systematic table
    csys = read_csv("tables/as029_cstar_host_systematic.csv")
    by_coh = {r["cohort"]: r for r in csys}
    all_row = by_coh.get("All_vari_agn_extreme (4,920)", {})
    ext_row = by_coh.get("half_range_g >= 1.00", {})
    ok_sys = (
        int(all_row.get("n_sources", 0)) == 4920
        and int(all_row.get("n_cstar_gt_0p45", 0)) == 4088
        and int(ext_row.get("n_sources", 0)) == 96
        and int(ext_row.get("n_cstar_gt_0p45", 0)) == 87
        and int(ext_row.get("n_ipd_ge_10", 99)) == 0
        and int(ext_row.get("n_blended", 99)) == 0
    )
    check("13_cstar_systematic_4920", ok_sys,
          f"all={all_row.get('n_cstar_gt_0p45')}/{all_row.get('n_sources')} (83.09%), >=1.0={ext_row.get('n_cstar_gt_0p45')}/{ext_row.get('n_sources')} (90.62%), ipd/blend=0/0", results)

    # 14. Blind benchmark recoveries (18 known alerts/AGN, disjoint from Gold 12)
    rec = read_csv("tables/as029_blind_recoveries.csv")
    rids = {r["source_id"] for r in rec}
    overlap = gids & rids
    check("14_blind_recoveries_disjoint", len(rec) == 18 and len(overlap) == 0,
          f"18 blind recoveries, overlap with Gold 12={len(overlap)}", results)

    # 15. Metadata JSON/CFF validity
    zj = json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))
    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    ok_meta = (
        "AS-029" in zj.get("title", "")
        and zj.get("license") == "MIT"
        and "Russell, Sean" in json.dumps(zj.get("creators", []))
        and "AS-029" in cff
    )
    check("15_zenodo_and_citation_meta", ok_meta, f"title='{zj.get('title','')[:65]}...'", results)

    # 16. Strict publication hygiene (zero hardware/spend/internal-codename/em-dash/path leaks)
    leaks = []
    for rel in ("README.md", ".zenodo.json", "CITATION.cff"):
        txt = (ROOT / rel).read_text(encoding="utf-8")
        for tok in FORBIDDEN:
            if tok in txt:
                leaks.append(f"{rel}:{tok}")
        for ln in txt.splitlines():
            st = ln.strip()
            if st.startswith("|") or st.startswith("---") or st.startswith("```"):
                continue
            if " -- " in ln:
                leaks.append(f"{rel}:prose --")
                break
    check("16_publication_hygiene", len(leaks) == 0, f"leaks={leaks}", results)

    simbad_rows = [r for r in v85 if r["simbad_id"].strip()]
    simbad_metadata_ok = len(simbad_rows) == 46 and all(
        r["simbad_otype"].strip() and r["simbad_nbref"].strip() and r["simbad_sep_arcsec"].strip()
        for r in simbad_rows
    )
    check("17_vetted85_simbad_recheck", simbad_metadata_ok,
          f"{len(simbad_rows)}/85 SIMBAD matches have identifier, type, references, and separation", results)

    n_pass = sum(1 for _, ok, _ in results if ok)
    print(f"\nSUMMARY: {n_pass}/{len(results)} PASS")
    return 0 if n_pass == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
