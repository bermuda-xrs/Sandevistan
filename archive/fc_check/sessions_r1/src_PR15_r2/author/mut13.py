"""Mutation check of the round-2 guard code in scripts/t10_protocol.py against tests/test_t10_guard.py."""
import subprocess, shutil, sys, pathlib, tempfile
REPO=pathlib.Path("/workspace/fc_check/sessions_r1/src_PR15_r2/wt_head"); PY="/workspace/venvs/py312/bin/python"
MUT=[
 ("M1 start check removed","if not abs(start[i]) <= QUIET_TOL * abs(step[i]):","if False:"),
 ("M2 QUIET_TOL 0.10->0.5","QUIET_TOL = 0.10","QUIET_TOL = 0.5"),
 ("M3 QUIET_TOL 0.10->0.01","QUIET_TOL = 0.10","QUIET_TOL = 0.01"),
 ("M4 start one-sided","if not abs(start[i]) <=","if not start[i] <="),
 ("M5 tail check removed","if not abs(tail[i]) <= SETTLE_TOL * abs(step[i]):","if False:"),
 ("M6 tail tolerance 0.15->1.0","if not abs(tail[i]) <= SETTLE_TOL * abs(step[i]):","if not abs(tail[i]) <= 1.0 * abs(step[i]):"),
 ("M7 tail tolerance 0.15->0.05","if not abs(tail[i]) <= SETTLE_TOL * abs(step[i]):","if not abs(tail[i]) <= 0.05 * abs(step[i]):"),
 ("M8 TAIL window shrunk to last 20 samples","TAIL = slice(PLAT.stop, None)","TAIL = slice(-20, None)"),
 ("M9 tail vs baseline not plateau","tail = y[:, TAIL].mean(axis=1) - y[:, PLAT].mean(axis=1)","tail = y[:, TAIL].mean(axis=1) - base"),
 ("M10 confirm check removed","if not held[i]:","if False:"),
 ("M11 CONFIRM_LEVEL 0.75->0.0","CONFIRM_LEVEL = 0.75","CONFIRM_LEVEL = 0.0"),
 ("M12 CONFIRM_LEVEL 0.75->1.0","CONFIRM_LEVEL = 0.75","CONFIRM_LEVEL = 1.0"),
 ("M13 CONFIRM_MS 10->0.5 (1 sample)","CONFIRM_MS = 10.0","CONFIRM_MS = 0.5"),
 ("M14 median->max","np.median(y[i, f : f + w])","np.max(y[i, f : f + w])"),

]
src=(REPO/"scripts/t10_protocol.py").read_text()
res=[]
for name,a,b in MUT:
    assert src.count(a)==1,(name,src.count(a))
    d=pathlib.Path(tempfile.mkdtemp(prefix="mut13_",dir="/workspace/fc_check/sessions_r1/src_PR15_r2/author"))
    (d/"scripts").mkdir(); (d/"tests").mkdir(); (d/"docs").mkdir()
    shutil.copytree(REPO/"docs/t10",d/"docs/t10")
    (d/"scripts/t10_protocol.py").write_text(src.replace(a,b))
    shutil.copy(REPO/"tests/test_t10_guard.py",d/"tests/")
    out=subprocess.run([PY,"-m","pytest","-q","-x","tests/test_t10_guard.py","--deselect","tests/test_t10_guard.py::test_committed_outputs_unchanged","-p","no:cacheprovider"],cwd=d,capture_output=True,text=True)
    fast=out.returncode!=0
    failed=[l for l in out.stdout.splitlines() if l.startswith("FAILED")]
    slow=None
    if not fast:
        o2=subprocess.run([PY,"-m","pytest","-q","tests/test_t10_guard.py::test_committed_outputs_unchanged","-p","no:cacheprovider"],cwd=d,capture_output=True,text=True)
        slow=o2.returncode!=0
    verdict="KILLED by "+(failed[0].split("::")[1].split(" ")[0] if failed else "?") if fast else ("KILLED by regeneration test only" if slow else "SURVIVED")
    print(f"{name:45s} {verdict}",flush=True); res.append((name,verdict)); shutil.rmtree(d)
print("survivors:",[n for n,v in res if v=="SURVIVED"])
