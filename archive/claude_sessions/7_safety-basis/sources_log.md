# Source search log (2026-11-22 KST)

Raw API responses are in `lit_raw/` (untrusted data; parsed with `python3 -I`). The Europe PMC query helper is `epmc.sh`.

## Read (abstract or full text actually retrieved)
| Key | Citation | What was read | How |
|---|---|---|---|
| PRU09 | Pruszynski JA, Kurtzer I, Lillicrap TP, Scott SH (2009). Temporal evolution of "automatic gain-scaling". J Neurophysiol 102(2):992–1003. doi:10.1152/jn.00085.2009. PMCID PMC2724331 | Abstract (`lit_raw/PMC2724331.txt`, NCBI efetch). Methods (Subjects, Apparatus, Protocol) and Results ("Behavior and kinematics" ¶1–2, Fig. 3 legend), quoted verbatim by two web-fetch reads of https://pmc.ncbi.nlm.nih.gov/articles/PMC2724331/ | PMC page (verbatim quotes by fetch agent); efetch gave only the abstract (the article is not open-access in PMC) |
| HUG82 | Hugon M, Massion J, Wiesendanger M (1982). Anticipatory postural changes induced by active unloading and comparison with passive unloading in man. Pflügers Arch 393:292–296. doi:10.1007/BF00581412 | Abstract only (`lit_raw/hugon1982.json`) | Europe PMC |
| CK79 | Cavanagh PR, Komi PV (1979). Electromechanical delay in human skeletal muscle under concentric and eccentric contractions. Eur J Appl Physiol 42:159–163. doi:10.1007/BF00431022 | Abstract only (`lit_raw/cav1979.json`) | Europe PMC |
| LM89 | Lacquaniti F, Maioli C (1989). The role of preparation in tuning anticipatory and reflex responses during catching. J Neurosci 9(1):134–148. doi:10.1523/JNEUROSCI.09-01-00134.1989 | Abstract only (`lit_raw/lacq1989.json`) | Europe PMC |
| LBC91 | Lacquaniti F, Borghese NA, Carrozzo M (1991). Transient reversal of the stretch reflex in human arm muscles. J Neurophysiol 66:939–954. doi:10.1152/jn.1991.66.3.939 | Abstract only, truncated at 400 words by the database (`lit_raw/lacq1991.json`) | Europe PMC |
| HM83 | Hall LA, McCloskey DI (1983). Detections of movements imposed on finger, elbow and shoulder joints. J Physiol 335:519–533. doi:10.1113/jphysiol.1983.sp014548 | Abstract only (`lit_raw/hall1983.json`) | Europe PMC |
| DD06 | Der G, Deary IJ (2006). Age and sex differences in reaction time in adulthood. Psychol Aging 21:62–73. doi:10.1037/0882-7974.21.1.62 | Abstract only (`lit_raw/der2006.json`) | Europe PMC |
| MAS23 | Massardi S, et al. (2023). Relevance of hazards in exoskeleton applications: a survey-based enquiry. J NeuroEng Rehabil 20:68. doi:10.1186/s12984-023-01191-y. PMC10230768 | Full text (`lit_raw/PMC10230768.txt`) | NCBI efetch (open access) |
| BES21 | Bessler J, et al. (2021). Safety assessment of rehabilitation robots: a review identifying safety skills and current knowledge gaps. Front Robot AI 8:602878. doi:10.3389/frobt.2021.602878. PMC8080797 | Full text (`lit_raw/PMC8080797.txt`) | NCBI efetch (open access) |
| IEC-PG | IEC webstore page for IEC 80601-2-78:2019, https://webstore.iec.ch/publication/33594 | Metadata and scope summary only | web-fetch |

## Tried and NOT obtained (no claim in the report rests on these)
- ISO 13482:2014 text or preview: ISO OBP (403), ANSI/BSI preview PDF (403), iTeh page (header only). **Clause text not read.**
- ISO/TS 15066:2016 text or preview: ISO OBP (403). **Not read.**
- IEC 80601-2-78:2019 preview PDF: an HTML page with no preview. **Clause text not read.**
- Springer full text for HUG82 and BF00235928 (login redirect); PubMed pages (cookie wall).
- Hayes KC, Hatze H (1977), Eur J Appl Physiol 37:265–274, doi:10.1007/BF00430956 (passive elbow viscosity): the record exists, but Europe PMC has **no abstract**. No numbers obtained.
- Evarts & Vaughn (1978), "Intended arm movements in response to externally produced arm displacements": 0 hits in Europe PMC.
- Source for a 10° arm-drop allowance. Europe PMC queries: `(exoskeleton OR "assistive robot" OR orthosis) AND (power failure OR "loss of power" OR "torque loss" OR "graceful") AND (elbow OR "upper limb" OR arm) AND (degrees OR drop OR fall)` (3004 hits; the top 6 were reviewed by title and none was relevant), and `(upper limb exoskeleton) AND (safety) AND ("unexpected" OR "sudden") AND ("arm drop" OR "arm falls" OR "limb drop" OR "gravity compensation") AND (failure)` (10 hits; top 6 reviewed by title, none relevant). Web search: nothing found. **No source found.**
- Arm exoskeleton study measuring human response to a sudden loss of assist torque: one web search, none found (closest results were lower-limb and balance studies, not used).
