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
    def plot_graph(self, data, title, kind="contour",levels=20):
        if kind == "quiver3d":
            # A has only a z component.
            fig = plt.figure()
            ax = fig.add_subplot(111, projection="3d")

            k = 8
            x = self.x[::k, ::k]
            y = self.y[::k, ::k]
            az = data[::k, ::k]

            ax.quiver(x, y, 0 * az, 0 * az, 0 * az, az, normalize=False)
            ax.set_xlabel("x (cm)")
            ax.set_ylabel("y (cm)")
            ax.set_zlabel("A_z")
            ax.set_title(title)
            return

        if kind == "surface":
            # keep only the ±5 cm square
            #
            m = np.abs(self.x[0]) <= self.h
            x = self.x[np.ix_(m, m)]
            y = self.y[np.ix_(m, m)]
            z = data[np.ix_(m, m)]

            fig = plt.figure()
            ax = fig.add_subplot(111, projection="3d")
            ax.plot_surface(x, y, z, cmap="magma")
            ax.set_xlabel("x (cm)")
            ax.set_ylabel("y (cm)")
            ax.set_zlabel("A_z (µT·m)")
            ax.set_title(title)
            return
    
        fig, ax = plt.subplots()
        if kind == "quiver":
            ax.quiver(self.x, self.y, data[0], data[1])
        if kind == "contour":
            ax.clabel(
                ax.contour(self.x, self.y, data, levels, linestyles="dotted")
            )

        self.draw_geometry(ax)
        ax.set_title(title)
        ax.set_aspect("equal")
