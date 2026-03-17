# ------------------------------------------------------------------------------
# Course: Object-oriented Modelling and Programming in Engineering
# Title: Population Simulation
# File: PopulationModel.py
# Description: Defines the grid-based population system, handles the 
#              initialization of patterns, and implements the logic for
#              cellular evolution (Game of Life rules).
# ------------------------------------------------------------------------------

import numpy as np

class PopulationModel:
    """
    Represents the population grid and the rules for cellular evolution.
    
    Attributes:
        __size (int): The dimension of the square grid (N x N).
        __grid (np.array): A 2D array representing the state of cells (0=Dead, 1=Alive).
    """

    def __init__(self, size):
        """
        Initializes the population model with an empty grid.
        
        Args:
            size (int): The width and height of the grid.
        """
        self.__size = size
        self.__grid = np.zeros((self.__size, self.__size), dtype=int)

    @property
    def grid(self):
        """Property to provide read-only access to the private grid."""
        return self.__grid

    def set_pattern(self, pattern, start_pos):
        """
        Injects a specific pattern into the grid at a specified position.

        Args:
            pattern (list): A 2D list representing the shape of the pattern.
            start_pos (tuple): The (row, col) coordinates to start placing the pattern.
        """
        r_start, c_start = start_pos
        for r, row in enumerate(pattern):
            for c, value in enumerate(row):
                # Ensure the pattern fits within the grid boundaries
                if 0 <= r_start + r < self.__size and 0 <= c_start + c < self.__size:
                    self.__grid[r_start + r, c_start + c] = value

    def count_neighbors(self, r, c):
        """
        Calculates the number of alive neighbors for a specific cell.

        Args:
            r (int): Row index of the cell.
            c (int): Column index of the cell.

        Returns:
            int: The total count of alive neighbors (surrounding 8 cells).
        """
        count = 0
        for i in range(-1, 2):
            for j in range(-1, 2):
                if i == 0 and j == 0: continue
                nr = r + i
                nc = c + j
                # Check boundary conditions before accessing the grid
                if 0 <= nr < self.__size and 0 <= nc < self.__size:
                    count += self.__grid[nr, nc]
        return count

    def evolve(self):
        """
        Computes the next generation of the population based on standard rules:
        1. Dead cell with exactly 3 neighbors -> Reincarnates (1).
        2. Alive cell with 2 or 3 neighbors -> Stays alive (1).
        3. All other cases -> Dies (0).
        """
        # Create a fresh grid for the next generation
        new_grid = np.zeros((self.__size, self.__size), dtype=int)
        for r in range(self.__size):
            for c in range(self.__size):
                neighbors = self.count_neighbors(r, c)
                is_alive = self.__grid[r, c]
                
                if is_alive == 0 and neighbors == 3:
                    new_grid[r, c] = 1 # Reincarnate
                elif is_alive == 1 and (neighbors == 2 or neighbors == 3):
                    new_grid[r, c] = 1 # Stay alive
                else:
                    new_grid[r, c] = 0 # Die
        self.__grid = new_grid