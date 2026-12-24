"""Discrete rigid geometry checks for the approximate bent shape. Not FEA."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess, tempfile
src=Path(__file__).with_name("flex-v04.scad")
# Manual pull held while lid moves; unpulled at closed and at slightly open
# to demonstrate that the hook obstructs lift. No hardware or loaded testing.
cases=[("beam-lid",0,0),("beam-lid",-2,0),("beam-shell",0,0),("beam-shell",0,3.5)]
cases += [("beam-lid",a,3.5) for a in [0,-.5,-1,-1.5,-2,-2.5,-3,-4,-5,-6,-8,-10,-15,-20,-45,-70,-100]]
def check(c):
    part,angle,pull=c
    with tempfile.TemporaryDirectory() as d:
        out=Path(d)/"check.stl"
        run=subprocess.run(["openscad","-o",str(out),"-D",f'part="{part}"',"-D",f"angle={angle}","-D",f"pull={pull}",str(src)],capture_output=True,text=True)
        log=run.stderr+run.stdout
        if "Current top level object is empty" in log: return c,"EMPTY"
        if out.exists(): return c,"CONTACT (non-manifold)" if "not be a valid 2-manifold" in log else "INTERSECTION"
        raise RuntimeError(log)
with ThreadPoolExecutor(max_workers=3) as pool:
    for c,result in pool.map(check,cases):
        print(*c,result,flush=True)
