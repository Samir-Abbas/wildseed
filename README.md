# Wildseed — Procedural Forest

A small Python resource-gathering game built with Turtle and Tkinter. Originally an experiment in recursive tree generation, the project is a starting point for a larger procedural survival game.

## Features

- Five procedurally generated trees with random branch lengths, angles and trunk thicknesses.
- Recursive branching with progressively thinner branches and green leaf endpoints.
- Independent, clickable trees with branch and leaf hit detection.
- Wood rewards based on the actual number of wooden segments, including the trunk and all sub-branches.
- Live inventory and remaining-tree counter.
- Forest regeneration without resetting the wood inventory.
- Embedded Turtle graphics and a Tkinter inventory panel in one window.
- No third-party Python packages required.

## Getting started

### Requirements

- Python 3 with Tkinter and Turtle available.
- A desktop environment capable of opening graphical windows.

Tkinter is included with standard Windows Python installations in most cases. Some Linux distributions require a separate system Tk package.

### Running the game

Save the game source as `main.py`, then run:

```bash
python main.py
```

On systems where Python 3 is invoked as `python3`, use `python3 main.py` instead.

## Controls

| Action | Control |
| --- | --- |
| Harvest a tree | Left-click a branch, trunk or leaf |
| Generate a new forest | Click **Generate Forest** |
| Exit | Close the application window |

Harvesting removes only the selected tree and adds its wood to the inventory. Each wooden segment is worth one wood; leaf dots are not counted.

## How it works

Each tree owns a separate `RawTurtle` instance and stores its branch geometry, leaf positions and wood count. The recursive generation algorithm starts with a trunk thickness of 3–5, creates 2–3 child branches at each non-terminal segment, and reduces thickness by one at every level. At thickness 1, it draws a green leaf dot and stops recursion.

Wood is counted during drawing, so harvesting never needs to regenerate the tree. Click detection uses the distance between the cursor and stored branch segments or leaf positions.

The graphics are rendered through a `TurtleScreen` embedded in a Tkinter canvas. Animation is disabled and the screen is refreshed after generation or harvesting.

## Roadmap

Ideas for future development (not implemented yet):

- [ ] Player character and WASD movement
- [ ] Camera tracking and world scrolling
- [ ] Seeded, chunk-based procedural terrain
- [ ] Additional resources such as stone, ores and plants
- [ ] Crafting, tools and equipment
- [ ] Tree regrowth and resource respawning
- [ ] Inventory slots and item management
- [ ] Save/load using JSON or SQLite
- [ ] Performance improvements and automated tests
- [ ] Improved graphics and sound

## Project status

Early prototype / work in progress. The current scope is forest generation and resource gathering, not a complete survival game. The GUI has not yet been interactively verified across platforms. Inventory and world state are currently held in memory and are lost when the application closes.

## Technologies

Python · Turtle · Tkinter · Object-oriented programming · Recursion · Procedural generation · Geometric hit detection
