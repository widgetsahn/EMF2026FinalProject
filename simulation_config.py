

import numpy as np # we need ALL the math!

class SimulationConfig:
    """Hold the physical settings used by the model and solver."""

    def __init__(
        self,
        spacing: float = 0.0025,
        air_half_width: float = 0.15,
        square_half_width: float = 0.05,
        conductor_side: float = 0.01,
        iron_relative_permeability: float = 5000.0,
        conductors: tuple[tuple[float, float, float], ...] = (
            (0.025, 0.025, 10.0), (-0.025, -0.025, -10.0)
        ),

    ) -> None:

        self.spacing = spacing
        self.air_half_width = air_half_width
        self.square_half_width = square_half_width
        self.conductor_side = conductor_side
        self.iron_relative_permeability = iron_relative_permeability
        self.conductors = conductors

        """Initialize the complete set of physical and numerical settings.

        Arguments:
            spacing: Grid step in meters; default 0.001 m (1 mm).
            air_half_width: Half the computational square width, in meters;
                default 0.15 m, giving an extent of +/-15 cm.
            square_half_width: Half the assignment/plot square width, in meters;
                default 0.05 m, giving an extent of +/-5 cm.
            conductor_side: Side length of each square conductor in meters;
                default 0.01 m (1 cm).
            iron_relative_permeability: Dimensionless mu_r for linear iron;
                default 5000. Copper and air should use mu_r = 1 in the model.
            conductors: Immutable tuple of (center_x, center_y, current) tuples.
                Coordinates use meters and currents use amperes. Positive
                current points along +z, out of the x-y plane. Defaults are
                +10 A at (+0.025, +0.025) and -10 A at (-0.025, -0.025).

        Returns:
            None. Initialize and validate the instance; do not return a dict,
            a second configuration object, or a numerical solution.
        """
        pass
