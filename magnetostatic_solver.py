"""TODO skeleton: sparse magnetostatic solver and result-access properties."""


import numpy as np #we need all the math
from simulation_config import SimulationConfig #need the simulation config so we can adequately size our grid spaces...
from magnetic_model import FloatArray, MagneticModel #used to look at the magnetic model
from copy import deepcopy #used so we can make fully blind copies of objects. kinda weird how python doesnt do that itself!

class MagnetostaticSolver:


    def __init__(self, model: MagneticModel) -> None:
        
        #private arguments
        self._isready = False
        #make sure that the dude who is calling this ended up using a proper item (magnetic model)
        if not isinstance(model, MagneticModel):
            raise TypeError("MagnetostaticSolver: Model must be a MagneticModel")


        #private arguments
        self.__model = deepcopy(model) #get a reference to the model, make a deep copy in case someone else calls this wrong
        self.__Amodel = None
        self._isready = True #after the check we can set isready to true
        print("MagnetostaticSolver: Initialize Magnetic Model, ready for processing")
        


    def CalculateA(
        self,
        tolerance: float = 1e-9,
        max_iterations: int = 100_000,
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray]:

        print("MagnetostaticSolver.CalculateA(): Calculating A field...")

        x, y, u, J = self.__model.construct()
        h = self.__model.config.spacing

        # Initial guess: zero everywhere.
        # The outermost rows and columns remain zero.
        Az = np.zeros_like(J, dtype=float)
        rows, cols = Az.shape
      
        for iteration in range(1, max_iterations + 1):
            largest_change = 0.0

            for i in range(1, rows - 1):
                for j in range(1, cols - 1):

                    # Average permeability between this cell
                    # and each of its four neighbors.
                    mu_ip = (u[i, j] + u[i + 1, j]) / 2
                    mu_im = (u[i, j] + u[i - 1, j]) / 2
                    mu_jp = (u[i, j] + u[i, j + 1]) / 2
                    mu_jm = (u[i, j] + u[i, j - 1]) / 2

                    # M from the assignment.
                    M = (
                        1 / mu_ip
                        + 1 / mu_im
                        + 1 / mu_jp
                        + 1 / mu_jm
                    )

                    old_value = Az[i, j]

                    # A(i,j) from the assignment.
                    Az[i, j] = (
                        Az[i + 1, j] / mu_ip
                        + Az[i - 1, j] / mu_im
                        + Az[i, j + 1] / mu_jp
                        + Az[i, j - 1] / mu_jm
                        + h**2 * J[i, j]
                    ) / M

                    change = abs(Az[i, j] - old_value)
                    largest_change = max(largest_change, change)

            # Check after completing the entire sweep.
            if not np.all(np.isfinite(Az)):
                raise RuntimeError(
                    "CalculateA produced a NaN or infinite value"
                )

            if largest_change < tolerance:
                print(
                    f"CalculateA finished after {iteration} iterations. "
                    f"Largest change: {largest_change:.3e}"
                )
                self.__Amodel = x, y, Az
                return x, y, Az

        raise RuntimeError(
            f"CalculateA did not reach the tolerance within "
            f"{max_iterations} iterations. "
            f"Largest change: {largest_change:.3e}"
        )

    def CalculateB(
        self,
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        """Calculate Bx and By from the magnetic vector potential Az.

        i follows x, and j follows y.
        Arrays are accessed as [j, i], meaning [row, column].
        Returned coordinates are in meters; Bx and By are in teslas.
        """
        print(
            "MagnetostaticSolver.CalculateB(): Calculating A field first...",
            flush=True,
        )

        # Calculate the vector potential before finding its derivatives.
        # Any error from CalculateA will stop this calculation too.
        
        if self.__Amodel is None:
            x, y, Az = self.CalculateA()
        else:
            x, y, Az = self.__Amodel
        
        h = self.__model.config.spacing

        print("CalculateB: A field ready. Preparing B field arrays.")

        # Create an output value for every point in the Az grid.
        Bx = np.zeros_like(Az)
        By = np.zeros_like(Az)
        rows, cols = Az.shape

        # Report progress approximately every 10% of the x columns.
        # max() keeps this interval at least 1 for small grids.
        progress_step = max(1, cols // 10)

        print(
            f"CalculateB: Processing {cols} x columns "
            f"and {rows} y rows...",
            flush=True,
        )

        for i in range(cols):      # Move along x.
            for j in range(rows):  # Move along y.

                # Bx = dAz/dy.
                # Changing j moves along y in the stored arrays.
                if j == 0:
                    # Bottom edge: use a forward difference.
                    Bx[j, i] = (Az[j + 1, i] - Az[j, i]) / h

                elif j == rows - 1:
                    # Top edge: use a backward difference.
                    Bx[j, i] = (Az[j, i] - Az[j - 1, i]) / h

                else:
                    # Interior: use the assignment's central difference.
                    Bx[j, i] = (
                        Az[j + 1, i] - Az[j - 1, i]
                    ) / (2 * h)

                # By = -dAz/dx.
                # Changing i moves along x in the stored arrays.
                if i == 0:
                    # Left edge: use a forward difference.
                    By[j, i] = -(Az[j, i + 1] - Az[j, i]) / h

                elif i == cols - 1:
                    # Right edge: use a backward difference.
                    By[j, i] = -(Az[j, i] - Az[j, i - 1]) / h

                else:
                    # Interior: use the assignment's central difference.
                    By[j, i] = -(
                        Az[j, i + 1] - Az[j, i - 1]
                    ) / (2 * h)

            # Report only after finishing a complete x column.
            completed = i + 1
            if completed % progress_step == 0 or completed == cols:
                percentage = 100 * completed / cols
                print(
                    f"CalculateB: {percentage:.1f}% complete "
                    f"({completed}/{cols} x columns)",
                    flush=True,
                )

        print("CalculateB: Finished. Returning x, y, Bx, and By.")

        return x, y, Bx, By
