"""Run an elastic square for five time steps and save the results."""

from pathlib import Path

import numpy as np

import polyfem
from polyfempy import Result, solve


def main() -> Result:
    # Four triangles share the center vertex (index 4).
    vertices = np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0.5, 0.5]])
    cells = np.array([[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]])

    model = polyfem.model()
    square = model.mesh(vertices, cells)
    square.material(polyfem.linear_elasticity(E=1000, nu=0.3, rho=1))
    square.dirichlet(value=[0, 0])
    square.rhs(value=[0, -1])
    model.time(dt=0.01, time_steps=5, integrator="BDF")
    model.solver(linear=polyfem.linear(solver="Eigen::SimplicialLDLT"))
    model.output(directory=str(Path("results/transient_square").resolve()))

    result = solve(cfg=model.config())
    print(f"Final displacement component: {abs(result.sol).max():.8g}")
    print("Output: results/transient_square")
    return result


if __name__ == "__main__":
    main()
