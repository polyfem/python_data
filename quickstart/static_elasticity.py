"""Solve a small elastic square under a uniform body load."""

import numpy as np

import polyfem
from polyfempy import Result, solve


def main() -> Result:
    # Four triangles share the center vertex (index 4).
    vertices = np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0.5, 0.5]])
    cells = np.array([[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]])

    model = polyfem.model()
    square = model.mesh(vertices, cells)
    square.material(polyfem.linear_elasticity(E=1000, nu=0.3))
    square.dirichlet(value=[0, 0])
    square.rhs(value=[0, -1])
    model.solver(linear=polyfem.linear(solver="Eigen::SimplicialLDLT"))

    result = solve(cfg=model.config())
    print(f"Largest displacement component: {abs(result.sol).max():.8g}")
    return result


if __name__ == "__main__":
    main()
