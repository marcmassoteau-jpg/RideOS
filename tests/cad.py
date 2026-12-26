"""Synthetic millimetre-scale CAD round trip. No hardware dimensions."""
import math
from pathlib import Path
import cadquery as cq

path = Path("build/cad/calibration.step")
path.parent.mkdir(parents=True, exist_ok=True)
block = cq.Workplane("XY").box(20, 10, 5)
block.val().exportStep(str(path))
solid = cq.importers.importStep(str(path)).val()
assert solid.isValid() and math.isclose(solid.Volume(), 1000)
assert math.isclose(solid.BoundingBox().xlen, 20, abs_tol=1e-5)


def check_clearance(offset):
    other = block.translate((offset, 0, 0)).val()
    if solid.intersect(other).Volume() > 1e-6:
        raise ValueError("Collision")


check_clearance(21)
try:
    check_clearance(19)
except ValueError:
    print("STEP round trip passed. Detected deliberate overlap.")
else:
    raise AssertionError("Missed deliberate overlap")
