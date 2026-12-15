# FC gate — PR #6 (S1 power-sim seed fix + wording) — 2026-11-22 (KST)

**ALL DATA SYNTHETIC.** Read-only: no comments, approvals, pushes or repo edits.
- **Target:** https://github.com/bermuda-xrs/Sandevistan/pull/6, branch `sim/row12-power-seedfix`, head **f26fd4222ecbd7e1ea20c69f20dffdcc5a43d726** (fetched from GitHub `pull/6/head`; parent de14849, base main 504c035). Open, `mergeable_state` clean (GitHub API).
- **Session report:** `/workspace/claude_sessions/8_seedfix-prs/REPORT.md` §1, §3.
- **FC scratch:** `/workspace/fc_check/sessions_r1/src_PR67/` (worktrees `wt_pr6`, `wt_de14849`, `wt_combined`; numpy sources in `numpy_src/`; venv 3.12.16, numpy 2.5.5, scipy 1.18.1, pint 0.26.2).
- de14849 itself was already PASS (S1_verdict.md). This gate covers only the f26fd42 wording commit, plus a full test rerun at the head.

## Method
1. `git diff de14849 f26fd42`, plus `ast_check.py` (AST equality with docstrings removed) and a scan of the decimal numbers in the diff.
2. Fetched `numpy/random/bit_generator.pyx` from GitHub at v2.5.5 (tag commit afcbc6d), v2.4.6 (b832a09; CI's 3.11 numpy) and main (1fd62bf, read 2026-11-22). Read lines 363-370 and the related code.
3. Section A of FC's own `check_PR67.py` checks the padding rule by running SeedSequence: element vs word counts, pool size, conversion vs mixing, spawn keys.
4. Full pytest at f26fd42 and at a local merge of #6 + #7; `ruff check`; the GitHub check-runs API at the head.
5. Author rerun: `scripts/verify_seedseq_padding.py` output is byte-identical to `out/seedseq_padding_py3.12.txt`.

## Verdict table
| # | Section | Claim | Status | Severity | Evidence (recomputed) | Correct value |
|---|---|---|---|---|---|---|
| 1 | Commit | f26fd42 = de14849 + one wording commit; "no code or number changes" | VERIFIED | — | Parent of f26fd42 is de14849. 3 files changed (+12/−10): `docs/row12_power_sim.md`, `scripts/row12_power_sim.py`, `tests/test_row12_power_sim_seeds.py`. Both .py files are AST-identical once docstrings are stripped. Every decimal removed (0.75 ×3, 10.55, 10.57 ×2, 8.91 ×3) is re-added. The only new digits are the `[1, 2, 3, 4]` example, "4 words" and "32 bits". | — |
| 2 | Mechanism | "SeedSequence pads a seed list shorter than its pool (4 words of 32 bits by default) with zeros, so `[seed, i]` and `[seed, i, 0]` are the same seed" | VERIFIED | — | Running numpy 2.5.5: `default_rng([7,3])` draws == `default_rng([7,3,0])` draws. States match for [5,3] ≡ [5,3,0] ≡ [5,3,0,0], [1,2,3] ≡ [1,2,3,0], [0] ≡ [0,0,0,0] and 0 ≡ [0]. | — |
| 3 | Mechanism | "`[1, 2, 3, 4]` and `[1, 2, 3, 4, 0]` are not the same seed" (so the rule is not "drops trailing zeros") | VERIFIED | — | State [1,2,3,4] ≠ [1,2,3,4,0], and [5,3] ≠ [5,3,0,0,0]. A 5th word is mixed in even when it is 0. | — |
| 4 | Citation | `mix_entropy`, numpy v2.5.5 `bit_generator.pyx` L363-L370 | VERIFIED | — | v2.5.5 L363-370 is the loop `# Add in the entropy up to the pool size … else: … mixer[i] = hashmix(0, hash_const)`, i.e. a missing word is hashed as 0. It is identical at main L363-370. In v2.4.6 the same code sits at L354-361. Permalinks: [v2.5.5 @afcbc6d L363-L370](https://github.com/numpy/numpy/blob/afcbc6d21a88a7b59c5bfe115198e24ed51b3dae/numpy/random/bit_generator.pyx#L363-L370); [main @1fd62bf L363-L370](https://github.com/numpy/numpy/blob/1fd62bffca3e0b8de726d176155483eeca7b053a/numpy/random/bit_generator.pyx#L363-L370); [v2.4.6 @b832a09 L354-L361](https://github.com/numpy/numpy/blob/b832a09cf2a169c833dd2371e7c07aa00b293242/numpy/random/bit_generator.pyx#L354-L361). The author's cached copy `src_cache/bit_generator_v2.5.5.pyx` is byte-identical to FC's fetch. | Prefer the commit permalink over the tag URL (cosmetic). |
| 5 | Mechanism | Where the padding happens: pool mixing, not entropy conversion | VERIFIED | — | `_coerce_to_uint32_array([5,3])` = [5, 3], and `SeedSequence([5,3]).entropy` = [5, 3]. Conversion does not pad; `mix_entropy` does. A separate, explicit zero-fill to the pool happens in `get_assembled_entropy` (v2.5.5 L401-410, gh-16539) only when a spawn key is present: `SeedSequence(9, spawn_key=(1,))` ≡ `SeedSequence([9,0,0,0], spawn_key=(1,))`. | — |
| 6 | Mechanism | Scope of "shorter than its 4-word pool" | VERIFIED (nuance) | nit | The count is in 32-bit **words** after conversion, not list elements: [2**40, 1] (3 words) ≡ [2**40, 1, 0], but [2**40, 1, 2] (4 words) ≢ [2**40, 1, 2, 0]. The threshold is `pool_size`, not a fixed 4: with pool_size=8, [1,2,3,4] ≡ [1,2,3,4,0]. The doc text says "4 words of 32 bits by default", which is accurate. The docstrings' "4-word pool" is fine at default settings. | — |
| 7 | Script docstring | "Spawn keys are mixed in after the pool and are not padded, so no two nodes share a stream" | VERIFIED | — | In `get_assembled_entropy` the spawn key is appended after the pool-filled run entropy. `mix_entropy` L377-383 then mixes every word beyond the pool into all pool words. Key (5,3) ≠ (5,3,0). S1 verdict #2: 1,128,000 tree streams, 0 collisions. | — |
| 8 | Numbers | Script and test docstrings: "subject-mean SD 10.57 ms"; doc: "10.55 ms (theory)" | MISLEADING | nit | Theory is 10.5515 ms (FC coefficient-vector calculation). 10.57 is FC powersim-r1's measured value on the scratch generator (FC r1 report l.390, "implied … 10.55"), and it is quoted unlabelled. FC's re-draw with the SyntheticSource-style legacy order over 12,000 subjects gives 10.499 [10.368, 10.634], which shows draws of this size scatter ±0.1 ms. The PR states two values for one quantity. Unchanged by this commit (FC's r1 wording originated it). | "10.55 ms (theory)" everywhere, or label 10.57 "measured (FC r1)". |
| 9 | Tests | Full suite at head | VERIFIED | — | FC, 3.12 / numpy 2.5.5, `PYTHONPATH=src`: **101 passed, 7 xfailed** (`src_PR67/pytest_pr6.log`). `ruff check .`: clean. GitHub check-runs at f26fd42: 4/4 success (`test (3.11)` ×2, `test (3.12)` ×2), completed 20:38–20:40 KST. A local merge of #6 + #7 gives **110 passed, 7 xfailed** (`pytest_combined.log`), with no conflicts. | — |
| 10 | Residual wording | Commit messages 6a94c6b / de14849 still say "drops trailing zeros" / "trailing-zero collision" | VERIFIED (disclosed) | nit | They are in history; changing them needs a force-push, so leaving them is correct. The f26fd42 message supersedes them. | — |
| 11 | Doc after #7 | `docs/row12_power_sim.md`: SyntheticSource collision "Not fixed here" | VERIFIED (disclosed) | nit | True at this head. It becomes stale once #7 merges; the PR body says "fixed separately in #7" and REPORT open item 1 notes it. | — |

## Overall: **PASS**
- The commit changes wording only: code ASTs are identical and no number changed.
- The new mechanism wording is correct and not overgeneral. The cited lines say what is claimed, on v2.5.5 and on main.
- The suite is green locally and in CI.

## Top 3 problems
1. **10.57 vs 10.55** (#8, nit). One PR quotes two values for the same SD. The correct value is 10.551 (theory); 10.57 is an unlabelled single measurement. FC introduced it in r1.
2. **Words, not elements** (#6, nit). The rule counts 32-bit words, so a seed ≥ 2**32 shifts the threshold. The doc's wording ("4 words of 32 bits") is already right; the docstrings are just shorter.
3. **Stale after merge** (#11, nit). The row-12 doc's "Not fixed here" for SyntheticSource goes stale once #7 merges. This is disclosed.

## Files
- `src_PR67/ast_check.py` → `ast_check_out.txt`
- `src_PR67/numpy_src/bg_{v2.5.5,v2.4.6,main}.pyx`
- `check_PR67.py` §A → `check_PR67_out.txt`
- `src_PR67/pytest_pr6.log` and `src_PR67/pytest_combined.log`
- `src_PR67/author_rerun/seedseq_padding.txt`

## Appendix: check script
- Full script: `/workspace/fc_check/sessions_r1/check_PR67.py`, section A (shared with PR7_verdict.md).
- Run: `cd src_PR67 && venv312/bin/python ../check_PR67.py`.
- `ast_check.py`:
```python
import ast,subprocess,sys
def src(rev,p): return subprocess.run(["git","-C","repo","show",f"{rev}:{p}"],capture_output=True,text=True,check=True).stdout
def strip(t):
    m=ast.parse(t)
    for n in ast.walk(m):
        if isinstance(n,(ast.Module,ast.FunctionDef,ast.ClassDef,ast.AsyncFunctionDef)) and n.body and isinstance(n.body[0],ast.Expr) and isinstance(getattr(n.body[0],'value',None),ast.Constant) and isinstance(n.body[0].value.value,str):
            n.body=n.body[1:] or [ast.Pass()]
    return ast.dump(m)
for p in ["scripts/row12_power_sim.py","tests/test_row12_power_sim_seeds.py"]:
    print(p,"AST identical ignoring docstrings:",strip(src("de14849",p))==strip(src("pr6",p)), "| identical incl docstrings:",ast.dump(ast.parse(src("de14849",p)))==ast.dump(ast.parse(src("pr6",p))))
```
