#!/usr/bin/env python

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle

# class that we will use when we want to plot the fields that are calculated 
# via our soler program, megnetostatic_solver.p and magnetic_model.py
class FieldPlotter:
    # constructor: pulls sizes from the config and the grid from the solver
    #
    # store the config sizes and the grid, all in cm
    #
    def __init__(self, config, x, y):
        self.config = config
        self.x = x * 100
        self.y = y * 100
        self.h = config.square_half_width * 100

    #function to draw the conductors adn the triangles shown in the figure that
    # was provided to us 
    #
    def draw_geometry(self, ax):
        h = self.h
        s = self.config.conductor_side * 100
        ax.add_patch(Polygon([(-h, 0), (-h, h), (0, h)], fill=False))
        ax.add_patch(Polygon([(0, -h), (h, -h), (h, 0)], fill=False))
        for cx, cy, current in self.config.conductors:
            cx, cy = cx * 100, cy * 100
            ax.add_patch(Rectangle((cx - s/2, cy - s/2), s, s, fill=False))
            ax.text(cx, cy, "⊙" if current > 0 else "⊗", ha="center", va="center")
        ax.set_xlim(-h, h)
        ax.set_ylim(-h, h)

    # one plot: "quiver" for B, "contour" for everything else
    #
    def plot_graph(self, data, title, kind="contour"):
         if kind == "quiver3d":
            # A only has a z part, so arrows start on the x-y plane and point up/down
            #
            fig = plt.figure()
            ax = fig.add_subplot(111, projection="3d")
            k = 8   # every 8th point, 3D arrows crowd fast
            x, y, az = self.x[::k, ::k], self.y[::k, ::k], data[::k, ::k]
            ax.quiver(x, y, 0 * az, 0 * az, 0 * az, az, normalize=False)
            ax.set_xlabel("x (cm)")
            ax.set_ylabel("y (cm)")
            ax.set_zlabel("A_z")
            ax.set_title(title)
            return

        fig, ax = plt.subplots()
        if kind == "quiver":
            ax.quiver(self.x, self.y, data[0], data[1])
        else:
            ax.clabel(ax.contour(self.x, self.y, data, levels=20, linestyles="dotted"))
        self.draw_geometry(ax)
        ax.set_title(title)
        ax.set_aspect("equal")