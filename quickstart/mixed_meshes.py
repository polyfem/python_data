"""Solve a file beam and an array square together, then reload the saved model."""

from pathlib import Path
from tempfile import mkdtemp

import numpy as np

import polyfem
from polyfempy import Result, solve


def main() -> Result:
    model = polyfem.model(id_strategy="hash")
    beam = model.mesh(mesh=str(Path(__file__).with_name("beam.obj")), key="beam")

    # Place a separate square to the right of the beam.
    vertices = np.array([[2, 0], [3, 0], [3, 1], [2, 1], [2.5, 0.5]])
    cells = np.array([[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]])
    square = model.mesh(vertices, cells, key="square")

    material = polyfem.linear_elasticity(E=1e7, nu=0.3)
    for body in (beam, square):
        body.material(material)
        body.rhs(value=[0, -1000])

    # Only the left half gets a stiffer material. It keeps the beam's load.
    left = beam.volume_axis(axis="-x", position=0.5, relative=True)
    left.material(polyfem.linear_elasticity(E=2e7, nu=0.3))
    beam.surface_axis(axis="-x", position=0.0, relative=True).dirichlet(value=[0, 0])
    square.dirichlet(value=[0, 0])
    model.solver(linear=polyfem.linear(solver="Eigen::SimplicialLDLT"))

    result = solve(cfg=model.config())
    print("Beam, left half and square volume IDs:")
    print(beam.selection_ref.backend_id, left.selection_ref.backend_id, square.selection_ref.backend_id)

    # Keep each run in its own folder so earlier exports stay intact.
    Path("results").mkdir(exist_ok=True)
    folder = Path(mkdtemp(prefix="mixed-", dir="results"))
    path = model.export_json(folder / "model.json")
    reloaded = solve(cfg=path)
    np.testing.assert_allclose(reloaded.sol, result.sol, rtol=1e-12, atol=1e-14)
    print(f"Reloaded and solved {path}")
    return result


if __name__ == "__main__":
    main()
