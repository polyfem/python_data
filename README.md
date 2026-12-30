# PolyFEM Python examples

Install `polyfempy` from the matching `polyfem-python` checkout. Use the same
Python environment for all commands. These files are the `examples/` submodule
of that checkout. To fetch them, run `git submodule update --init --recursive examples`
from the parent directory.

## Quick start

Run these commands from the directory containing this README. All four
examples use `Eigen::SimplicialLDLT` and run without a `polyfem-data` checkout.

| Try this | Run | What to expect |
| --- | --- | --- |
| [Solve a beam](quickstart/beam.py) | `python quickstart/beam.py` | A fixed left edge and a downward load give a peak displacement component of about `0.003648 m`. |
| [Build a square from arrays](quickstart/static_elasticity.py) | `python quickstart/static_elasticity.py` | Four triangles meet at the only free vertex. The peak component is about `0.00011235`. |
| [Step through time](quickstart/transient_elasticity.py) | `python quickstart/transient_elasticity.py` | Five time steps of 0.01 each, with output in `results/transient_square/`. |
| [Combine two meshes](quickstart/mixed_meshes.py) | `python quickstart/mixed_meshes.py` | Three volume IDs and a saved model in `results/mixed-*/`. The script reloads the JSON and compares both solutions. |

Keep [beam.obj](quickstart/beam.obj) next to the beam and mixed scripts.
It describes a 1 m by 0.2 m beam with 297 vertices and 512 triangles.
Try doubling `E` in `beam.py`. With the load unchanged, the displacement
should drop by half.

In `mixed_meshes.py`, the beam comes from that file and the square comes
from NumPy arrays. Both start with one material. Calling `left.material(...)`
changes only the left half of the beam. To see how it works, open the saved
`model.json` and match each `volume_selection` ID to its entry in `materials`.
Keep the adjacent `model_meshes/` directory when moving the JSON.

## Classic example dependencies

The 93 scripts in `classic_example/2D/` and `classic_example/3D/` build models
in Python. Each script names its reference input in `SOURCE_JSON` and uses
assets from `polyfem-data/contact`. Several bodies with the same constant load
can share one `rhs` vector in the generated JSON.

The scripts look for `polyfem-data` next to this repository. In a recursive
`polyfem-python` checkout, `examples` and `polyfem-data` are siblings.
To use a different data directory, set `POLYFEM_DATA_ROOT` in your shell.

```bash
export POLYFEM_DATA_ROOT=/path/to/polyfem-data
```

In PowerShell, use the following command.

```powershell
$env:POLYFEM_DATA_ROOT = "C:\path\to\polyfem-data"
```

## Run a classic example

The scripts include `Eigen::SimplicialLDLT` as a portable solver option.
Most also list Pardiso among their preferences. Running a script directly
uses its full model settings. The parent regression checks use a portable
solver and can shorten the run according to `tests.time_steps`.

From this directory, run the golf ball example with

```bash
python classic_example/2D/contact_2d_golf_ball_generated_api.py
```

From the parent checkout, use the longer path.

```bash
python examples/classic_example/2D/contact_2d_golf_ball_generated_api.py
```

Outputs follow each example's explicit `output.directory`, normally
`results/2D/...` or `results/3D/...`, relative to the directory where you run it.
Repeated runs use that same directory. The repository ignores `results/` so
simulation output is kept out of source control. Reference JSON inputs remain
tracked in the data repository.
