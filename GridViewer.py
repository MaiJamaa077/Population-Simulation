# ------------------------------------------------------------------------------
# Course: Object-oriented Modelling and Programming in Engineering
# Title: Population Simulation
# File: GridViewer.py
# Description: Handles the 3D visualization of the population grid using
#              the vedo library, managing geometric objects and rendering.
# ------------------------------------------------------------------------------

from vedo import Plotter, Cube

class GridViewer:
    """
    Manages the visualization of the simulation grid.

    Attributes:
        __size (int): The dimension of the grid.
        __plotter (Plotter): The vedo plotter instance for rendering.
        __cells (dict): Dictionary mapping coordinates (r, c) to vedo.Cube objects.
    """
    
    def __init__(self, size):
        """
        Initializes the visualizer and creates the static grid of cubes.
        
        Args:
            size (int): The dimension of the grid.
        """
        self.__size = size
        # Set interactive=False so it doesn't stop the code until the end
        self.__plotter = Plotter(title="Population Simulation", bg='white', interactive=False)
        self.__cells = {}
        
        # Initialize a cube for every position in the grid
        for r in range(self.__size):
            for c in range(self.__size):
                # c is X, r is Y
                box = Cube(pos=(c, r, 0), side=0.95).color("gray")
                self.__cells[(r, c)] = box
        
        self.__plotter.add(list(self.__cells.values()))
        self.__plotter.show(resetcam=True) 
    
    @property
    def plotter(self):
        """Property to provide read access to the plotter (needed for controller)."""
        return self.__plotter

    def update_view(self, grid_data):
        """
        Updates the color of the cubes based on the current grid state.
        Alive cells are colored yellow, dead cells are colored gray.

        Args:
            grid_data (np.array): The current state of the population grid.
        """
        for r in range(self.__size):
            for c in range(self.__size):
                color = "yellow" if grid_data[r, c] == 1 else "gray"
                self.__cells[(r, c)].color(color)
        self.__plotter.render()

    def take_screenshot(self, filename):
        """
        Saves the current render window as an image file.

        Args:
            filename (str): The name/path of the file to save.
        """
        self.__plotter.screenshot(filename)