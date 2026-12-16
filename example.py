"""Group 4: finite-difference magnetostatics, one class per module.

Install: python -m pip install numpy scipy matplotlib
Run:     python main.py

All calculations use SI units: meters, amperes, tesla, and H/m.
Plot coordinates are converted to cm; fields are displayed in microtesla.

Assumptions retained from the original script:
    * Two 1 cm square conductors carry opposite 10 A currents along z.
    * Their centers are (+2.5, +2.5) cm and (-2.5, -2.5) cm.
    * Iron is linear, with relative permeability 5000.
    * Copper and air have relative permeability 1; current density is uniform.
    * The computational grid covers a 30 cm square of air.
    * Az = 0 at the outermost grid centers, as in the original code.

The analytical comparison uses equal-area circular wires in unbounded air
without iron. Its difference from the numerical result includes differences
in geometry, materials, and boundary conditions; it is not a numerical error
estimate for the same physical problem.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from simulation_config import SimulationConfig
from magnetic_model import MagneticModel
from magnetostatic_solver import MagnetostaticSolver
from field_plotter import FieldPlotter




def main() -> None:
    config = SimulationConfig()
    model = MagneticModel(config)
    solver = MagnetostaticSolver(model)

    # Calculate A once, then use it to calculate B.
    x, y, Az = solver.CalculateA()
    x, y, Bx, By = solver.CalculateB()

    plotter = FieldPlotter(config, x, y)

    # Convert B from teslas to microteslas for display.
    Bx_uT = Bx * 1e6
    By_uT = By * 1e6
    B_magnitude_uT = np.hypot(Bx_uT, By_uT)

    # Window 1: B as a 2D quiver plot.
    plotter.plot_graph(
        (Bx_uT, By_uT),
        title="B Field — 2D Quiver (µT)",
        kind="quiver",
    )

    # Window 2: B magnitude as a 2D contour plot.
    plotter.plot_graph(
        B_magnitude_uT,
        title="B Magnitude — Contour (µT)",
        kind="contour", levels=10)


    # Window 3: Az as a 2D contour plot.
    plotter.plot_graph(
        Az,
        title="Az — Contour (Wb/m)",
        kind="contour",
    )

    # Window 4: A as z-directed arrows in 3D.
    plotter.plot_graph(
        Az,
        title="A Field — 3D Surface (Wb/m)",
        kind="surface",
    )

    # Display all four windows together.
    plt.show()


if __name__ == "__main__":
    main()