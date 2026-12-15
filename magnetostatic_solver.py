"""TODO skeleton: sparse magnetostatic solver and result-access properties."""

import scipy.sparse as sp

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

        self._isready = True #after the check we can set isready to true
        print("MagnetostaticSolver: Initialize Magnetic Model, ready for processing")
        pass


    def CalculateA(self) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        x = np.ndarray(0)
        y = np.ndarray(0)
        Az = np.ndarray(0)
        "Calculate the Vector Magnetic Potential"
        "Return a solver class object result"
        return x, y, Az
    
    def CalculateB(self) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        x = np.ndarray(0)
        y = np.ndarray(0)
        Bx = np.ndarray(0)
        By = np.ndarray(0)
        "Calculate the Scalar Magnetic Potential"
        "Return a solver class object result"
        return x, y, Bx, By

