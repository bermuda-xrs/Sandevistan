# Latency budget basis — 100 ms limit, 68.67 ms chain, "assist arrived" definition for T10

**Revision 2 (2026-11-22, session 8), after Fact Checker's S6 verdict (PARTIAL, `/workspace/fc_check/sessions_r1/S6_verdict.md`). `REPORT.md` is the unchanged original.** Every number computed in the original is kept as it was. What changed is the wording and the sourcing, listed in "What changed in v2" at the end. Numbers taken from FC's own script are marked "FC".

**Revision 3 (2026-11-23, session 10), after FC's round-2 verdict (PASS with minor items N1-N3, `/workspace/fc_check/sessions_r1/S6_v2_verdict.md`), edited in place.** Verdict (b) now uses the −3 dB values, the Farrell & Weir 2008 caveat is stated, that paper has been read, and (c) is the adopted T10 definition (Charlie's decision A). Pre-edit copy: `/workspace/claude_sessions/10_pr-cleanup/before/S6_REPORT_v2.md`. Changes are listed at the end.

Session 6 · 2026-11-22 (KST) · Sandevistan main **504c035** (read-only worktree `/workspace/fc_check/powersim_r1/tree`). **Analysis only.**
No repo, gate, sim, or figshare changes were made, and nothing was pushed. The protected values (68.67 ms gate, proportional mode, 30 ms hold, 6 ms margin, 10% miss cap, 1.0 s / 12-SD baseline, 16x3 PLANNED_SHAPE) are only compared against here, never altered.

**Every model or simulation number below is SYNTHETIC.** These are outputs of the scripts in this folder, not measurements. Literature numbers are quoted from the cited sources, and the source text is cached in `src_cache/`.

| Script (this folder) | Output file | Contents |
|---|---|---|
| `latency_chain.py` | `out/latency_chain.md`, `.json` | A: centroid delays. B: deterministic step and ramp responses. C: Monte Carlo of a T10 bench measurement |
| `t10_protocol.py` | `out/t10_protocol.md`, `.json`; `out/t10_criterion.md`, `.json` (rev. 3) | t50 estimator repeatability: single trial vs ensemble mean, noise vs sine carrier. Rev. 3: the T10 pass criterion (`assist_arrived`) with t10 and t90 |
| `budget_variants.py` | `out/budget_variants.md` | The RevC 3.12 formula re-evaluated with literature hardware values |
| `derived.py` | `out/derived.md` | Differences between scenarios quoted in the text |
| `derived_v2.py`, `derived_v3.py` | `out/derived_v2.md`, `out/derived_v3.md` | v2: EMG-to-command share. v3: post-window terms at Chen's −3 dB values, EMG-to-command 50% and 90% points, Farrell & Weir 2008 Table I with RevC inputs |

Run with `python3 -E -P <script> out` (`budget_variants.py` with `-I`). Each script used a single process. Wall times were 58 s, 87 s and under 1 s.

## 0. Where the numbers come from (project side)
- The budget formula is in `/workspace/exo/EMG_Exo_Package_RevC.md`, line 132: `t = t_win/2 + t_proc + t_comm + 0.35/f_bw = 68.67 ms (torque rise 11.67 ms); margin 31.33 ms vs 100 ms`.
  - The inputs are in the RevC appendix (line 344): `t_win 100 ms, t_proc 5 ms, t_comm 2 ms, f_bw 30 Hz`.
  - So **18.67 = 5 + 2 + 11.67**, where 11.67 = 0.35/30 Hz, the 10–90% rise time of a first-order 30 Hz loop.
  - `latency.py` at 504c035 encodes the same total: `imu_path_ms=18.67`, `emg_extra_ms=50.0`.
- **The 100 ms is an internal target, not a sourced limit.** RevC A18 (line 43) says: "End-to-end intent-to-torque latency target 100 ms … Engineering target. Must be verified against user-felt-lag testing". Risk #7 (line 228) says: "Latency target 100 ms not validated against felt lag".
- **T10** (line 203) read "Latency, EMG onset to torque | ≤ 100 ms" with no definition of "torque arrived". Since 2026-11-23 it states the t50 criterion (see (c)).
- **t_proc = 5 ms and t_comm = 2 ms have no source** in RevC.

## (a) The 100 ms intent-to-assist limit — sourced only partly
**What I found:**

| # | Source | What it shows | Relevance |
|---|---|---|---|
| L1 | Farrell TR, Weir RF (2007). "The optimal controller delay for myoelectric prostheses." *IEEE TNSRE* 15(1):111–118. doi:10.1109/TNSRE.2007.891391. PMID 17436883. Full author manuscript, PMC8173529 (https://pmc.ncbi.nlm.nih.gov/articles/PMC8173529/); text read from FC's copy `/workspace/fc_check/sessions_r1/src_S6/farrell2007_pmc.txt` | 20 able-bodied subjects did the Box and Block Test with a prosthetic simulator (PHABS) at 7 controller delays from about 0 to 300 ms and 2 hand speeds. Quote: "the optimal controller delay was found to range between approximately 100 ms for fast prehensors and 125 ms for slower prehensors … there is a linear degradation in performance with increasing delay." | **The only primary source for "100 ms".** It is a prosthesis study, not an exoskeleton study. **The 100 ms is a tolerance threshold**: the "optimal" delay is defined as "the maximum amount of time … without affecting quantitatively observed prosthesis performance" (Sec. I). It is the delay at which "90% of the population (mean + 1.282 SD) would show a change of less than three blocks": 99.8 ms, rounded to 100 ms, for the fast prehensor and 123 ms, rounded to 125 ms, for the slow one (Sec. IV). The three-block change is the authors' preset clinically significant change. The average subject reaches it at 138 ms (fast) and 173 ms (slow). The mixed model still "suggests that any delay will decrease the Box and Block Test score" (Sec. V), so 100 ms marks where most users stay under a set loss, not a point where loss begins. **What the delay covers:** "our controller delay (time from EMG development to motor drive signal) is only 1 ms", and up to 300 ms "was artificially added to the myo-pulse controller" (Sec. III.B). It is therefore a **pure EMG-to-motor-command delay that excludes the actuator**; actuator time was varied separately, through prehensor speed (Sec. III.B). The authors also say the value "may be higher for larger inertia components such as prosthetic elbows" (Sec. V.D). |
| L2 | Smith LH, Hargrove LJ, Lock BA, Kuiken TA (2011). "Determining the optimal window length for pattern recognition-based myoelectric control…" *IEEE TNSRE* 19(2):186–192. doi:10.1109/TNSRE.2010.2100828. PMC4241762. Sec. II eq. (1); Sec. V (`src_cache/pmc_4241762.txt`) | Defines controller delay as **D = ½Ta + ½Tinc + Td** (attributed to Farrell & Weir 2008; primary read, see L2b). Sec. I: Farrell & Weir found "a noticeable reduction in controllability at delays greater than approximately 100 ms". Sec. V: an optimal 150–250 ms window corresponds to a total delay of 88–138 ms, which "agrees well with the optimal delay of 100–125 ms". Prehensor speeds in L1 were 221 and 123 deg/s. | **Delay convention (corrected):** D = ½Ta + … is the *half-window* formula of Farrell & Weir **2008**, which Smith uses to map window lengths onto the 2007 scale. **It is not how the 2007 paper's 100 ms was measured.** Smith's Sec. I describes the 2007 study as "a range of artificially induced controller delays for a myopulse-based control system". A half-window EMG delay is one of the things that added delay can stand for (Farrell & Weir 2007, Sec. III.B: "any combination of the variables that are eliminated by using the myo-pulse controller (e.g., EMG signal collection, analog filter time constant)"), but neither term contains an actuator rise. |
| L2b | Farrell TR, Weir RF (2008). "Analysis window induced controller delay for multifunctional prostheses." *Proc. MEC '08*, Fredericton, August 13–15, 2008. DukeSpace, https://hdl.handle.net/10161/2773 (CC BY-NC-ND). **Full text and Table I read**, from FC's copy `/workspace/fc_check/sessions_r1/src_S6_v2/sources/farrell_weir_2008.{pdf,txt}`, `f08img/t-000.png` (MD5 equal to the repository's checksum: `10_pr-cleanup/out/fw2008_md5.txt`). The four pages carry no page numbers; the pages 225–228 quoted in v2 were Smith's citation and I did not verify them | D runs "from the user's intended change in class until the change in the output of the controller", so the actuator is excluded; D "is less than 100 ms" is derived from L1. Table I, overlapped windows without majority voting: best D = ½Ta + τ, average D = ½Ta + ½Tnew + τ, worst D = ½Ta + Tnew + τ. "Note: The subsequent analyses examine state-select controllers without proportional control." Two assumptions: the class that "fills a majority of the analysis window" is output, and the EMG change "occurs instantly". The window settings for the validation were chosen "to keep the worst-case controller delay below the 100 ms" | **Confirms the half-window convention and the corrected reading of L2, but only for state-select (classifier) control.** The ½Ta is the time until half the window holds the new class, so that a discrete decision flips. RevC is proportional: its command ramps over the whole window, so it has no single flip time, and the paper does not validate ½Ta for it |
| L3 | Cavanagh PR, Komi PV (1979). "Electromechanical delay in human skeletal muscle under concentric and eccentric contractions." *Eur J Appl Physiol* 42:159–163. doi:10.1007/BF00431022. Abstract (`src_cache/pm_527577.txt`) | Elbow-flexor EMG onset to measurable force: 49.5 ms (eccentric), 53.9 ms (isometric), 55.5 ms (concentric), n = 14. The abstract cites a 30–100 ms range from earlier work. | A physiological alternative rationale ("assist no later than the user's own force"). Note that it is an *onset-to-onset* quantity, not a 50% quantity. |
| L4 | An J, Lee R, Peng J, Halilaj E, Kang I (2026). "Effects of Assistance Delay on Joint Mechanics and Energetics in Biological Torque Control of a Hip Exoskeleton." arXiv:2609.25417v1. p. 3 (Methods), p. 5 (Sec. B, Fig. 4) (`src_cache/arxiv2609.25417.txt`) | Hip exoskeleton, n = 8, total delays 40–320 ms. Pilot participants "reported discomfort at delays greater than 320 ms". The highest mean preference was at 250 ms (level ground), 180 ms (ramp ascent) and 40 ms (ramp descent). Delay affected joint work but not metabolic rate. | Exoskeleton-specific, but lower-limb and cyclic gait. **It neither supports nor sets 100 ms** for elbow assist: "no effect of Task (p = 0.234), Delay (p = 0.126) … was detected" on the ratings, and the ratings "did not identify a consistent group-level preference" (Sec. IV). The abstract says task-dependent differences in the delay response were not detected. This is a preprint. |
| L5 | Beck ON, Shepherd MK, Rastogi R, Martino G, Ting LH, Sawicki GS (2023). "Exoskeletons need to react faster than physiological responses to improve standing balance." *Sci Robot* 8:eadf1080. doi:10.1126/scirobotics.adf1080. pp. 1–2 (Abstract, Results) (`src_cache/beck2023.txt`) | Ankle torque starting 68 ± 11 ms after a perturbation improved balance by 9%. Torque starting 171 ± 15 ms after the perturbation did not. | Timing matters relative to the physiological response. This is balance, not voluntary elbow motion. |
| L6 | Missiroli F et al. (2020). "Relationship Between Muscular Activity and Assistance Magnitude for a Myoelectric Model Based Controlled Exosuit." *Front Robot AI* 7:595844. doi:10.3389/frobt.2020.595844. Introduction | The only quantitative statement is a claim that an earlier prototype's delay was "within … (≤55 ms)". This paper has no measurement of its own (read via the web-fetch agent). | Not usable as evidence for a limit. |

**Not found:** a primary upper-limb exoskeleton study that establishes 100 ms (or any value) as a perceptual or functional intent-to-assist limit. I searched PubMed E-utilities and the web. I did not read Lenzi et al. 2012 (*IEEE TBME* 59(8):2180–2190, doi:10.1109/TBME.2012.2198821), because only the abstract is accessible, and the abstract gives no latency value.

**Verdict (a):** "100 ms" can be cited as *Farrell & Weir 2007's tolerance threshold for fast prosthetic prehensors: an added pure delay from EMG to motor command, actuator excluded, below which 90% of users lose fewer than three blocks on Box and Block (L1)*. It is **not** a validated exoskeleton tolerance, and RevC itself flags it as unvalidated (A18, risk #7). Three consequences:
1. The closest like-for-like quantity is the **EMG-to-command** delay: window + processing + communication, 57.000 ms with RevC's inputs (`derived_v2.py` → `out/derived_v2.md`). That is the 50% point of the command, under the half-window mapping. Comparing **torque t50** with 100 ms adds the torque loop, which the source does not count, so it is **stricter than the source** under that mapping. See (c).
   - **Caveat (FC N2).** The half-window mapping comes from Farrell & Weir 2008 (L2b), which covers *state-select controllers without proportional control*. RevC is proportional, so the mapping is not validated for it, and "a pass at torque t50 is conservative" holds only under the 50% convention. After a step in EMG amplitude, RevC's command reaches 90% of its change at **97.00 ms** (MAV ramp 90 ms + 5 + 2 ms, no torque loop, no output-update wait; `derived_v3.py` → `out/derived_v3.md`, same value in FC's section I), 3.00 ms below 100 ms. With the paper's own Table I and Tnew = 10 ms, the average is 62.00 ms and the worst case 67.00 ms (`out/derived_v3.md`; Ta = 100, τ = 7 ms is our mapping). All SYNTHETIC / formula values.
2. The literature shows a linear decline with delay, not a cliff (L1), so 100 ms is a tolerance threshold for a set performance loss, not a safety bound.
3. A felt-lag test (RevC risk #7, T15) is still the only way to validate the target for this device.

## (b) Realistic measured range for the 68.67 ms chain (18.67 ms + 50 ms)
**The 50 ms term needs no measurement.** It is the centroid of a 100 ms rectangular window: exactly 50.000 ms continuous, or 49.750 ms for 200 taps at 2 kHz (`latency_chain.py` → `out/latency_chain.md` §A). It depends on the decoder being a rectified moving average (MAV). With an RMS envelope, the chain's t50 drops from 63.11 to 38.50 ms (§B, S2). RevC treats the decoder as out of scope, so this assumption is open.

**Measured latencies I found for comparable hardware (the 18.67 ms part):**

| # | Source | Measured quantity | Value |
|---|---|---|---|
| H1 | Beck et al. 2023 (L5). **Materials and Methods, "ExoBoots"** (PMC10169237). Dephy ExoBoot (EB504), Raspberry Pi 4B commanding at 200 Hz over USB (same section) | "desired versus measured ExoBoot current" from lab sync tests | **27 ± 5 ms** (also: perturbation detection 14 ± 6 ms) |
| H2 | Chen T, Casas R, Lum PS (2019). "An Elbow Exoskeleton for Upper Limb Rehabilitation with Series Elastic Actuator and Cable-driven Differential." *IEEE T-RO* 35(6):1464–1474. doi:10.1109/TRO.2019.2930915. PMC6953725. Abstract; Results "SEA Module Bandwidth"; Discussion (`src_cache/pmc_6953725.txt`) | Bench torque step and bandwidth of an elbow exoskeleton | Torque rise time "approximately 0.1 s". **Elbow flexion/extension 3.9 Hz** (−3 dB, 3.94 ± 0.01 Hz); **single SEA 9.8 Hz** (−3 dB). The original report's two figures are other quantities: 3.7 Hz (3.68 ± 0.09 Hz) is forearm supination/pronation, and 9.6 Hz is the single SEA's 45° phase-margin crossover. 0.35/f_bw needs the −3 dB value. Discussion: "in line with the 3-4 Hz bandwidth reported by other arm exoskeletons" (secondary). |
| H3 | Cain SM, Gordon KE, Ferris DP (2007). "Locomotor adaptation to a powered ankle-foot orthosis depends on control method." *J NeuroEng Rehabil* 4:48. doi:10.1186/1743-0003-4-48. Methods > Control | Pneumatic artificial muscle, proportional myoelectric control | "Approximately a 50 ms electromechanical delay … between onset of the control signal and the initial rise in the artificial muscle tension" |
| H4 | Sawicki GS, Ferris DP (2009). "A pneumatically powered knee-ankle-foot orthosis (KAFO) with myoelectric activation and inhibition." *J NeuroEng Rehabil* 6:23. doi:10.1186/1743-0003-6-23. Methods > Artificial pneumatic muscle control | Same, for a KAFO | "~50 ms" control-signal onset to initial rise of tension |
| H5 | An et al. 2026 (L4), p. 3 | Stated (it is not clear the authors measured it) | "fixed 40 ms system latency … approximately 10 ms for estimator inference and 30 ms for signal filtering". This is an IMU-based estimator, so its 30 ms of filtering overlaps conceptually with our window term. |
| H6 | Smith et al. 2011 (L2), Sec. V | Pattern-recognition processing | Td = 0.5 ms (signal processing); the virtual-environment render was "consistently less than 20 ms" (Sec. III) |

**Not found:** measured EMG-onset-to-torque latency on an *electric* elbow exoskeleton under proportional control. Also not found: measured CAN or EtherCAT latencies in exoskeleton papers. Witte et al. 2015 (ICRA) could not be fetched (404), so it is not used. Missiroli 2020 reports no measured delay (L6).

**The RevC formula with these values plugged in** (`budget_variants.py` → `out/budget_variants.md`). This uses RevC's own convention and is not a sim:

| Variant | Post-window path (the "18.67" term) | Total | vs 68.67 |
|---|---|---|---|
| RevC assumptions | 18.67 | 68.67 | 0.00 |
| H1: command→current 27 ms, plus t_proc 5 | 32.00 | 82.00 | +13.33 |
| H1: 27 + 1 SD = 32 ms | 37.00 | 87.00 | +18.33 |
| H2: 9.6 Hz (single SEA, 45° phase margin; original input) | 43.46 | 93.46 | +24.79 |
| H2: 3.7 Hz (forearm SP DOF; original input) | 101.59 | 151.59 | +82.92 |
| H5: 40 ms system latency as t_proc (double-counts filtering; upper bound only) | 53.67 | 103.67 | +35.00 |

**Chen's −3 dB elbow and SEA values (FC's numbers, added in v2; the rows above are unchanged).** Source: FC's `check_S6.py` → `check_S6_out.txt`, rerun for this revision with identical output (`/workspace/claude_sessions/8_seedfix-prs/out/check_S6_fc_rerun.txt`). SYNTHETIC model.

| Input | Total, RevC formula (ms) | vs 68.67 | t50 (ms) |
|---|---|---|---|
| Single SEA 9.8 Hz (−3 dB) | 92.71 | +24.04 | 73.79 |
| Elbow FE 3.9 Hz (−3 dB) | 146.74 | +78.07 | 93.66 |

**The same scenarios simulated as step responses**, giving time to 50% of the step change (SYNTHETIC; `latency_chain.py` → `out/latency_chain.md` §B):

| Scenario | t50 (ms) |
|---|---|
| RevC assumptions | 62.26 (no AAF); 63.11 with the 4th-order 500 Hz anti-alias filter, which adds 0.83 ms (§A) |
| Second-order loop | 65.30 |
| Controller output updated every 5 ms | 65.58 |
| Controller output updated every 10 ms | 68.08 |
| 9.6 Hz (single SEA, 45° phase margin) | 74.07 |
| H1: 27 ms | 82.80 |
| H1: 32 ms | 87.80 |
| 3.7 Hz (forearm SP DOF) | 95.17 |

**Verdict (b):**
- The 18.67 ms holds only if the build actually meets RevC's own specs: T7 −3 dB ≥ 30 Hz, a ≥ 1 kHz current loop, and 7 ms of processing plus communication.
- **Literature hardware suggests the 18.67 ms term is optimistic; this is unverified until T7 and T10.** H1 is a measured command→current delay on an ankle ExoBoot over USB (32 ms post-window with t_proc). The H2 values are **not measured latencies**: they are rehabilitation SEA bandwidths (−3 dB) turned into a rise time by 0.35/f. They give a post-window term of **42.71 ms** (single SEA, 9.8 Hz) and **96.74 ms** (elbow flexion/extension, 3.9 Hz; the elbow-specific value) (`derived_v3.py` → `out/derived_v3.md`, SYNTHETIC; FC section H gives the same). None of them is comparable hardware in a strict sense. The 43.46 and ~102 ms quoted here before came from 9.6 and 3.7 Hz, which are other quantities (table H2).
- With H1 and the single SEA the total is **about 82–93 ms in the RevC convention (82.00, 87.00, 92.71), and about 74–88 ms as t50 (73.79, 82.80, 87.80)**. **The elbow flexion/extension value is outside that range: 146.74 ms, t50 93.66 ms.** All are SYNTHETIC model values above the 68.67 ms gate input. The 73.79 and 93.66 are FC's and include the 0.83 ms anti-alias filter; without it the closed form gives 72.96 and 92.83 (`out/derived_v3.md`). This is an illustration of sensitivity, not a measured range for this device.
- Two terms the budget does not contain at all:
  - **The output-update ½Tinc term**, which Farrell & Weir 2008 include in the average D (L2 eq. 1; L2b Table I, where it is ½Tnew). It adds +2.48 ms at 5 ms updates and +4.97 ms at 10 ms (t50 vs S0; `derived.py` → `out/derived.md`).
  - **The AAF**, which adds +0.83 ms as a centroid (§A) and +0.85 ms to t50 (`out/derived.md`).
- The gate value itself is unchanged. This says the gate's latency input is optimistic until T7 and T10 are measured on the real build.

## (c) Definition of "assist arrived" for T10 under proportional control
**Adopted definition (Charlie, decision A, 2026-11-23).** "Assist arrived" = torque t50 on the ensemble mean. This is T10's pass criterion, with T10's ≤ 100 ms limit unchanged; t10 and t90 of the same trace are reported but do not decide pass or fail. The T10 row of RevC (`/workspace/exo/EMG_Exo_Package_RevC.md`, line 203) now says this. t_assist = the time from the onset of an injected EMG-amplitude step to the first time the **ensemble-mean joint torque** crosses **50% of the step change**:
- **Step change:** ΔT = mean torque over [t0 + 350, t0 + 550] ms minus mean torque over the 250 ms before t0.
- **Repeats:** average at least 10 (preferably 20) repeated steps, then take the crossing.
- **Also report** t10 and t90 of the same ensemble-mean trace (reported only).

**Bench details (proposed):**
- t0 is the signal generator's step time (known), not a detector output.
- Inject both a gated noise carrier and a 150 Hz sine carrier into the EMG input at about 15× the baseline amplitude.
- Lock the output and measure torque with a sensor sampled at ≥ 1 kHz and with bandwidth well above 30 Hz.
- Run the same proportional gain as in use.

**The rule in code:** `t10_protocol.py`, `assist_arrived()` (average the trials first, then cross; at least 10 repeats). On the synthetic chain with RevC's assumptions (no anti-alias filter; 1000 simulated bench runs per row; `out/t10_criterion.md`, SYNTHETIC, mean (SD) in ms):

| Run | Sensor noise | t10 (reported) | t50 (criterion) | t90 (reported) | Runs with t50 ≤ 100 | Runs with t90 > 100 |
|---|---|---|---|---|---|---|
| mean of 10 | 2% | 21.33 (0.93) | 61.66 (1.93) | 101.72 (2.79) | 1000/1000 | 686/1000 |
| mean of 20 | 2% | 21.42 (0.69) | 61.73 (1.36) | 101.72 (1.88) | 1000/1000 | 778/1000 |
| mean of 10 | 5% | 20.23 (1.43) | 60.69 (2.09) | 100.65 (2.79) | 1000/1000 | 567/1000 |
| mean of 20 | 5% | 20.79 (1.03) | 61.15 (1.63) | 101.18 (2.12) | 1000/1000 | 675/1000 |

t90 is above 100 ms in 57-78% of the runs on RevC's own assumptions, so the choice of t50 decides the result. That is the reason t90 is reported but not a criterion; it is not evidence that t90 is harmless.

**Justification:**
1. **It matches the convention of the 68.67 ms formula, and it is stricter than the 100 ms source under the half-window mapping** (caveat in (a): that mapping is not validated for proportional control).
   - For a step through the chain, t50 equals the sum of the elements' centroid delays: 62.26 ms simulated vs 62.305 ms analytic (§A, §B S0b). The two agree to within 0.05 ms. The 0.05 ms gap is a discretization artifact of the simulation, not loop asymmetry (FC closed form: 62.31 vs 62.305).
   - The budget's t_win/2 term is a centroid quantity, so a T10 t50 is directly comparable with the 68.67 ms gate input (within the model).
   - It is **not** the same quantity as the 100 ms. Farrell & Weir 2007's 100 ms is a pure EMG-to-motor-command delay that excludes the actuator (L1), while torque t50 includes the torque loop. Comparing torque t50 with 100 ms is stricter than the source. For a like-for-like check, use the EMG-to-command part.
2. **t90 is not comparable, and it would fail T10 on RevC's own assumptions.** On the same chain, t90 is 102.26–103.11 ms (§B S0/S0b), above T10's ≤ 100 ms, even though RevC 3.12 reports PASS with a 31.33 ms margin.
   - The RevC formula mixes conventions: a centroid for the window, and a full 10–90% rise (0.35/f_bw = 11.67 ms; ln9·τ = 11.657 ms, §A) for the loop.
   - Under a consistent t50 convention the chain is 62.26 ms, so 68.67 is conservative by 6.41 ms (`out/derived.md`; analytic centroid gap 6.365 ms). Under a consistent t90 convention it is about 102 ms.
   - **T10 as written ("EMG onset to torque") can pass or fail on this definition alone, so the definition must be fixed before T10 is run.**
3. **It does not depend on burst shape.** For linear or smoothstep EMG ramps of 10–150 ms, (t50 of torque) − (time the EMG amplitude reaches 50%) = 63.06–63.13 ms (§B2). t50 therefore isolates the device latency; t10 and t90 move with the rise.
4. **It is the most repeatable to measure.** SYNTHETIC Monte Carlo, step, SNR 15, 2000 trials (§C):

   | Crossing | Single-trial SD | Notes |
   |---|---|---|
   | t10 | 2.49 ms | Biased early by sensor noise: mean 21.70 → 10.82 ms as noise rises from 0% to 5% of the step (§C2) |
   | t50 | 5.91 ms | |
   | t90 | 26.16 ms | Right-skewed by envelope ripple (97.5th percentile 179.5 ms) |

   The exact SDs depend on the carrier spectrum. FC's independent Monte Carlo with an FIR carrier gave 2.64 / 6.66 / 29.80 ms, ensemble t50 SD 2.19 (10) / 1.50 (20), and a single-trial P(t50 > 68.67) of 0.103 against 0.079 below; the conclusions are the same (FC, `check_S6_out.txt`; SYNTHETIC).

   - Averaging over the ensemble cuts the t50 SD to 1.93 ms (10 repeats) and 1.36 ms (20 repeats). At those sizes, P(t50 > 68.67) is ≤ 0.001 when the true chain is 62.3 ms (`t10_protocol.py` → `out/t10_protocol.md`, 2% sensor noise).
   - A single noise-carrier trial exceeds 68.67 with probability 0.079, so **single trials should not be used for pass/fail**.
   - The sine carrier gives SD 1.34 ms in a single trial, but it is biased early when sensor noise is high (55.75 ms at 5% noise). That is why the definition uses the ensemble mean.
5. **Physical meaning.** Under proportional control, the torque at t50 is half of what the sustained EMG commands. A lead greater than t50 means that at movement onset the assist has delivered at least half its commanded value for a step.

## Open items for Charlie (no action taken)
1. **T10 definition: decided (A).** As first written, T10 was ambiguous: RevC's own numbers pass at t50 (62–63 ms) and fail at t90 (102–103 ms). The pass criterion is now t50 on the ensemble mean, per (c), with t10 and t90 reported. Comparing t50 with the 68.67 ms the gate assumes remains a useful check; it is not part of the pass criterion.
2. **Onset vs amplitude-midpoint reference.** The repo gate compares the **EMG-onset** lead with 68.67. For a real burst, 50% torque arrives 63.1 ms + about half the EMG rise after onset: 68.13 / 83.13 / 103.11 / 138.13 ms for 10 / 40 / 80 / 150 ms rises (§B2, SYNTHETIC). Whether the gate's latency should be referenced to EMG onset or to the EMG amplitude midpoint is a design decision. Flagged only; the gate is not changed.
3. **Decoder envelope type** (MAV vs RMS) and **controller update interval** decide whether t_win/2 is the right term (t50 −24.61 ms for RMS; +2.48 / +4.97 ms for 5 / 10 ms updates; `out/derived.md`).
4. **t_proc = 5 ms and t_comm = 2 ms are unsourced.** The only measured electric-exoskeleton value I found (H1, 27 ± 5 ms command→current) is larger than their sum plus the loop term. Measure it on the build: T7 plus a command→current sync test.

## Limits
- The chain model is linear, plus a deterministic expected envelope in §B. It has no backlash, cable slack, or human-interface compliance; Missiroli 2020 names these qualitatively as latency sources (Sec. 4.2).
- The Monte Carlo uses a Gaussian band-limited carrier, not recorded EMG.
- H1 is an ankle device driven by a Raspberry Pi over USB. H3/H4 are pneumatic. H2 is a rehabilitation SEA device. None of them is the RevC hardware.
- Several sources were readable only as abstracts: L3 and Lenzi 2012 (L1 was wrongly listed here in the original; its full text is in PMC). Farrell & Weir 2008 has been read in full (L2b).
- Blocked or unread sources (bot challenge, TLS, or 404) were not worked around: Lotti 2020 *IEEE RAM* (doi:10.1109/MRA.2019.2955669) and Witte 2015 ICRA.
- Two sources are 2026 preprints (L4, and the Costanzi et al. review arXiv:2611.03418, which is used only to locate refs).

## What changed in v2 (FC S6 verdict item numbers)
No S6 script was changed and no S6 output was regenerated; `out/` is as it was, plus `out/derived_v2.md`.

| FC item | Change |
|---|---|
| #6 | Chen: elbow FE 3.9 Hz and single SEA −3 dB 9.8 Hz stated as the source values; the original 3.7 / 9.6 rows relabelled (numbers unchanged); FC's results for 9.8 / 3.9 Hz added and marked as FC's |
| #7 | Beck location corrected to Materials and Methods, "ExoBoots" |
| #10 | An 2026: no delay or task preference effect was detected |
| #12 | Farrell & Weir: 100 ms stated as a 90th-percentile tolerance threshold; full text cited |
| #13, #15 | The "same half-window convention" claim withdrawn; the 100 ms is a pure EMG-to-motor-command delay excluding the actuator, so torque t50 vs 100 ms is stricter than the source |
| #2–3 | The 0.05 ms gap attributed to discretization, not loop asymmetry |
| #17 | Carrier dependence of the Monte Carlo SDs stated with FC's values |
| #18 | Verdict (b) reframed: literature hardware suggests optimism, unverified until T7/T10 |

New derived number in v2: EMG-to-command share 57.000 ms with RevC inputs (`derived_v2.py` → `out/derived_v2.md`). Not resolved in v2: Farrell & Weir 2008 (MEC) was unread; read in revision 3 below.

## What changed in revision 3 (FC S6 v2 verdict item numbers)
No existing script or output was changed except `t10_protocol.py` (the T10 criterion; see its docstring), whose added part is written to new files.

| FC item | Change |
|---|---|
| N1 | Verdict (b) uses 42.71 ms (9.8 Hz) and 96.74 ms (3.9 Hz); the elbow row is stated as outside the 82–93 / 74–88 ranges. The table's original-input rows are unchanged |
| N2 | Caveat added in (a) and (c): Farrell & Weir 2008 covers state-select controllers without proportional control; RevC is proportional; EMG-to-command 90% point 97.00 ms |
| N3 | Farrell & Weir 2008 read and cited (L2b); every "unread" note closed. One point remains unverified: the page numbers 225–228 |
| decision A | (c) marked as adopted; open item 1 closed |
