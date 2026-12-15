#!/usr/bin/env python


import matplotlib
from matplotlib.patches import Polygon, Rectangle
from matplotlib.pyplot import axis

# class that we will use when we want to plot the fields that are calculated 
# via our soler program, megnetostatic_solver.p and magnetic_model.py
class FieldPlotter:
    # constructor of the class, we're gonna be pulling from
    #
    def __init__(self, config, model, solver):
        # references to the solver and the actual model that we will be using 
        # as an input 
        #
        self.solver = solver
        self.model = model

        # grid in cm, for plotting
        #
        self.x = self._model.X * 100
        self.y = self._model.Y * 100
        self.half = config.square_half_width * 100   
        self.side = config.conductor_side * 100      

    # draw_geometry method that will be used to plot the geometry of the
    # model (for our case just the two conductors and the iron triangles in
    # the top left and bottom right)
    #
    def draw_geometry(self):
        # iron triangles
    #
    self.add_patch(Polygon([(-5, 0), (-5, 5), (0, 5)], fill=False, hatch="//"))
    axis.add_patch(Polygon([(0, -5), (5, -5), (5, 0)], fill=False, hatch="//"))
    # conductors: (center x, center y, symbol for current direction)
    #
    for cx, cy, symbol in [(2.5, 2.5, "⊙"), (-2.5, -2.5, "⊗")]:
        axis.add_patch(Rectangle((cx - 0.5, cy - 0.5), 1, 1, fill=False, lw=1.5))
        axis.text(cx, cy, symbol, ha="center", va="center", fontsize=16)
    axis.set_xlim(-5, 5)
    axis.set_ylim(-5, 5)
    axis.set_xlabel("x (cm)")
    axis.set_ylabel("y (cm)"

    def plot_graph(x, y, data, title, kind):
    