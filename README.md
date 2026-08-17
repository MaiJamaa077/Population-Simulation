# Cellular-Automata-Simulation

An object-oriented Python engine for simulating grid-based spatial evolution and population dynamics.

## Overview
This project is a computational simulation tool that models the evolution of entities on a discrete grid based on predefined algorithmic rules. Built around the Model-View-Controller (MVC) architectural pattern, it separates the complex logic of spatial evolution from the graphical user interface, ensuring a robust and scalable codebase.

## The Engineering Problem
Simulating dynamic systems (like urban growth, pedestrian flow, or structural deterioration over time) requires highly optimized algorithms that can evaluate thousands of states per iteration. This project serves as a proof-of-concept for handling spatial data matrices, algorithmic state updates, and real-time visualization—skills directly applicable to digital twin development and algorithmic design in the AEC industry.

## Architecture
The application is strictly modularized to separate data from presentation:
* **`PopulationModel.py`**: The data layer. Handles the matrix representation of the grid and the state of all entities.
* **`EvolutionController.py`**: The logic layer. Calculates the next generation based on neighbor-awareness algorithms (similar to Conway's Game of Life).
* **`GridViewer.py`**: The presentation layer. Renders the matrix into a visual UI and handles user interactions.

## Features
* **N-Dimensional Grid Handling**: Capable of processing large 2D matrices efficiently.
* **Pattern Recognition**: Tracks and simulates distinct spatial patterns across generations.
* **Modular MVC Design**: Allows the visualization engine to be swapped (e.g., from a basic GUI to web-based dashboards) without rewriting the core simulation logic.

## Examples & Results
*(Insert screenshot of the grid viewer here)*
The simulation correctly computes the stabilization, oscillation, or extinction of various initial seed patterns across hundreds of generations. 

## Future Improvements
* Vectorizing the neighbor-search algorithm using NumPy to handle massive grid sizes (10,000 x 10,000+).
* Adding IFC/BIM interoperability to map spatial grid data onto 3D building models (e.g., for egress simulation or spatial optimization).

---
*Project Context: Originally developed as part of academic coursework on object-oriented programming and data structures, and subsequently refined as a demonstration of software architecture.*
