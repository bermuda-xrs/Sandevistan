# Published variance of EMG-onset-to-movement lead (EMD): does the 8/6/10 ms design hold up?

Session 4 (published-variance), 2026-11-22 KST. Sandevistan main 504c035. This is analysis only: nothing in the repo changed, nothing was pushed, and figshare was not touched.

**Labels used below**
- **[PUB]**: a published value, quoted from the cited source and location.
- **[DER]**: arithmetic on published values, done in `scripts/derive.py`. Output is in `out/derive_out.txt` (md5 de93f574…).
- **[SYNTHETIC/ANALYTIC]**: noncentral-t power for the hypothetical 16×3×10 design. Same file, section E. No Monte Carlo was run; it is one single-process script.

Protected values are untouched: the 68.67 ms gate, proportional mode, 30 ms hold, 6 ms margin, 10% miss cap, 1.0 s/12-SD baseline, and the 16×3 PLANNED_SHAPE.

## 1. Bottom line

| Level | Current | Recommended nominal | Plausible range for sensitivity runs | Confidence | Main basis |
|---|---|---|---|---|---|
| Between-subject SD | 8 ms | **12 ms** | 8–16 ms (stress 20) | Low–moderate | Vint 2001 (elbow flexion, mean 69–84 ms, n=24): SD 8.7–12.9 ms. Norman & Komi 1979 (biceps, EMG → forearm acceleration): 13 ms. 8 ms sits at the low edge of the elbow-flexion data. |
| Between-session SD | 6 ms | **4 ms** | 2.5–6 ms | Low–moderate | Howatson 2009 (biceps, 5 days) intra-subject CV 3.1–6.5% → 2.3–4.9 ms at a 74.67 ms lead [DER]. Almosnino 2009 between-day SEM of 3-trial means 2.5–4.8 ms (median 3.95) → pure session SD ≈ 2.7–3.6 ms if trial SD is 3–5 ms [DER]. 6 ms is the conservative edge. |
| Trial-to-trial SD | 10 ms | **10 ms (keep)** | 3–20 ms | Low | No source isolates the trial SD of an EMG → *kinematic* onset lead. Force-onset EMD studies imply small trial SDs: Hopkins 2007 ≈ 1.4 ms [DER]; Almosnino ≤ 6.8–8.3 ms [DER]. EMG → motion-onset studies show very wide pooled spread: Dieterich 2017 IQR 72–121 ms; Eilfort 2025 IQR 42 ms. 10 ms is a reasonable middle value, and gate power is insensitive to it. |

**What this means for row 12 (SYNTHETIC/ANALYTIC, 16 subjects, effect 6 ms, detector bias ignored)**

| Design | SD of subject mean | Power at 16 subj | Subjects for 0.8 power |
|---|---|---|---|
| Current 8/6/10 | 8.92 ms | 0.821 | 16 |
| Recommended 12/4/10 | 12.37 ms | 0.582 | 28 |
| Low 8/2.5/5 | 8.20 ms | 0.874 | 14 |
| High 20/6/20 | 20.63 ms | 0.297 | 75 |

- The between-subject SD carries 80% of the subject-mean variance under 8/6/10. Session carries 15%, and trial plus detector 4.5% (`derive_out.txt` §E). So only the subject level really matters for power.
- The false-pass rate is not affected. A t-bound gate holds about 5% for any SD.
- Whether to act on the power drop (for example, changing PLANNED_SHAPE, which is protected) is not my call. I flag it only.

## 2. Source table

Mapping to our quantity: true lead = EMG onset → elbow movement onset (IMU), voluntary elbow flexion, mean ≈ 75 ms. "Direct" means the same muscle, voluntary action, and a mechanical-onset endpoint.

| # | Source | Muscle / task | n | Onset detection | Mean lead/EMD | SD at each level | Maps to 8/6/10 |
|---|---|---|---|---|---|---|---|
| 1 | Vint PF, McLean SP, Harron GM (2001) "Electromechanical delay in isometric actions initiated from nonresting levels." *Med Sci Sports Exerc* 33:978–983. doi:10.1097/00005768-200106000-00018. **Abstract (Results)** [PUB] | Elbow flexion (dominant arm, transverse plane), isometric force pulses at 1 Hz | 24 | EMD = lag that maximises the normalised EMG–force cross-correlation. This is not threshold onset. | From rest: 83.5 (0–25%), 70.3 (0–50%), 68.9 (0–75%) ms. From a baseline: 66.3 / 60.6 ms | ± 12.9 / 10.0 / 8.7 / 11.5 / 16.6 ms. Most likely between-subject, but the abstract does not state the level. Each value averages 3 trials × 10 cycles, so it is close to a pure subject SD. 95% CI of the SD: 6.8–18.1 ms [DER §C]. No session or trial SD reported. | **Subject: high.** Same joint, same mean range (69–84 ms vs our 74.67). Endpoint is force, not kinematics, and the method is cross-correlation. |
| 2 | Norman RW, Komi PV (1979) "Electromechanical delay in skeletal muscle under normal movement conditions." *Acta Physiol Scand* 106:241–248. doi:10.1111/j.1748-1716.1979.tb06394.x. **Abstract** [PUB] | Biceps/triceps, horizontal elbow flexion/extension at varying speeds | 10 | EMD = EMG onset → change in forearm **acceleration** | Biceps concentric 41; eccentric 38 (slow) / 28 (fast) ms | ± 13 / 13 / 10 ms (level not stated in the abstract; full text not obtained). CV 0.32–0.36 [DER]. | **Subject: high on endpoint** (kinematic onset, like our IMU). The mean is about half of ours. The SD level is unknown. |
| 3 | Cavanagh PR, Komi PV (1979) "Electromechanical delay in human skeletal muscle under concentric and eccentric contractions." *Eur J Appl Physiol* 42:159–163. doi:10.1007/BF00431022. **Abstract** [PUB] | Elbow flexors (biceps, brachioradialis EMG), maximal contraction on a visual stimulus during passive oscillation | 14 | On-line computer, EMG → force | 49.5 (eccentric), 53.9 (isometric), 55.5 (concentric) ms | **SDs not available** (abstract only; full text not obtained) | Mean only |
| 4 | Dieterich AV, Botter A, Vieira TM, Peolsson A, Petzke F, Davey P, Falla D (2017) "Spatial variation and inconsistency between estimates of onset of muscle activation from EMG and ultrasound." *Sci Rep* 7:42011. doi:10.1038/srep42011. **Table 2; Results** [PUB] | Biceps, isometric elbow flexion at 20–70% MVIC | 10 men, 20 trials each | HD-EMG: computed algorithm or visual. M-mode ultrasound motion: TKEO > 2.5 SD, or visual | Median 96 ms (computed) / 48 ms (visual) | IQR 42–163 / 7–79 ms, pooled over trials and subjects. SD-equivalent if normal: 89.7 / 53.4 ms [DER §A]. The distribution is skewed. Motion preceded EMG in 17% / 23% of trials. | **Upper bound on total spread only.** The endpoint is tissue motion, not joint motion, and the estimate is dominated by detection noise. Subject and trial levels cannot be separated. |
| 5 | Eilfort AM, Filli L (2025) "Reticulospinal modulation of muscle activation and electromechanical coupling: evidence from the StartReact paradigm." *Front Hum Neurosci* (2025), doi:10.3389/fnhum.2025.1610211. **Results, "Altered electromechanical coupling in movements cued by LAS vs. MAS", Fig. 3** [PUB] | 14 single-joint tasks including elbow flexion (biceps), reaction to a tone | 29 | EMG > baseline mean + 2 SD. Movement onset = first > 0.2° angular displacement (Vicon 200 Hz) | All-task median 57.3 ms (MAS) / 51.5 (LAS) | IQR 41.9 / 37.1 ms, pooled over subjects and tasks. SD-equivalent 31.1 / 27.5 ms [DER §A]. Elbow-flexion values appear only in Fig. 3B, with no numbers in the text. | **Same definition as ours** (EMG onset → joint-angle onset). The spread includes between-task variance, so it is an upper bound on our total SD. |
| 6 | Howatson G, Glaister M, Brouner J, van Someren KA (2009) "The reliability of electromechanical delay and torque during isometric and concentric isokinetic contractions." *J Electromyogr Kinesiol* 19:975–979. doi:10.1016/j.jelekin.2008.02.002. **Abstract** [PUB] | Biceps, elbow flexors, isometric and isokinetic at 60 and 210°/s, both arms | 11 | EMG → dynamometer torque | **Not available** (abstract only) | Intra-subject CV over 5 consecutive days: 3.1–6.5%, **for all measures together** (EMD and torque). The EMD-only CV was not visible. Mapped to 2.3–4.9 ms at 74.67 ms [DER §D]. | **Session: moderate.** Same muscle and a day-to-day design. The CV is not EMD-specific and its denominator mean is unknown. |
| 7 | Almosnino S, Pelland L, Pedlow SV, Stevenson JM (2009) "Between-day reliability of electromechanical delay of selected neck muscles during performance of maximal isometric efforts." *Sports Med Arthrosc Rehabil Ther Technol* 1:22. doi:10.1186/1758-2555-1-22. **Table 1** [PUB] | Neck muscles, isometric MVC in 5 directions | 21 | TKEO, EMG → force onset. EMD = mean of the best 3 of 4 trials | −72 to +29 ms (signed relative to force onset) | Ext/flex/lateral bending rows: between-subject SD of 3-trial means 3.3–6.5 ms (median 5.10); between-day SEM 2.5–4.8 ms (median 3.95); ICC(3,3) 0.23–0.79 [PUB → DER §F]. Ratio SEM/subject-SD = 0.74, against 0.72 for our design [DER]. | **Session: moderate in structure, low in muscle.** Wrong muscle, but the only source with paired between-day SEM and between-subject SD. |
| 8 | Hopkins JT, Feland JB, Hunter I (2007) "A comparison of voluntary and involuntary measures of electromechanical delay." *Int J Neurosci* 117:597–604. doi:10.1080/00207450600773764. **Abstract** [PUB] | Gastrocnemius, voluntary rise onto the toes | 15 | EMG → force-plate onset, 4 trials | 22.8 ms (voluntary) | ± 8.2 ms; intra-session ICC(2,1) = 0.972. Implied within-subject trial SD **1.37–1.39 ms**, subject SD about 8.1 ms [DER §B]. | **Trial: low** (other muscle, force endpoint). The only source that yields a trial SD. |
| 9 | Zhou S, Lawson DL, Morrison WE, Fairweather I (1995) "Electromechanical delay in isometric muscle contractions evoked by voluntary, reflex and electrical stimulation." *Eur J Appl Physiol* 70:138–145. doi:10.1007/BF00361541. **Abstract** [PUB] | Knee extensors, voluntary MVC | 21 | EMG → load cell | 38.7 ms | SEM 1.18 ms → between-subject SD 5.41 ms (CV 0.14) [DER §A] | Subject: low (other muscle) |
| 10 | Chandra S, Afsharipour B, Rymer WZ, Suresh NL (2021) "Characteristic Variation of Electromechanical Delay After the Botulinum Toxin Injection in Spastic Biceps Brachii Muscles." *Front Neurol* (2021), doi:10.3389/fneur.2021.789442. **Results ¶ on contralateral side, Fig. 4** [PUB] | Biceps, isometric elbow flexion with a trapezoid ramp at 10% MVC/s; **contralateral arm of stroke patients** | 8 | sEMG and force > 3 SD of baseline held for 25 ms | 25 ms (50% MVC), 45 ms (30% MVC) | ± 12 / 9 ms. Session means varied by ≤ 18% across sessions (about 4.5 / 8.1 ms range) [DER §D]. | Low (patient population, slow ramp) |
| 11 | Lacourpaille L, Hug F, Nordez A (2013) "Influence of passive muscle tension on electromechanical delay in humans." *PLoS ONE* 8:e53159. doi:10.1371/journal.pone.0053159. **Discussion ¶1, Results** [PUB] | Biceps, **electrically evoked** | 10 | Visual onsets, force at 5 kHz | 10.2–17.2 ms across elbow angles | ± 1.4–3.4 ms (level not stated) | Floor only: no voluntary recruitment variance |
| 12 | Lacourpaille L, Nordez A, Hug F (2013) "Influence of stimulus intensity on electromechanical delay and its mechanisms." *J Electromyogr Kinesiol* 23:51–55. doi:10.1016/j.jelekin.2012.06.010. **Abstract** [PUB] | Biceps, electrically evoked | 10 (9 for inter-day) | Ultrasound and force | — | Inter-day CV 6.8–12.5%, SEM < 0.79 ms | Floor only (evoked) |
| 13 | Hug F, Gallot T, Catheline S, Nordez A (2011) "Electromechanical delay in biceps brachii assessed by ultrafast ultrasonography." *Muscle Nerve* 43:441–443. doi:10.1002/mus.21948. **Abstract** [PUB] | Biceps, electrically evoked | 9 | Ultrafast ultrasound | EMD ≈ 10 ms; Dm 5.57 ± 1.37 ms | — | Floor only |
| 14 | Trigili E et al. (2019) "Detection of movement onset using EMG signals for upper-limb exoskeletons in reaching tasks." *J NeuroEng Rehabil* 16:45. doi:10.1186/s12984-019-0512-1. **Results, Table 2** [PUB] | 7 muscles including biceps, reaching in an exoskeleton | 10 | GMM detector on a 300 ms window vs kinematic onset | Detector latency, majority vote: median −0.088 s (IQR −0.101 to −0.057). Biceps-only detector: −0.202 s | Across-subject IQRs only | **Not physiological.** These are algorithm latencies. Context only. |

**Not found or not accessible** (I did not fill these in from memory):
- Howatson 2009 full text, which would give EMD-only CV, ICC, SEM and mean. Northumbria and Kingston repositories gave a socket error, and PubMed was behind a cookie wall.
- Norman & Komi 1979 full text, which would say whether the 13 ms is between-subject or trial-level.
- Cavanagh & Komi 1979 SDs.
- Hug 2011 full text: the HAL mirror blocked the fetch.
- Elbow-flexion-specific numbers in Eilfort 2025, which appear only in a figure.
- Sources checked but not used: Ayala et al. 2014, *J Electromyogr Kinesiol* 24:200 (doi:10.1016/j.jelekin.2013.12.006). It covers hamstring motor time, and its abstract gives only %CV_TE < 10% with no ms values. Cè et al. 2015 (doi:10.1002/mus.24466) covers relaxation EMD, not onset.
- I found **no published source that splits EMG → movement-onset variance into subject, session and trial levels in one design.** Each level above comes from a different study.

## 3. Reasoning per level

**Between-subject (8 → 12 ms)**
- Absolute SDs in voluntary EMD studies range 5.4–13.0 ms, median 10.0 ms [DER §C].
- The elbow-flexion study with a mean closest to ours (Vint 2001, 69–84 ms) gives 8.7–12.9 ms, and its SD CIs reach 18 ms.
- Norman & Komi's kinematic-endpoint value is 13 ms.
- Scaling by CV to a 74.67 ms lead gives 9.4–11.5 ms (Vint) up to 24–27 ms (Norman & Komi, Hopkins) [DER §C]. CV scaling is an assumption: part of the SD is threshold and detection noise that does not scale with the mean.
- Our sim already adds detector error separately (about 2.9 ms per trial, FC r1). The published SDs include their own measurement noise, so they slightly overstate the true-lead SD. This argues against going above about 16 ms nominal.
- 12 ms is the midpoint of the elbow-flexion evidence. Use 8 and 16 as sensitivity bounds, and 20 as a stress case.

**Between-session (6 → 4 ms)**
- The two between-day sources agree on about 2–5 ms:
  - Howatson CV × 74.67 = 2.31–4.85 ms.
  - Almosnino's median SEM of 3.95 ms leaves 2.70–3.55 ms of pure session SD once trial SD is 3–5 ms [DER §D, §F].
- The Almosnino SEM includes trial noise averaged over 3 trials, so 6 ms is above every direct estimate. It stays defensible as a conservative upper bound.
- The session term contributes only σ²/3 to the subject mean, so the 6 → 4 change moves power at 16 subjects by only a few points: 0.821 → 0.838 at 4.9 ms [SYNTHETIC/ANALYTIC §E].

**Trial-to-trial (keep 10 ms, low confidence)**
- Force-endpoint EMD is very repeatable within a session. Hopkins implies about 1.4 ms, and Almosnino implies at most 6.8 ms (median SEM) or 8.3 ms (max SEM) with zero session variance [DER §B, §F].
- A kinematic endpoint (IMU angle onset) and free movement add variability that force studies do not capture. The EMG → motion studies show very large pooled spread and sign reversals in 17–23% of trials (Dieterich, Table 2), though most of that is detection noise.
- The level hardly matters: trial plus detector is 4.5% of subject-mean variance. Trial SD of 1.4 / 20 / 30 ms gives power at 16 subjects of 0.835 / 0.780 / 0.718 [SYNTHETIC/ANALYTIC §E].

**Distribution shape**
- Dieterich reports skewed EMG–motion intervals (q3 − median ≠ median − q1). The sim uses normal offsets.
- A skewed or heavy-tailed trial distribution is a separate, untested risk for the 30 ms hold and miss logic. It was not analysed here.

## 4. Caveats
- Every number from a source is an abstract-level or table-level summary. None of them is the exact quantity we simulate: EMG → IMU elbow-angle onset, with a 1.6× short-burst detector.
- The SD level (subject or trial) is often unstated: Norman & Komi, Vint, Lacourpaille.
- CV transfers (Howatson, and the CV scaling in §C) assume variance scales with the mean.
- The analytic power ignores detector bias (−0.26 / −1.39 ms in FC r1) and uses the nct approximation. It is for ranking cases, not a replacement for the Monte Carlo.
- **SYNTHETIC/ANALYTIC only. Nothing here was validated on real EMG.**

## 5. Files (all in `/workspace/claude_sessions/4_published-variance/`)
- `scripts/derive.py`: all [DER] and [SYNTHETIC/ANALYTIC] numbers. Run with `python3 -E -P scripts/derive.py`.
- `out/derive_out.txt`: its output.
- `scripts/epmc.py`, `scripts/abstracts.py`, `scripts/bydoi.py`, `scripts/xml2txt.py`: Europe PMC retrieval helpers.
- `lit/`: retrieved records.
  - `abs1.txt`, `abs2.txt`, `abs3.txt` (abstracts): Norman & Komi, Cavanagh & Komi, Howatson 2009/2010, Hug, Almosnino, Ayala, Hopkins, Zhou, Vint, Lacourpaille JEK.
  - Full-text XML/TXT from PMC: PMC5296741 (Dieterich), PMC12135682 (Eilfort), PMC2764695 (Almosnino), PMC3537731 (Lacourpaille PLoS), PMC8868127 (Chandra), PMC6440169 (Trigili).
- Compute: one single-process Python run (well within the 2-process limit). No shell call ran over 5 minutes.
