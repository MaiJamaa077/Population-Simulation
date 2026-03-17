# ------------------------------------------------------------------------------
# Course: Object-oriented Modelling and Programming in Engineering
# Title: Population Simulation
# File: SimulationTester.py
# Description: Main execution script. Defines configuration settings and
#              patterns, sets up the MVC components, and starts the simulation.
# ------------------------------------------------------------------------------

from PopulationModel import PopulationModel
from GridViewer import GridViewer
from EvolutionController import EvolutionController

# --- Settings ---
GRID_SIZE = 40  # 40 x 40 grid
PATTERN_NUMBER = 3 # Choose the pattern between the 3 patterns

# --- Patterns ---
# Block pattern
PATTERN_1 = [[1, 1],
             [1, 1]]

PATTERN_2 = [[1, 0, 0, 1, 0],
             [0, 0, 0, 0, 1],
             [1, 0, 0, 0, 1],
             [0, 1, 1, 1, 1]]


# Irregular pattern
PATTERN_3 = [[1, 1, 0, 0],
             [1, 1, 0, 0], 
             [0, 0, 0, 0],
             [0, 0, 0, 0], 
             [0, 0, 0, 0],
             [0, 1, 1, 1],
             [0, 1, 0, 0],
             [0, 0, 0, 1]]

# --- Setup ---
model = PopulationModel(size=GRID_SIZE)

# 1. Pick pattern
if PATTERN_NUMBER == 1:
    p = PATTERN_1
elif PATTERN_NUMBER == 2:
    p = PATTERN_2
else:
    p = PATTERN_3

# 2. Dynamic Centering: (Grid Middle - Pattern Middle)
start_row = (GRID_SIZE // 2) - (len(p) // 2)
start_col = (GRID_SIZE // 2) - (len(p[0]) // 2)
model.set_pattern(p, (start_row, start_col))

# 3. Connect and Start
view = GridViewer(size=GRID_SIZE)
controller = EvolutionController(model, view, pattern_id=PATTERN_NUMBER)
controller.run_simulation(max_gen=50)