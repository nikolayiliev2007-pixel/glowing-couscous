import matplotlib
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
from cell import * 

class Grid:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def plotGrid(self):
        fig, ax = plt.subplots(figsize=(self.width, self.height))

        cell1 = Cell(2,2, True)

        ax.add_patch(cell1.empty_or_fill())

        ax.set_xlim(0, self.width)
        ax.set_ylim(0, self.height)
        ax.xaxis.set_major_locator(ticker.MultipleLocator(1))
        ax.yaxis.set_major_locator(ticker.MultipleLocator(1))

        ax.grid(True, linestyle="--", alpha=0.6)

        plt.grid(True)

        plt.show()

#Cell adding and removing