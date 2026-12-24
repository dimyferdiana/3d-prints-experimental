"""Sample rigid, undeformed lid/beam intersections. Requires OpenSCAD."""
import pathlib, subprocess, tempfile, re, math
source = pathlib.Path(__file__).with_suffix(".scad")
angles = (0, -1, -2, -3, -5, -10, -20, -45, -70, -100)
with tempfile.TemporaryDirectory() as directory:
    for angle in angles:
        output = pathlib.Path(directory) / "contact.stl"
        if output.exists():
            output.unlink()
        run = subprocess.run(["openscad", "-o", str(output), "-D", f"angle={angle}", str(source)], text=True, capture_output=True)
        log = run.stdout + run.stderr
        if "Current top level object is empty" in log:
            status = "empty intersection"
        elif output.exists():
            coords = [tuple(map(float, m)) for m in re.findall(r"vertex\s+([-+0-9.eE]+)\s+([-+0-9.eE]+)\s+([-+0-9.eE]+)", output.read_text())]
            if not coords:
                raise RuntimeError(f"No ASCII STL vertices at {angle}: {log}")
            extent = tuple(round(max(v[i] for v in coords)-min(v[i] for v in coords), 3) for i in range(3))
            status = f"intersection bbox mm {extent}"
            if "not be a valid 2-manifold" in log:
                status += "; non-manifold warning"
        else:
            raise RuntimeError(f"Unexpected OpenSCAD failure at {angle}: {log}")
        print(f"{angle:>4} degrees: {status}")
