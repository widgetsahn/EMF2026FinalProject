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

        self._isready = True #after the check we can set isready to true
        print("MagnetostaticSolver: Initialize Magnetic Model, ready for processing")


    def CalculateA(self) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        print("MagnetostaticSolver.CalculateA(): Calculating A field...")
        
        x = np.ndarray(0) #the x coordinate of the object/point
        y = np.ndarray(0) #the y coordinate of the object/point
        Az = np.ndarray(0) #the Magnetic Potential in the Z direction AT that object/point
        u = np.ndarray(0) #the permeability AT that x-y point. 
        currenti = np.ndarray(0) #the current flowing AT that x-y point. (positive for +z and negative for -z)


        print("MagnetostaticSolver.CalculateA(): parsing x,y, I and permeability data...")
        x, y, u, currenti = self.__model.construct()

        #now that we have our I and u values for our coordinates, we can iterate through and find where the currents are located
        


        
        return x, y, Az
    
    def CalculateB(self) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        print("MagnetostaticSolver.CalculateB(): Calculating B field..." )
        x = np.ndarray(0)
        y = np.ndarray(0)
        Bx = np.ndarray(0)
        By = np.ndarray(0)
        "Calculate the Scalar Magnetic Potential"
        "Return a solver class object result"
        return x, y, Bx, By

