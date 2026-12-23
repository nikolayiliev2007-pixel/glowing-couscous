# glowing-couscous
Conways game of Life project

## Python environment

Create and activate a project-local virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install project dependencies with `python -m pip install <package>` as needed.


Modifications:
1.When cells are made the surrounding don't dissapear (more cells)
2. Case: when there are no cells left

Developer 1                                      	Developer 2
Logic: Grid class and cell storage	              Logic: Neighbour counting
Logic: Cell manipulation	                        Logic: Conway's rules
Logic: Random grid generation	                    Logic: Next generation calculation
Graphics: Pygame initialization	                  Graphics: Grid and cell rendering
Graphics: Mouse interaction	                      Graphics: Play/pause and speed controls
Feature: Saving and loading	                      Feature: Predefined patterns
Testing: Grid unit tests	                        Testing: Simulation unit tests
