#!/usr/bin/env python3
import matplotlib
import random
import numpy as np
import matplotlib.pyplot as plot
from collections import namedtuple, Counter

CellTuple = namedtuple('CellTuple', ['x', 'y'])

class Cell:
    """This implements the basic functionality of a cell within Conway's Game Of Life
        It has x and y coordinates and is either Dead or Alive"""

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.status = 'Dead'

    def neighbours(self):
        for x_coordinate in range(-1, 2):
            for y_coordinate in range(-1, 2):
                if x_coordinate != 0 and y_coordinate != 0:
                    yield CellTuple(x=self.x + x_coordinate, y=self.y + y_coordinate)


class GameOfLife:
    def __init__(self, N):
        self.N = N
        self.grid = []
        for x_range in range(self.N):
            for y_range in range(self.N):
                cell = Cell(x_range, y_range)
                cell.status = random.choices(population=['Dead', 'Alive'], weights=[1, 3])[0]
                self.grid.append(cell)

        # make a figureure + axises
        self.figure, self.axis = plot.subplots(1, 1, tight_layout=True)
        # make color map
        self.colour_map = matplotlib.colors.ListedColormap(['black'])
        # set the 'bad' values (nan) to be white and transparent
        self.colour_map.set_bad(color='white', alpha=0)
        # draw the grid
        for x in range(self.N + 1):
            self.axis.axhline(x, lw=2, color='k', zorder=5)
            self.axis.axvline(x, lw=2, color='k', zorder=5)

        # setup the figures
        data = np.ones((self.N, self.N)) * np.nan

        # fill in some data
        for cell in self.grid:
            if cell.status == 'Alive':
                data[cell.x, cell.y] = 1

        # draw the boxes and data
        self.image = self.axis.imshow(data, interpolation='none', cmap=self.colour_map,
                        extent=[0, self.N, 0, self.N], zorder=0)
        # turn off the axisis labels
        self.axis.axis('off')
        plot.ion()

    def start(self):
        while True:
            self.update_grid()

    def play_the_game_of_life(self):
        new_grid = []
        # update the cells of the grid
        for cell in self.grid:
            neighbours = [self.get_cell(neighbour.x, neighbour.y) for neighbour in cell.neighbours()]
            status_of_neighbours = [neighbour.status for neighbour in neighbours if neighbour is not None]
            status_count_of_neighbours = Counter(status_of_neighbours)
            new_cell = Cell(cell.x, cell.y)
            if cell.status == 'Alive':
                # underpopulation
                if status_count_of_neighbours['Alive'] < 2:
                    new_cell.status = 'Dead'
                # next generation
                elif status_count_of_neighbours['Alive'] == 2 or status_count_of_neighbours['Alive'] == 3:
                    new_cell.status = 'Alive'
                # overpopulation
                else: #status_count_of_neighbours['Alive'] > 3:
                    new_cell.status = 'Dead'
            else:
                #reproduction
                if status_count_of_neighbours['Alive'] == 3:
                    new_cell.status = 'Alive'
                else:
                    new_cell.status = cell.status
            new_grid.append(new_cell)
        return new_grid

    def update_grid(self):

        self.grid = self.play_the_game_of_life()
        # setup the figures
        data = np.ones((self.N, self.N)) * np.nan

        # fill in some data
        for cell in self.grid:
            if cell.status == 'Alive':
                data[cell.x, cell.y] = 1
        # If the game is over
        game_is_over = Counter([cell.status for cell in self.grid])['Alive'] == 0
        if game_is_over:
            input("Press enter to exit")
            exit(0)
        else:
            # update the data
            self.image.set_data(data)
        plot.pause(2)

    def get_cell(self, x, y):
        for cell in self.grid:
            if (cell.x, cell.y) == (x, y):
                return cell
        return None

if __name__ == '__main__':
    conway = GameOfLife(50)
    conway.start()