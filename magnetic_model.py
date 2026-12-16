""""TODO skeleton: computational grid, materials, and analytical comparison."""
 
import numpy as np
from numpy.typing import NDArray
 
from simulation_config import SimulationConfig
 
 
# Shared definitions are retained for the declared interfaces and future code.
MU0 = 4 * np.pi * 1e-7  # Vacuum permeability used by this model, H/m.
FloatArray = NDArray[np.float64]
 
 
class MagneticModel:
    """Represent the cell-centered grid and fixed physical input data.
 
        TODO: Keep all persistent grid/material/current attributes initialized in
        __init__. Implement analytical_field() as the separate no-iron comparison.
        All stored physical quantities should use SI units.
    """
 
    def __init__(self, config: SimulationConfig) -> None:
        """Initialize every attribute needed to represent the physical model.
 
        What this function should do:
            Accept and validate a SimulationConfig. Initialize self.config, self.n,
            self.x, self.X, self.Y, self.domain, self.iron, self.mu, and self.J here.
            Build a cell-centered square grid in meters. Array indexing should be
            [row, column] = [y index, x index]. Mark the assignment square and its
            upper-left/lower-right triangular iron regions. Assign permeability
            in H/m, using mu_r = 1 for air/copper and the configured value for iron.
            Fill each conductor with uniform current density in A/m^2, normalized
            so its discrete area integral equals the specified current in amperes.
            Reject empty conductor masks, overlaps with iron, boundary occupation,
            and nonfinite values. Mark completed input arrays read-only.
 
        Arguments:
            config: Validated dimensions, grid spacing, currents, and permeability.
 
        Returns:
            None. A constructor initializes the instance; it must not return a model
            object explicitly. The initialized arrays should be stored on self.
 
        TODO: Implement model initialization and validation inside this constructor.
        """
       
        # Check that the correct configuration was provided
        if not isinstance(config, SimulationConfig):
            raise TypeError("Config must be a SimulationConfig")
 
        # Store the configuration
        self.config = config
 
        # Read the dimensions and grid spacing from the configuration
        spacing = config.spacing
        half_width = config.air_half_width
        square_width = config.square_half_width
        conductor_side = config.conductor_side
 
        # Calculate the number of grid cells in each direction
        self.n = int(round(2 * half_width / spacing))
 
        # Create cell-centered x and y coordinates
        self.x = (
            -half_width
            + spacing / 2
            + np.arange(self.n) * spacing
        )
 
        # Create the two-dimensional coordinate grid
        self.X, self.Y = np.meshgrid(self.x, self.x)
 
        # Identify the larger assignment square
        self.domain = (
            (np.abs(self.X) <= square_width)
            & (np.abs(self.Y) <= square_width)
        )
 
        # Initialize the iron region
        self.iron = np.zeros((self.n, self.n), dtype=bool)
 
        # Upper-left iron triangle
        self.iron |= (
            (self.X < 0)
            & (self.Y > 0)
            & (self.Y >= self.X + square_width)
            & self.domain
        )
 
        # Lower-right iron triangle
        self.iron |= (
            (self.X > 0)
            & (self.Y < 0)
            & (self.Y <= self.X - square_width)
            & self.domain
        )
 
        # Initialize permeability to that of air
        self.mu = np.full(
            (self.n, self.n),
            MU0,
            dtype=float
        )
 
        # Assign iron permeability
        self.mu[self.iron] = (
            MU0 * config.iron_relative_permeability
        )
 
        # Initialize current density to zero everywhere
        self.J = np.zeros((self.n, self.n), dtype=float)
 
        # Store conductor masks to check for overlapping conductors
        conductor_masks = []
 
        # Area of one grid cell
        cell_area = spacing ** 2
 
        # Assign current density to each conductor
        for cx, cy, current in config.conductors:
 
            # Identify the grid cells occupied by this conductor
            conductor = (
                (np.abs(self.X - cx) <= conductor_side / 2)
                & (np.abs(self.Y - cy) <= conductor_side / 2)
            )
 
            # Check that the conductor occupies grid cells
            if not np.any(conductor):
                raise ValueError("Conductor contains no grid cells")
 
            # Check that the conductor does not overlap iron
            if np.any(conductor & self.iron):
                raise ValueError("Conductor overlaps iron")
 
            # Check that the conductor does not touch the grid boundary
            if (
                np.any(conductor[0, :])
                or np.any(conductor[-1, :])
                or np.any(conductor[:, 0])
                or np.any(conductor[:, -1])
            ):
                raise ValueError("Conductor touches grid boundary")
 
            # Check that conductors do not overlap each other
            for previous in conductor_masks:
                if np.any(conductor & previous):
                    raise ValueError("Conductors overlap")
 
            # Calculate uniform current density (A/m^2)
            number_of_cells = np.count_nonzero(conductor)
 
            current_density = current / (number_of_cells * cell_area)
 
            # Assign current density to the conductor cells
            self.J[conductor] = current_density
 
            conductor_masks.append(conductor)
 
        # Check that all model arrays contain valid numerical values
        if not (
            np.all(np.isfinite(self.X))
            and np.all(np.isfinite(self.Y))
            and np.all(np.isfinite(self.mu))
            and np.all(np.isfinite(self.J))
        ):
            raise ValueError("Model contains nonfinite values")
 
        # Make model arrays read-only to prevent accidental changes
        self.x.setflags(write=False)
        self.X.setflags(write=False)
        self.Y.setflags(write=False)
        self.domain.setflags(write=False)
        self.iron.setflags(write=False)
        self.mu.setflags(write=False)
        self.J.setflags(write=False)
 
 
    # TODO: make constructor read the simulation config and give x,y,u, and I data
   
    def construct(self) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        """Return the coordinate, permeability, and current density arrays."""
 
        x = self.X
        y = self.Y
        u = self.mu
        current = self.J
 
        return x, y, u, current

if __name__ == "__main__":
    from simulation_config import SimulationConfig

    # Use a small grid with dimensions that are exactly representable.
    config = SimulationConfig(
        spacing=0.125,
        air_half_width=0.375,
        square_half_width=0.25,
        conductor_side=0.125,
        iron_relative_permeability=5000.0,
        conductors=(
            (0.1875, 0.1875, 10.0),
            (-0.1875, -0.1875, -10.0),
        ),
    )

    model = MagneticModel(config)
    x, y, mu, J = model.construct()

    # Hand-calculated cell centers:
    # First center = -0.375 + 0.125 / 2 = -0.3125 m.
    expected_axis = np.array([
        -0.3125, -0.1875, -0.0625, 0.0625, 0.1875, 0.3125
    ])

    # Handwritten permeability map.
    # Rows run from negative y to positive y.
    # Columns run from negative x to positive x.
    a = 4 * np.pi * 1e-7       # Air/copper permeability, H/m.
    b = 5000.0 * a            # Iron permeability, H/m.

    expected_mu = np.array([
        [a, a, a, a, a, a],
        [a, a, a, b, b, a],
        [a, a, a, a, b, a],
        [a, b, a, a, a, a],
        [a, b, b, a, a, a],
        [a, a, a, a, a, a],
    ])

    # Handwritten current-density map, A/m².
    expected_J = np.array([
        [0,    0, 0, 0,   0, 0],
        [0, -640, 0, 0,   0, 0],
        [0,    0, 0, 0,   0, 0],
        [0,    0, 0, 0,   0, 0],
        [0,    0, 0, 0, 640, 0],
        [0,    0, 0, 0,   0, 0],
    ], dtype=float)

    # Check array dimensions before indexing them.
    for array in (x, y, mu, J):
        assert array.shape == (6, 6), (
            f"Expected shape (6, 6), received {array.shape}"
        )

    # Compare every cell against the handwritten results.
    for row in range(6):
        for col in range(6):
            actual = [
                x[row, col],
                y[row, col],
                mu[row, col],
                J[row, col],
            ]

            expected = [
                expected_axis[col],  # x changes with column.
                expected_axis[row],  # y changes with row.
                expected_mu[row, col],
                expected_J[row, col],
            ]

            np.testing.assert_allclose(
                actual,
                expected,
                rtol=1e-12,
                atol=0,
                err_msg=(
                    f"Incorrect [x, y, mu, J] "
                    f"at row {row}, column {col}"
                ),
            )

    # Verify that integrating J over each conductor gives its current.
    cell_area = config.spacing ** 2

    np.testing.assert_allclose(
        [
            J[4, 4] * cell_area,
            J[1, 1] * cell_area,
        ],
        [10.0, -10.0],
        rtol=1e-12,
        atol=0,
        err_msg="Integrated conductor currents are incorrect",
    )

    print("PASS: All 36 cells match the handwritten results.")
    print("PASS: Conductor currents integrate to +10 A and -10 A.")