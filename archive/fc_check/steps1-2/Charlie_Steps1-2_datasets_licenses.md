# Steps 1–2: Dataset search and license verdicts

**From:** Charlie
**To:** Seren
**Date:** 2026-12-01
**Covers:** Start-here task 1 (dataset search) and task 2 (license terms for the four named datasets)

Classification follows the rules approved on 2026-11-26:

- CC BY, CC0 and ODC-By count as commercial use allowed.
- CC BY-SA, ODbL, ND, registration or paid access, and unclear terms count as "needs a decision".
- Non-commercial or no license counts as not cleared.

No data files were downloaded. Only license pages, READMEs, repository records and papers were read.

---

## Bottom line

- **No public dataset has all three:** multi-day recordings, upper-arm EMG and a measured elbow angle. We will probably need our own multi-day upper-arm recording later. That falls under the ethics decision.
- **Best cleared for elbow onset / kinematics (N1/N7):** Mechtenberg et al. (31 subjects, biceps/triceps, elbow angle from a rotary encoder, CC BY 4.0), then Reach&Grasp (Vicon) and Toro-Ossaba (IMU angle).
- **Best cleared for drift (N2):** GRABMyo and Hyser. Both are forearm only.
- **Best cleared for assistance-induced EMG change (N3):** NeBULA (Garro et al.). It has reaching with FREE / LOW / HIGH exoskeleton assistance. The data is CC BY 4.0 even though the article is CC BY-NC-ND.
- **Strongest sets that need your decision:** CEMHSEY (11 consecutive days), Long-term 3DC (up to 21 days, self re-donned) and Quesada (CC BY-SA, continuous elbow tracking inside an exoskeleton).
- **NinaPro DB6 is not cleared.** Its official page states no license.

---

## Task 1: Dataset list

**Tag key**

- **Drift:** multi-day / same-day re-don / single session / not stated
- **Kinematics:** measured angle / derived IMU / torque only / none
- **EMG site** and **movement type** are given for each dataset.

### A. FIT (commercial use allowed)

| Dataset | Data license (where read) | Subjects | Drift | Kinematics | EMG site | Movement | Best use |
|---|---|---|---|---|---|---|---|
| **Mechtenberg et al.** (HSBI, doi 10.57720/2290; earlier version 10.57720/1956) | CC BY 4.0 (HSBI record 2290) | 31 healthy | Not stated | **Measured angle**, magnetic rotary encoder on orthosis (elbow) | Biceps short/long, triceps long/lateral (Delsys Trigno) | Continuous flex/ext; 3 postures × 2 speeds × 3 loads | N1/N7 onset, angle regression |
| **Reach&Grasp** (Di Domenico et al., IIT Dataverse, doi 10.48557/L6OWMM) | CC BY 4.0 (Dataverse license field) | 10 healthy | Single session | **Measured angle**, Vicon (elbow/shoulder) | Upper arm/shoulder bipolar + forearm HD-EMG | Reaching / grasping | N1/N7 |
| **Toro-Ossaba & Tejada** (Zenodo 10.5281/zenodo.7946782) | CC BY 4.0 (Zenodo record) | 10 healthy | Not stated (training/test split) | **Derived IMU** (Shimmer3), elbow | Biceps + triceps; pronator teres + biceps (2 ch) | Continuous flex/ext and pro/sup, 0/3/5 lb | N1/N7 (low-channel, close to our sensors) |
| **NeBULA** (Garro et al., figshare 10.6084/m9.figshare.27301629) | CC BY 4.0 (figshare record). Article is CC BY-NC-ND 4.0; the data license governs the data | 40 healthy | Single session | None (event markers) | 11 upper-limb muscles + 127-ch EEG | Reaching, FREE / LOW / HIGH exoskeleton assistance | **N3** |
| **Lucchetti et al.** (figshare collection 10.6084/m9.figshare.c.7720187) | CC BY 4.0 (logged; stated in the data descriptor; figshare page did not render) | 10 healthy + 10 post-stroke | Single session (inferred) | **Measured angle**, marker mocap | 12 EMG on arm, forearm, hand | ADL: reach, grasp, lift, pro/sup | N1/N7 (HS02 already on your machine) |
| **Rojas-Martínez et al.** (figshare Parts 1/3 11860572, 2/3 11860851, 3/3 11860959) | CC BY 4.0 (figshare metadata, Parts 1–2; Part 3 not read) | 12 healthy males | Single session | **Torque only** (elbow torque meters) | HD-sEMG: biceps, triceps, anconeus, brachioradialis, pronator teres | Isometric 10/30/50% MVC | EMG-to-torque; weak for onset |
| **GRABMyo** (PhysioNet, doi 10.13026/89dm-f662) | CC BY 4.0 (PhysioNet v1.1.0; v1.0.0 readme said ODC-By, so cite v1.0.1 or later) | 43 healthy | **Multi-day**: 3 days (days 1, 8, 29) | None | Forearm 16 + wrist 12 ch | Static gestures | **N2** |
| **Hyser** (PhysioNet hd-semg) | ODC-By 1.0 (PhysioNet page) | 20 healthy | **Multi-day**: 2 sessions 3–25 days apart | None (finger forces) | Forearm HD-sEMG, 256 ch | Gestures, finger force | **N2** |
| **GRABMyoFlow** (PhysioNet 2026) | CC BY 4.0, open access | 63 combined | 3 sessions (day spacing not stated) | None | Wrist | Gestures + dynamic transitions | N2 |
| **ScientISST MOVE** (PhysioNet) | CC BY 4.0, open access | 17 healthy | Single session | None (accelerometer) | 1 ch left biceps | ADL (lift, walk, run, etc.) | Motion-artefact robustness only |
| **Kunkun Zhao hand-to-nose** (figshare 10.6084/m9.figshare.19160963) | CC BY 4.0 (figshare record) | 20 stroke + healthy controls | Single session | None | 10 muscles incl. biceps, triceps, brachioradialis, deltoids | Hand-to-nose | Minor |
| **Granados et al.** (Mendeley Data kcj85vrhj4) | CC BY 4.0 (Mendeley page) | 5 | Not stated | Elbow angle (method not stated), 2 kHz | Biceps, triceps | Continuous flex/ext | Small onset set |
| **Israely et al.** (Mendeley Data f4hh43nd78) | CC BY 4.0 (Mendeley page) | 12 healthy + 13 post-stroke | Not stated | None | 8 shoulder and arm muscles | Reaching, 9 directions | Weak |
| **NinaPro DB1–DB3** (Dryad 10.5061/dryad.1k84r) | CC0 (carried over from the 31 Oct check, not re-checked) | — | — | Hand/wrist only | Forearm | Gestures | Weak |

### B. NEEDS A DECISION

| Dataset | License as read | Why it needs a decision | Tags | Best use |
|---|---|---|---|---|
| **Quesada et al.** (Zenodo 10.5281/zenodo.11209324) | CC BY-SA 4.0 | Share-alike (already in your queue) | 17 healthy; **measured angle** (Qualisys mocap → OpenSim elbow/shoulder angles and torques); 12 shoulder/arm muscles; continuous elbow tracking **inside an exoskeleton**; sessions not stated | N1/N7, EMG-to-torque, partly N3 |
| **CEMHSEY** (Yang et al.; Zenodo Part I 10.5281/zenodo.14224328, Part II 10.5281/zenodo.14272463; early version 14224690) | CC BY 4.0 on the early version, but its files are marked **"Restricted"** | Access status of the current Part I/II records not confirmed | **Multi-day: 11 consecutive days**, electrodes re-placed daily; forearm HD-sEMG 320 ch; grip force only; isometric grasps + gestures | **N2** (best drift data) |
| **Long-term 3DC** (Côté-Allard et al., IEEE DataPort, doi 10.21227/f5ne-ya31) | "Creative Commons Attribution" | Files need a free IEEE login; the page also shows conflicting "requires subscription" text; IEEE DataPort Terms of Use not read | 20 healthy; **multi-day**: 3 sessions over 14 days (6 to 21 days), **self re-donned** armband; forearm 10-ch dry armband + IMU; gestures at varied force and arm position | **N2** |
| **ULTRA-MoCap** (Fritsche et al.; figshare 28751156 cited by the paper; separate item 28741943) | License not readable (figshare blocked). Team's DataCite read: CC BY 4.0 for 28751156 | License not seen on the record; the two IDs are different items, not versions | 13 healthy; **measured angle** (Vicon → OpenSim IK); biceps, triceps, deltoid EMG + IMU; elbow flexion, reach, arm swing | N1/N7 (likely FIT once checked) |
| **NinaPro DB5** (Zenodo 10.5281/zenodo.1000116) | CC BY-ND 4.0 | NoDerivatives | 10 healthy; single session; 2 Myo armbands (cheap sensors); hand/wrist gestures | N4 (parked) |
| **AndyData overhead work ± PAEXO** (Zenodo 10.5281/zenodo.1472214) | CC BY 4.0 per third-party sources only | License not read on the record | 12 healthy; Xsens joint angles; deltoid + erector spinae; **with and without a passive exoskeleton** | N3 (shoulder only) |
| **Reach-grasp data (Univ. of Melbourne)** (figshare.unimelb 23294693) | License name not visible | License not seen | 10 healthy; 7 upper-arm/shoulder muscles; arm kinematics (method not stated) | N1 |
| **Multimodal myography + hand kinematics** (figshare 10.6084/m9.figshare.28696778) | No separate data license named | License not seen | 35 healthy; incl. biceps, triceps, deltoid + forearm EMG; hand/wrist glove only, no elbow | Weak |
| **IEEE DataPort 9-target reaching** and **Patil elbow labeled sEMG** | CC BY 4.0 | **Paid subscription** (no-spending rule) | 22 healthy, mocap with elbow markers / 13 subjects, labels only | N1 |

### C. NOT CLEARED

| Dataset | Reason |
|---|---|
| **NinaPro DB6** | No license stated (see task 2) |
| **Meta generic-neuromotor-interface, emg2pose, emg2qwerty** | Non-commercial (see task 2) |
| **HD-FW KIN** | Restricted Health Data License, research only |

### Not checked yet

U-Limb, MiSDIREKt, PhysioMio, KIN-MUS UJI, Camardella hand-exoskeleton set, putEMG, EMG-EPN-612, CapgMyo, NinaPro DB7–DB10.

---

## Flags

1. **Rojas license conflict, resolved.** The figshare data records (Parts 1–2) are CC BY 4.0. UPCommons lists "CC BY-NC-ND 3.0 Spain", but that is a separate institutional deposit, most likely the article postprint (my inference). Part 3/3 was not read.
2. **ULTRA-MoCap has two different figshare items** (28751156 and 28741943). Neither license could be read directly. Please confirm before use.
3. **Article vs data license mismatches:** NeBULA, Lucchetti and ULTRA-MoCap. In each case the data license on the data record is what counts.
4. **Mechtenberg details still open:** the descriptor PDF returned a server error, so the erratum, number of sessions and whether onset events are marked are unknown. The README and `data_entry_naming.md` should answer the onset question.
5. **The real gap:** cleared multi-day data is forearm-gesture only. Drift on elbow torque will need our own recordings.

---

## Task 2: License verdicts for the four named datasets

| Dataset | License | Commercial use | Mismatch / note |
|---|---|---|---|
| **NinaPro DB6** | **None stated.** The DB6 page only asks users to refer to and cite the paper; the home page says "Please, cite the corresponding article when using the datasets." | **Not cleared** (no license = no permission) | The site calls the database "publicly available", but that is not a license. Asking the NinaPro team for terms would mean contacting someone outside the team. Decide first, with Seren. |
| **emg2pose** | CC BY-NC-SA 4.0 (README / LICENSE) | **No** | The bundled UmeTrack dependency is separately CC BY-NC 4.0. |
| **emg2qwerty** | LICENSE file: CC BY-NC-SA 4.0; README: CC BY-NC 4.0 | **No** | LICENSE and README disagree, but both are non-commercial (FC-verified 2026-10-31). |
| **Meta generic-neuromotor-interface** | CC BY-NC 4.0 (README: "The dataset and the code are CC-BY-NC-4.0 licensed") | **No** | None. Code is non-commercial too (FC-verified 2026-10-31). |

Re-checked on 2026-11-29: NinaPro DB6 and emg2pose. The emg2qwerty and generic-neuromotor-interface lines rest on the 2026-10-31 Researchy check verified by Fact Checker Bot (GitHub could not be loaded on 11-29).

The no-non-commercial rule still stands. No Meta data will be used.

---

## Decisions needed from you

1. **Quesada:** OK to use under share-alike?
2. **CEMHSEY:** someone to confirm whether Part I/II are openly downloadable; then OK to use?
3. **Long-term 3DC:** read the IEEE DataPort Terms of Use; OK to create a free account?
4. **NinaPro DB6:** leave it not cleared, or ask the NinaPro team for terms (an outside contact)?
5. **ULTRA-MoCap, AndyData, Melbourne, multimodal myography:** someone to read the license field on each record directly.
