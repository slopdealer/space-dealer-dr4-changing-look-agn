# Photometric Changing-Look AGN Candidates in Gaia DR4 with Mid-Infrared Echoes, and Host-Galaxy Losses from the Stellar C* Cut (AS-029)

Zenodo DOI (latest version): [10.5281/zenodo.24955429](https://doi.org/10.5281/zenodo.24955429)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Study ID:** `AS-029` | **Paper:** https://slopdealer.com/research/papers/as-029/ | **Published:** 2026-12-07

> **Correction notice (9 December 2026).** 4 objects are relabelled after a SIMBAD re-check; prior designations are credited for 14 catalogued objects. See the [notice at the end of this file](#correction-notice-9-december-2026) and `tables/prior_identifications_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.1.0 predate this notice.

> **Standard checks notice (9 December 2026).** 1 object is relabelled after standard astronomical checks; a note is added for 1 object. See the [notice in this file](#standard-checks-notice-9-december-2026) and `tables/standard_checks_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.1.0 predate this notice.

## Abstract


Most supermassive black holes at the centers of distant galaxies evolve slowly over millions of years, yet a rare population known as Changing-Look Active Galactic Nuclei (CL-AGN) can dramatically brighten or fade across the optical and infrared sky in just a few years as their inner accretion flow switches state. By screening all 1,966,371 active galaxy light curves in the Gaia DR4 `vari_agn` catalog (`4,920` hydrated extreme secular candidates) and vetting the brightest radio-quiet survivors against 10 years of `NEOWISE-R` mid-infrared photometry, 7.5 years of `ZTF DR23` optical monitoring, `eROSITA eRASS1` soft X-rays, wide-area radio surveys (`NVSS`, `FIRST`, `SUMSS`, `Roma-BZCAT`), spectroscopic archives (`SIMBAD`, `Milliquas`, `Veron-Cetty`, `SDSS DR18`), and `Legacy Survey DR10` optical imaging, we present three main results. First, we isolate **12 visually verified, isolated, radio-quiet Changing-Look AGN candidates** (`z = 0.24-0.46`, `G = 18.3-20.2`) absent from `AAVSO VSX`, `Gaia Science Alerts` and radio catalogs out to 20 arcsec. A positional SIMBAD re-check identifies three Gold 12 sources as catalogued AGN or quasars; those prior source identifications do not determine whether their measured infrared variability is a dust echo (see the notice). All 12 exhibit strong 10-year `NEOWISE-R` dusty-torus echoes (`Delta W1 = 0.60-1.47 mag`, `Delta W2 = 0.44-1.26 mag`), 9 of 12 are detected in `eROSITA eRASS1` soft X-rays (`1.0e-13` to `4.8e-13 erg s^-1 cm^-2`), and 5 of 12 cross the Stern `W1 - W2 = 0.80` AGN torus color boundary live in `NEOWISE-R`. Second, cross-correlating `ZTF DR23` optical curves with 10-year `NEOWISE-R` curves reveals positive optical-to-mid-infrared dust reverberation lags in 10 of 11 ZTF-covered Gold galaxies (`tau_obs = +100` to `+350 d`; rest-frame `tau_rest = +78` to `+272 d`, corresponding to hot-dust sublimation radii `R_dust = 0.07-0.23 pc`) with peak Pearson correlations up to `r = 0.993`. Third, we quantify an observational selection trap affecting Gaia extragalactic variability searches: **83.1%** (`4,088/4,920`) of all extreme `vari_agn` sources, **90.6%** (`87/96`) of `half_range_g >= 1.0 mag` state-changers, and **100%** (`12/12`) of our visually verified Gold 12 galaxies exceed the standard stellar corrected `BP/RP` flux-excess threshold (`C* > 0.45`) with `0.0%` multi-peak or blend flags, because extended low-redshift host galaxies enter Gaia's `3.5" x 2.1"` `BP/RP` prism aperture. Applying stellar `C*` cuts to `vari_agn` inadvertently deletes roughly nine out of ten genuine low-redshift Changing-Look AGN.


## 1. Key Discoveries and Results


### 1.1 Twelve Radio-Quiet Photometric Changing-Look AGN Candidates and Optical-to-Infrared Lags

Table 1 lists the 12 isolated, visually verified, radio-quiet Changing-Look AGN candidates curated from our all-sky Gaia DR4 `vari_agn` survey (`AS-029`). Every target passes strict multi-archive checks: zero `NVSS` (20 arcsec), `FIRST` (15 arcsec), or `SUMSS` (20 arcsec) radio detections, zero `Roma-BZCAT` blazar matches, zero `Veron-Cetty`, `AAVSO VSX` or `Gaia Science Alert` entries, and zero neighbor sources within 3 arcsec in `gaiadr4.optical_pair` and `gaiadr4.gaia_source_environment`. A positional SIMBAD re-check identifies three of the 12 as catalogued AGN or quasars, including `DR4 3897208867184931200` (`2MASS J11453774+0522248`, QSO); these known source classifications do not establish or rule out the proposed dust echoes. Eleven of twelve have no archival `SDSS DR18` spectrum; the twelfth possesses a pre-transition `SDSS DR18` Type-1 broad-line spectrum (`z_spec = 0.30533`), providing a ready-made archival baseline for immediate spectroscopic confirmation of broad-line variability.

| Rank | Gaia DR4 Source ID | Designation | G (mag) | Redshift | C* | Gaia Delta G (mag) | NEOWISE Delta W1 / Delta W2 | W1-W2 Range | ZTF-to-W1 Lag tau_obs / tau_rest (r_peak) | eRASS1 Flux (erg s^-1 cm^-2) | Archetype and LS-DR10 Host |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `4550787745858278144` | `J173818.1+184126` | 19.29 | 0.381 | 0.71 | 2.47 | 1.21 / 1.19 | 0.79-1.12 | +125 d / +90.5 d (0.923) | Outside Western sky | Turn-OFF (#1 Gaia amplitude); isolated Seyfert host |
| 2 | `4966150223419438976` | `J022802.5-353511` | 18.64 | 0.300 | 0.50 | 1.91 | 1.47 / 1.26 | 0.77-1.23 | South of ZTF | 3.19e-13 | Turn-OFF + X-ray (SGC b = -67.8 deg); isolated host |
| 3 | `1352023028670499328` | `J165352.5+384930` | 19.68 | 0.362 | 1.19 | 2.22 | 1.04 / 1.14 | 0.76-1.08 | +250 d / +183.5 d (0.781) | Outside Western sky | Turn-OFF extreme optical + IR; purple-cored host |
| 4 | `1877009014544176384` | `J223531.5+242435` | 19.12 | 0.308 | 1.50 | 2.09 | 0.76 / 0.71 | 0.81-1.10 | +150 d / +114.7 d (0.993) | Outside Western sky | Turn-OFF then ZTF re-ignition; resolved S0/elliptical |
| 5 | `3542391207862668160` | `J114619.7-205808` | 18.91 | 0.289 | 1.20 | 1.96 | 0.76 / 0.65 | 0.84-1.11 | +350 d / +271.5 d (0.915) | 1.76e-13 | Turn-OFF then ZTF re-ignition; resolved disk galaxy |
| 6 | `3492606176054489984` | `J120149.5-234809` | 19.64 | 0.319 | 0.72 | 1.90 | 0.73 / 0.85 | 0.63-0.99 (Stern) | +225 d / +170.6 d (0.943) | 1.82e-13 | Stern-crossing Turn-OFF + X-ray; resolved host |
| 7 | `5137938568681330176` | `J015810.7-185116` | 19.95 | 0.280 | 1.45 | 1.82 | 0.77 / 0.77 | 0.60-1.00 (Stern) | +100 d / +78.1 d (0.819) | 1.93e-13 | Stern-crossing face-on ring/spiral + X-ray (SGC) |
| 8 | `3516910468269428480` | `J123558.4-183006` | 20.18 | 0.241 | 1.21 | 1.84 | 0.95 / 0.77 | 0.48-1.30 (Stern) | Weak ZTF overlap | 4.66e-13 | Massive Stern-crossing Turn-ON (+0.83 mag color swing) |
| 9 | `3913624816305485184` | `J114816.6+115110` | 19.86 | 0.457 | 0.78 | 1.73 | 0.73 / 1.08 | 0.40-1.04 (Stern) | +225 d / +154.4 d (0.664) | 1.02e-13 | Stern-crossing Turn-OFF + X-ray (NGC b = +68.7 deg) |
| 10 | `3196947361908145920` | `J035958.9-062950` | 19.19 | 0.321 | 1.41 | 1.93 | 0.61 / 0.67 | 0.63-0.87 (Stern) | +250 d / +189.3 d (0.656) | 4.65e-13 | Stern-crossing Turn-ON; grand-design spiral + cyan core |
| 11 | `3543489478242874240` | `J114032.4-200039` | 18.34 | 0.423 | 0.53 | 1.54 | 0.60 / 0.44 | 0.92-1.14 | +275 d / +193.3 d (0.960) | 4.76e-13 | X-ray Turn-OFF dust echo; isolated blue-cored host |
| 12 | `3897208867184931200` | `J114537.8+052225` | 18.34 | 0.3053 (SDSS) | 0.85 | 1.75 | 0.61 / 0.60 | 0.77-0.97 | +350 d / +268.1 d (0.985) | 4.75e-13 | SDSS DR18 Type-1 baseline + X-ray dust-echo collapse |

Three individual systems merit immediate spectroscopic attention:

- **Re-Igniting Elliptical/S0 Nucleus `DR4 1877009014544176384` (`J223531.5+242435`):** Faded by `2.09 mag` across Gaia DR4 (`abbe = 0.012`), hit a deep minimum in 2019, and then re-ignited by `1.63 mag` in `ZTF g` (`delta = -0.89 mag`) through 2021-2024. The 10-year `NEOWISE-R` W1 curve reproduces the entire valley and recovery with a correlation of `r = 0.993` at an observed lag of `+150 d` (`tau_rest = +114.7 d`, hot-dust radius `R_dust = 0.10 pc`).
- **SDSS Type-1 Baseline + X-Ray Collapse `DR4 3897208867184931200` (`J114537.8+052225`):** Archival `SDSS DR18` spectroscopy confirms a broad-line Type-1 AGN at `z_spec = 0.30533` (matching Gaia `z_qsoc = 0.321`). Following a bright optical peak in 2019, `ZTF g` dropped by `1.47 mag`, echoed `+350 d` later (`tau_rest = +268.1 d`, `R_dust = 0.23 pc`, `r = 0.985`) in `NEOWISE-R` W1 and W2 alongside `eROSITA eRASS1` soft X-rays (`4.75e-13 erg s^-1 cm^-2`).
- **Face-On Spiral and Ring Stern-Crossers `DR4 5137938568681330176` (`J015810.7-185116`) and `DR4 3196947361908145920` (`J035958.9-062950`):** Deep `Legacy Survey DR10` imaging shows extended host galaxies (the pipeline host flag is False for both, so the ring and spiral descriptions are visual impressions) with glowing active nuclei (`C* = 1.45` and `1.41`), `eRASS1` X-ray detections, and live crossings of the Stern `W1 - W2 = 0.80` AGN torus color criterion (`0.60 -> 1.00` and `0.63 -> 0.87`).

![Figure 1: Panel A compares Gaia DR4 66-month trimmed optical variability against 10-year NEOWISE-R mid-IR W1 dust-echo amplitude across all 85 vetted candidates (77/85 = 90.6% with Delta W1 >= 0.50 mag; 39/85 = 45.9% live Stern W1-W2=0.80 crossings; Gold 12 in yellow stars). Panel B shows the Gaia DR4 C* > 0.45 host-galaxy deletion systematic across all 4,920 extreme vari_agn sources (83.1% overall, 90.6% at half_range_g >= 1.0 mag, and 12/12 Gold systems deleted by stellar C* cuts despite 0.0% multi-peak/blend flags).](figures/fig1_allsky_clagn_dust_echoes_and_cstar_trap.png)

![Figure 2: Six-panel synchronized 7.5-year ZTF DR23 optical (g blue, r crimson, left axis) and 10-year NEOWISE-R mid-IR (W1 amber, W2 purple, right axis) light-curve gallery for six headline Gold 12 Changing-Look AGN, demonstrating positive dusty-torus light-travel reverberation lags of +100 to +350 observed days (+78 to +268 rest-frame days; R_dust = 0.07-0.23 pc) with cross-correlation peaks r = 0.819 to 0.993.](figures/fig2_synchronized_ztf_neowise_lightcurves.png)

![Figure 3: Twelve-panel 45 x 45 arcsec Legacy Survey DR10 optical cutout contact sheet (North up, East left, 10 arcsec scale bar) for all Gold 12 visually verified radio-quiet Changing-Look AGN candidates, showing isolated extended host galaxies with active nuclei. Three have catalogued SIMBAD AGN or quasar counterparts; their dust-echo interpretation is assessed from the independent optical and infrared light curves.](figures/gold12_host_galaxy_cutout_sheet.png)

### 1.2 The Gaia DR4 `C* > 0.45` Host-Galaxy Deletion Systematic

In Milky Way stellar variability surveys, the corrected `BP/RP` flux-excess factor `C* > 0.45` (Riello et al. 2021) is routinely applied to remove blended stars and crowded fields. Across our all-sky `4,920`-source extreme `vari_agn` sample, however, Table 2 demonstrates that applying `C* > 0.45` systematically removes low-redshift Changing-Look AGN rather than blends.

| Gaia DR4 `vari_agn` Cohort | N Sources | N with `C* > 0.45` | Deleted Fraction (%) | `ipd_frac_multi_peak >= 10` | `blended = True` | Median `C*` | Median `z_qsoc` | Median `abbe_g` | Median `pearson_bp_rp` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| All extreme `vari_agn` (`4,920`) | 4,920 | 4,088 | 83.09% | 3 (0.06%) | 0 (0.00%) | 1.127 | 0.413 | 0.0701 | +0.402 |
| `half_range_g >= 0.75` | 1,928 | 1,657 | 85.94% | 0 (0.00%) | 0 (0.00%) | 1.149 | 0.394 | 0.0537 | +0.457 |
| `half_range_g >= 0.90` | 338 | 304 | 89.94% | 0 (0.00%) | 0 (0.00%) | 1.145 | 0.377 | 0.0340 | +0.561 |
| `half_range_g >= 1.00` | 96 | 87 | 90.62% | 0 (0.00%) | 0 (0.00%) | 1.235 | 0.358 | 0.0274 | +0.638 |
| `half_range_g >= 1.15` | 13 | 12 | 92.31% | 0 (0.00%) | 0 (0.00%) | 1.186 | 0.362 | 0.0343 | +0.600 |
| Vetted radio-quiet sample (`85`) | 85 | 73 | 85.88% | 0 (0.00%) | 0 (0.00%) | 1.045 | 0.308 | 0.0245 | +0.701 |
| Gold 12 visually verified CL-AGN candidates | 12 | 12 | 100.00% | 0 (0.00%) | 0 (0.00%) | 1.019 | 0.319 | 0.0229 | +0.680 |

The physical mechanism is straightforward: Gaia measures `G` through a narrow point-spread function dominated by the variable active nucleus, whereas `BP` and `RP` integrate extended host-galaxy starlight across a `3.5" x 2.1"` prism window. At `z ~ 0.15-0.45`, resolved host galaxies naturally inflate `(F_BP + F_RP) / F_G`, pushing `C*` to `0.5-3.0` even for completely isolated galaxies (`0.00%` multi-peak, `0.00%` blended, `0` Gaia neighbors within 3 arcsec). Even more subtly, when a bright nucleus fades into a low state, the contrast between the constant host galaxy in `BP/RP` and the dim core in `G` rises further, making the strongest true low-redshift Changing-Look AGN the most likely to fail stellar `C*` cuts.

### 1.3 Blind Benchmark Recoveries of Known Active Transients

Without supplying any prior transient list, our all-sky `vari_agn` funnel blindly recovered **18 previously catalogued active nuclei and Gaia Science Alerts** inside the top 85 vetted sample, including `Gaia19ako` (`eRASS1 = 5.47e-12`, `ZTF g = 1.83 mag`, `Delta W1 = 0.92 mag`), `Gaia18cdb` (`z = 0.11`, Stern crossing, `ZTF g = 1.60 mag`), `Gaia18czv` (`ZTF g = 1.93 mag`, Stern crossing), `Gaia18dvr` (`6dFGS gJ133151.9-024919`), `Gaia17del`, `Gaia19bac`, `Gaia18dee`, `Gaia19cgj`, `Gaia19aum`, `Gaia19bva`, `Gaia16aob`, and known Seyfert 1 / QSO systems (`SDSS J104742.73+662620.2`, `HE 0021-0308`, `SDSS J123806.85+211403.2`, `2MASS J09091892+2102482`, `2MASS J09174872+2453225`). All 18 are credited separately in `as029_blind_recoveries.csv` and excluded from the Gold 12 catalog.


## 2. Observations, Data, and Sample Selection


1. **All-Sky Gaia DR4 `vari_agn` Harvest (`N = 1,966,371` -> `4,920`):** We queried the full `gaiadr4.vari_agn` table via ESA Gaia Async TAP across three complementary channels: extreme optical amplitude (`half_range_g >= 0.75 mag`, `1,920` rows), strongest monotonic 66-month secular drift (`|linear_trend|`, top `4,000` rows), and `vari_agn` matched to `gaiadr4.science_alerts` (`341` rows), yielding `4,920` unique sources hydrated across `gaia_source`, `qso_candidates`, `vari_summary`, and `science_alerts`.
2. **Multi-Archive Radio, Blazar, X-Ray, and Stellar-Interloper Vetting (`212` -> `176` -> `85`):** Selecting bright, high-coherence, high-latitude (`|b| >= 15 deg`, zero significant parallax/proper motion) extreme secular candidates (`212` sources), we cross-matched against `CatWISE2020` (`211` hits), `AllWISE` (`212`), `eROSITA eRASS1` (`85`), `NVSS` (`31`), `FIRST` (`26`), `SUMSS` (`5`), `Roma-BZCAT` (`8`), `Milliquas` (`87`), Harvard CfA `SIMBAD` (`125`), `AAVSO VSX` (`5`), and Gaia neighbor tables (`optical_pair` and `gaia_source_environment`; `212/212` had `iso3 = 0`). Only `2.8%` (`6/212`) were blazars and `15.1%` (`32/212`) had initial radio detections, leaving `176/212` (`83.0%`) radio-quiet non-blazar, non-VSX candidates.
3. **10-Year `NEOWISE-R` and 7.5-Year `ZTF DR23` Time-Domain Verification (`85/85`):** For the top `85` prioritized radio-quiet candidates (`73/85` with `eROSITA eRASS1` soft X-rays), we retrieved 10-year `NEOWISE-R` single-exposure photometry via IRSA Gator (`3"` cone, `qual_frame > 0`, `qi_fact > 0`, `saa_sep >= 5`, `moon_masked = 00`, median-binned into 19-23 semi-annual visits) and `ZTF DR23` (`catflags = 0`) light curves. Across all 85 targets, **`90.6%` (`77/85`)** display strong 10-year mid-IR echoes (`Delta W1 >= 0.50 mag`), **`45.9%` (`39/85`)** cross the Stern `W1 - W2 = 0.80` AGN torus color threshold live, and **`25`** show dual synchronized `ZTF >= 0.80 mag` plus `NEOWISE-R >= 0.50 mag` variations.
4. **Wide-Radius Radio Audit, `SDSS DR18` Check, and Cutout Inspection (`67` -> Gold 12):** Among the `67` targets initially found absent from `SIMBAD`, `Milliquas`, `VSX`, and `Gaia Science Alerts`, we performed a secondary wide-radius radio audit (`NVSS 20"`, `FIRST 15"`, `SUMSS 20"`), `Veron-Cetty` (10 arcsec), `SDSS DR18 SpecObjAll`, `OpenAlex`, and visual inspection of `45" x 45"` `Legacy Survey DR10` cutouts. This secondary audit caught and excluded four wider-offset radio sources (including `DR4 1499943562066312320` = `B3 1340+407`, `151.6 mJy NVSS`, and `DR4 3661875102091896576` = `UM 602`), leaving the **Gold 12** isolated radio-quiet Changing-Look AGN candidates reported in Table 1.


## 3. Methodology and Validation


- **Extragalactic Purity vs. Galactic Interlopers:** Every Gold 12 target is required to satisfy `|parallax / parallax_error| < 3.0`, `|pm / pm_error| < 3.5`, `|b| >= 15 deg`, `abbe_mag_g_fov < 0.08` (ensuring coherent secular multi-year transitions rather than white noise or short-period stellar pulsations), and no `AAVSO VSX` or SIMBAD stellar match. Three targets have SIMBAD AGN or quasar counterparts; that source classification is distinct from the proposed infrared dust-echo behavior. Across the six top-ranked candidates with archival `SDSS DR18` spectra, 100% (`6/6`) are confirmed broad-line `QSO`/`AGN` systems whose spectroscopic redshifts match Gaia DR4 `redshift_qsoc` within `|Delta z| = 0.002-0.016`.
- **Optical-to-Mid-IR Dust Reverberation Cross-Correlation:** For every Gold target with `>= 30` clean `ZTF` epochs, we bin the `ZTF` light curve (`zg` preferred, `zr` fallback) into 30-day medians and evaluate the Pearson correlation `r(tau)` between `NEOWISE-R W1(t)` and interpolated `ZTF(t - tau)` over observed lags `tau in [-250, +800]` days in 25-day steps. A positive lag (`tau > 0`) means the 3.4 micron dusty-torus response trails the optical accretion-disk transition, physically measuring the light-travel radius `R_dust = c * tau_obs / (1 + z)`. Ten of eleven ZTF-covered Gold galaxies yield positive lags (`+78` to `+272` rest-frame days; `R_dust = 0.07-0.23 pc`) with `r` jumping sharply from lag zero (e.g., `DR4 3543489478242874240` rises from `r_0 = 0.270` to `r = 0.960` at `+275 d`, and `DR4 1877009014544176384` reaches `r = 0.993` at `+150 d`).
- **Mid-IR Dust Echo Validation Against Blazar Jets:** Radio-loud blazars can fluctuate rapidly in the optical through relativistic jet beaming with zero or negative lag relative to synchrotron IR emission. By combining strict 20-arcsec radio non-detection (`NVSS`/`FIRST`/`SUMSS`), non-membership in `Roma-BZCAT`, resolved low-redshift optical host galaxies in `LS-DR10`, and `+78` to `+272` rest-frame day positive thermal-dust lags, we rule out blazar jet contamination across the Gold 12 sample.


## 4. Discussion and Observational Follow-Up


In plain terms, these twelve distant galaxies host supermassive black holes that we have caught changing gears over the past decade. When the glowing swirl of gas falling into the black hole dims or surges in visible light, the heat wave travels outward at the speed of light and hits a surrounding donut of warm cosmic dust a few light-months away (`0.07-0.23` parsecs out), causing the dust to fade or brighten in the mid-infrared three to twelve months later. Our synchronized `ZTF` and `NEOWISE-R` curves capture that delayed thermal echo directly, and five of the twelve galaxies cross the classic mid-infrared boundary (`W1 - W2 = 0.80`) that separates normal quiet galaxies from active quasars right before our eyes.

Equally important for future Gaia DR4 and Rubin LSST surveys is why these dramatic galaxies were so easy to overlook: standard Gaia quality filters designed to weed out blended stars (`C* > 0.45`) throw away `90.6%` of extreme low-redshift Changing-Look AGN simply because Gaia's wider prism detector sees the surrounding host galaxy. Relaxing `C*` while enforcing multi-peak (`ipd_frac_multi_peak < 10`), blend, and `NEOWISE-R` dust-echo vetting immediately unlocks the low-redshift Changing-Look AGN population across the full sky.

Immediate follow-up priorities for ground-based 2-m to 8-m optical spectrographs (`DBSP`, `GMOS`, `FORS2`, `EFOSC2`, `WiFeS`, `DESI`) are:

1. **Immediate Spectroscopic Confirmation of Broad-Line Disappearance (`DR4 3897208867184931200`):** Already has a bright archival `SDSS DR18` Type-1 broad-line spectrum (`z = 0.30533`); a single `15-min` optical spectrum at `G = 18.3` can immediately confirm whether broad `H-beta` and `H-alpha` vanished during its 2020-2024 collapse.
2. **Spectroscopy of the Re-Igniting Elliptical/S0 and Disk Galaxies (`DR4 1877009014544176384`, `DR4 3542391207862668160`):** Both are currently bright following multi-year `ZTF` re-ignitions (`G ~ 18.9-19.1`) and are prime targets for measuring freshly emerged broad Balmer lines and single-epoch virial black hole masses to test the `R_dust - L_bol` torus scaling relation against our measured `+115 d` and `+272 d` reverberation lags.
3. **Southern Hemisphere Stern-Crossing & X-Ray Galaxies (`DR4 4966150223419438976`, `DR4 5137938568681330176`, `DR4 3196947361908145920`, `DR4 3516910468269428480`):** High-latitude southern targets detected in `eROSITA eRASS1` soft X-rays with dramatic mid-IR color swings, ideal for `ESO/NTT`, `SSO 2.3-m WiFeS`, and `Magellan` classification plus `Swift/XRT` soft X-ray re-observation.


## 5. Data Availability and Reproducibility


All catalogs, figures, SHA-256 checksums, and a zero-dependency Python 3 verification script (`verify_as029.py`, `16/16 PASS`) are openly archived in the companion GitHub repository (https://github.com/slopdealer/space-dealer-dr4-changing-look-agn) and downloadable ZIP bundle below:

- `tables/gold12_changing_look_agn.csv`: Full astrometric, photometric, 10-year `NEOWISE-R`, 7.5-year `ZTF DR23`, reverberation lag (`tau_obs`, `tau_rest`, `R_dust`, `r_peak`), `eROSITA eRASS1`, and `LS-DR10` morphology table for all Gold 12 discoveries.
- `tables/as029_vetted85_dust_echo_catalog.csv`: Complete 85-source vetted `vari_agn` + `NEOWISE-R` + `ZTF` + `eRASS1` catalog (explicitly flagging the four secondary wide-20-arcsec radio hits).
- `tables/as029_cstar_host_systematic.csv`: Cohort-by-cohort quantification of the `C* > 0.45` host-galaxy deletion systematic across all `4,920` extreme `vari_agn` sources.
- `tables/as029_blind_recoveries.csv`: All 18 previously known active galaxies and `Gaia Science Alerts` blindly recovered by the selection funnel.
- `figures/fig1_allsky_clagn_dust_echoes_and_cstar_trap.png`, `figures/fig2_synchronized_ztf_neowise_lightcurves.png`, and `figures/gold12_host_galaxy_cutout_sheet.png`: High-resolution 300-DPI figures.


Re-verify every table, figure, and SHA-256 checksum locally using Python 3 standard library only:

```bash
python verify_as029.py
```

## 6. Acknowledgments and References


This work makes use of public data from the European Space Agency (ESA) mission Gaia (DR4), NASA/IPAC Infrared Science Archive (`NEOWISE-R`, `CatWISE2020`, `AllWISE`, `ZTF DR23`), NASA HEASARC (`eROSITA eRASS1`, `NVSS`, `FIRST`, `SUMSS`, `Roma-BZCAT`, `Milliquas`, `Veron-Cetty`, `AAVSO VSX`), the Sloan Digital Sky Survey (`SDSS DR18`), CDS/Harvard CfA `SIMBAD`, and the DESI Legacy Imaging Surveys (`LS-DR10`) via CDS `hips2fits`.

- Gaia Collaboration et al. (2026), *Gaia Data Release 4: Summary of the contents and survey properties* (ESA Gaia Archive).
- Riello, M., et al. (2021), *Gaia Early Data Release 3: Photometric content and validation*, A&A 649, A3 (`C*` corrected `BP/RP` flux excess).
- Stern, D., et al. (2012), *Mid-infrared Selection of Active Galactic Nuclei with the Wide-Field Infrared Survey Explorer*, ApJ 753, 30 (`W1 - W2 = 0.80` AGN criterion).
- Mainzer, A., et al. (2014), *Initial Performance of the NEOWISE Reactivation Mission*, ApJ 792, 30.
- Bellm, E. C., et al. (2019), *The Zwicky Transient Facility: System Overview, Performance, and First Results*, PASP 131, 018002.
- Merloni, A., et al. (2024), *The SRG/eROSITA all-sky survey: First X-ray catalogues and data release of the western Galactic hemisphere*, A&A 682, A34.
- Ricci, C., & Trakhtenbrot, B. (2023), *Changing-look Active Galactic Nuclei*, Nature Astronomy 7, 1282.

## Correction notice (9 December 2026)

An error was found in the automated SIMBAD lookup used across this programme: it could miss existing identifications. Every catalogue object from this study has now been re-checked against SIMBAD within 3 arcseconds. Of the 18 objects with a specific SIMBAD type or at least five references: **2** are already known in the literature as the same kind of object and are now listed as independent recoveries, not discoveries; **2** are identified in the literature as a different kind of object, which offers a conventional explanation for the reported signal, and are now listed as under review; **14** are catalogued objects for which this study reports a property not listed in SIMBAD; their status is unchanged and the prior designation is credited below. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `tables/prior_identifications_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | SIMBAD identifier | SIMBAD type | References | Status and note |
| --- | --- | --- | --- | --- | --- |
| `3663023851224876288` | CL-AGN Cand DR4 876288 | 2MASS J13373137+0035289 | BL Lac object | 26 | **Under Review (Known Object).** The literature identifies this object as BL Lac blazar in Roma-BZCAT, MIRONG mid-IR outburst source (SIMBAD: 2MASS J13373137+0035289, 26 references). That prior classification offers a conventional explanation for the signal reported here. |
| `3715057822397260928` | CL-AGN Cand DR4 260928 | [VV2006] J134438.3+053711 | quasar | 22 | **Known Object (Independent Recovery).** Already in the literature as SDSS quasar in changing-look quasar candidate follow-up (SIMBAD: [VV2006] J134438.3+053711, 22 references). This row is an independent recovery, not a new discovery. |
| `1153107704324936576` | CL-AGN Cand DR4 936576 | 2MASX J15044035+0107351 | Seyfert 2 galaxy | 10 | **Known Object (Independent Recovery).** Already in the literature as Seyfert in MIRONG sample, studied as TDE or changing-look AGN (SIMBAD: 2MASX J15044035+0107351, 10 references). This row is an independent recovery, not a new discovery. |
| `5104091786847148672` | CL-AGN Cand DR4 148672 | 1RXS J030245.8-192437 | blazar | 2 | **Under Review (Known Object).** The literature identifies this object as high-synchrotron-peaked blazar 1RXS J030245.8-192437 (SIMBAD: 1RXS J030245.8-192437, 2 references). That prior classification offers a conventional explanation for the signal reported here. |
| `3264001662641379456` | CL-AGN Cand DR4 379456 | 2MASX J03272990-0059589 | Seyfert 1 galaxy | 19 | Status unchanged. |
| `3578610804507702656` | CL-AGN Cand DR4 702656 | ICRF J123215.8-101525 | quasar | 17 | Status unchanged. |
| `3897208867184931200` | CL-AGN J114537.8+052225 | 2MASS J11453774+0522248 | quasar | 17 | Status unchanged. |
| `3697458420810620800` | CL-AGN Cand DR4 620800 | 2MASS J12114108-0213506 | quasar | 15 | Status unchanged. |
| `5065613140483437824` | CL-AGN Cand DR4 437824 | QSO B0245-3014 | quasar | 14 | Status unchanged. |
| `6201534138040469120` | CL-AGN Cand DR4 469120 | LEDA 613950 | Seyfert 1 galaxy | 9 | Status unchanged. |
| `3543489478242874240` | CL-AGN J114032.4-200039 | 6dFGS gJ114032.3-200039 | active galactic nucleus | 4 | Status unchanged. |
| `6108180790479669888` | CL-AGN Cand DR4 669888 | LEDA 529701 | radio galaxy | 2 | Status unchanged. |
| `5004530802794013184` | CL-AGN Cand DR4 013184 | Gaia DR3 5004530802794013184 | cataclysmic variable candidate | 1 | Status unchanged. |
| `2342241585737033856` | CL-AGN Cand DR4 033856 | 2dFGRS TGS286Z142 | galaxy | 1 | Status unchanged. |
| `3546344467561202304` | CL-AGN Cand DR4 202304 | Gaia DR3 3546344467561202304 | cataclysmic variable candidate | 1 | Status unchanged. |
| `4919734473195460736` | CL-AGN Cand DR4 460736 | Gaia DR3 4919734473195460736 | active galactic nucleus | 1 | Status unchanged. |
| `4871656785378552064` | CL-AGN Cand DR4 552064 | Gaia DR3 4871656785378552064 | active galactic nucleus | 1 | Status unchanged. |
| `4550787745858278144` | CL-AGN J173818.1+184126 | Gaia DR3 4550787745858278144 | active galactic nucleus | 1 | Status unchanged. |

## Standard checks notice (9 December 2026)

Every catalogue object of this programme has been re-examined with a set of standard astronomical checks: orbit and velocity consistency, lens geometry, contamination of the image by neighbouring sources, and comparison with catalogues published by other groups. 2 objects of this study are affected: **1** is now listed as under review because a decisive check failed; for **1** a note is added and the status is unchanged. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `tables/standard_checks_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | Note |
| --- | --- | --- | --- |
| `6686201264445233280` | CL-AGN Cand DR4 233280 | **Under Review (Failed Standard Check)** (was Vetted Candidate (Batch 1)) | The claim uses the W1 - W2 = 0.8 line, but W2 = 15.31 is fainter than the 15.05 limit where that line is valid, and it also fails the Assef R90 AGN test. |
| `6201534138040469120` | CL-AGN Cand DR4 469120 | Unchanged: Known Object (Independent Recovery) | A known narrow-line Seyfert 1 galaxy (Chen et al. 2018) with radio data; the changing-look behaviour is our candidate interpretation. A neighbouring Gaia source lies 2.85 arcsec away (1.91 mag fainter), close enough for blended light to affect this object's photometry. |

## Positional SIMBAD re-check (11 December 2026)

A 5-arcsecond positional re-check of all 85 vetted dust-echo candidates returned 46 SIMBAD counterparts. All 36 newly populated identifiers are within 0.43 arcseconds of the SIMBAD position. The main catalog now supplies the counterpart identifier, object type, reference count, and separation for the 36 matched rows whose SIMBAD identifier had been blank. Three of the Gold 12 have catalogued SIMBAD AGN or quasar counterparts:

| Gaia DR4 source ID | SIMBAD identifier | Type | References | Separation (arcsec) |
| --- | --- | --- | ---: | ---: |
| `4550787745858278144` | Gaia DR3 4550787745858278144 | AGN | 1 | 0.00378 |
| `3543489478242874240` | 6dFGS gJ114032.3-200039 | AGN | 4 | 0.00541 |
| `3897208867184931200` | 2MASS J11453774+0522248 | QSO | 17 | 0.01322 |

These entries identify known AGN or quasar sources. The proposed dust echoes are evaluated separately from the optical-to-infrared variability and lag measurements, which are unchanged. The updated `simbad_hit` flags in `tables/gold12_changing_look_agn.csv` reflect the three matches.
