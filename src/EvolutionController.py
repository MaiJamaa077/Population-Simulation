# ------------------------------------------------------------------------------
# Course: Object-oriented Modelling and Programming in Engineering
# Title: Population Simulation
# File: EvolutionController.py
# Description: Controls the simulation loop, synchronizing the model logic
#              with the visual updates and handling file export.
# ------------------------------------------------------------------------------

class EvolutionController:
    """
    Orchestrates the simulation flow between the Model and the Viewer.

    Attributes:
        __model (PopulationModel): The logic handler for the grid.
        __view (GridViewer): The visualization handler.
        __pattern_id (int): Identifier for the selected pattern (used in filenames).
        __generation (int): Counter for the current generation steps.
    """

    def __init__(self, model, view, pattern_id):
        """
        Initializes the controller with model, view, and pattern settings.
        
        Args:
            model (PopulationModel): The biological model.
            view (GridViewer): The graphical interface.
            pattern_id (int): The ID of the pattern being simulated.
        """
        self.__model = model
        self.__view = view
        self.__pattern_id = pattern_id
        self.__generation = 1

    def run_simulation(self, max_gen):
        """
        Executes the simulation loop up to the maximum number of generations.
        Takes screenshots at specific target generations [1, 5, 10, 20, 50].

        Args:
            max_gen (int): The total number of generations to simulate.
        """
        targets = [1, 5, 10, 20, 50]
        
        while self.__generation <= max_gen:
            if self.__generation in targets:
                # Update the visualization to reflect current model state.
                # Note: We access .grid via the property in PopulationModel.
                self.__view.update_view(self.__model.grid)

                # Generate filename and save the visualization
                filename = f"pattern{self.__pattern_id}_gen{self.__generation}.jpg"
                self.__view.take_screenshot(filename)
                print(f"Saved: {filename}")
            
            # Advance the model to the next generation
            self.__model.evolve()
            self.__generation += 1
        
        # Enable interaction at the end of the simulation.
        # Note: We access .plotter via the property in GridViewer.
        self.__view.plotter.interactive().close()