# Notre Dame Pathfinding Map
### Campus Pathfinder & Interactive Map Visualizer

This program finds the shortest walking path between two Notre Dame buildings using Dijkstra's algorithm, then draws the route on an interactive campus map.

I started this project because ever since freshman year, I have been basically using the same paths to go from my dorm to class buildings. Then this year my friends told me there are some quicker paths that would make me spend less time walking. This motivated me to map the Notre Dame campus and create a pathfinder based on the Dijkstra algorithm to help me find the quickest ways to my classes.

Link to the document where I planned the project: https://docs.google.com/document/d/1uz7pxfeaBNN4nBI4SkkJmqknW3jaVgCGlXxrHxtHmCE/edit?usp=sharing
---

## How to Run

**Final version (with the graphs):**
```
python3 codefile.py
```

**Raw Dijkstra version** (works by asking for user input in the terminal and showing the path as a list of buildings separated by arrows):
```
python3 run_on_terminal.py
```

---

## Project Coding Files

### `codefile.py`
**The main program, based on Dijkstra's algorithm from HW10B (my bootstrap project).**

This is the main file of the project.
- `find_shorter_path(origin, destination, graph)` runs Dijkstra's algorithm.
- `generate_path(origin, destination, path)` rebuilds the route based on the quickest path found.
- `main` asks the user for the start and destination buildings, runs the search, and prints the route.

### `run_on_terminal.py`
**The first version of the project: plain Dijkstra in the terminal, with no map or matplotlib.**

This is the first version of the project, before I added any visuals. It uses the same Dijkstra logic as `codefile.py`, but everything happens in the terminal. It imports the graph from `campus_data.py`, then asks for the starting building and the destination with `input()`. If a name isn't in the map, it asks again. Type `finish` to stop the program.

### `campus_data.py`
**Every building and the distances to its adjacent buildings (the data set I created).**

This file holds the data set I created, in the shape of a dictionary to use in the code (each building and its distance to the adjacent ones).

### `campus_nodes.csv`
**The x/y coordinates used to place each building on the map.** These were adapted with AI from my `campus_data.py` file.

### `visuals.py`
**The matplotlib map creation, route colors, animation, and hover labels.**

This file draws the map with matplotlib. Each building is plotted as a node, and each walkway as a line between two nodes. The shortest route is highlighted in color and animated.

---

## Design Choices

For the final project, I made some design choices to make sure it looked good:

- **Dropdown menu:** I added a dropdown with the names of the buildings in the map so you can choose from it. This idea came from seeing that my code was case sensitive, so if I typed the name of a building any differently than how it is in the dictionary, it would fail and say the building doesn't exist. With the dropdown, that mistake can't happen.
- **Hover labels:** I didn't want the names showing on the map all the time, because it would be too much information. To avoid that, I added a hover feature, where a building's name only shows when you hover the cursor over it.

---

## Bootstrap Project

My bootstrap project was **HW10B**. What changed from it?

- **Nodes:** airports as integers became buildings as strings.
- **Weights:** flight prices as whole numbers became walking distances in meters, as decimals.
- **Graph type:** `dict[int, dict[int, int]]` became `Dict[str, Dict[str, float]]`.
- **`read_graph()` was removed**, because my graph is already a dictionary in `campus_data.py`.
- **Renamed functions:** `find_cheapest_flight_plan` became `find_shorter_path`, and `generate_flight_path` became `generate_path`.
- **Variables:** `cost`, `airport`, `price` and `plan` became `distance`, `building`, `meters` and `path`.
- **Input:** command-line arguments became `input()` asked twice, with a check that each building exists.
- **Output:** `Cost: $X, Plan: ...` became the buildings with arrows plus total meters, and later the matplotlib map.

---

## Testing

### Real-life tests (timed walks)
After the project was ready, I used it to settle some of the discussions I was having with my friend about the quickest paths from my dorm, and I timed the difference by actually walking the paths.

| Route | My usual path | Path the program chose (just an overview, not specifically) | Time saved |
|---|---|---|---|
| **Lewis Hall → DeBartolo** | Main Circle, passing the Law School, then turning left | LaFortune, Cushing, DeBartolo | about 5 min |
| **Lewis Hall → Dillon Hall** | Grotto, Badin, South Dining Hall, Dillon | Main Building, God Quad, Dillon | about 3 min |
| **Lewis Hall → LaFortune** | By St. Edward's Hall, then the path behind to LaFortune | In front of Main Building, then crossing over to LaFortune | about 3 min |

### Adjacent-building tests
I also picked buildings that are directly connected and set them as the origin and the goal, to see if the program would take the direct path between them or another route because it's faster.

- I tested buildings around **South Quad**, Lewis and its adjacent buildings and some of the South Quad dorms.
- Even though these buildings are adjacent, when there was a faster path through another building, the algorithm took that path, because it's actually shorter.
- I did this about **20 times** with different adjacent buildings, and it worked well.


## Use of AI

I used AI (the class notebook and Claude) to help me transform my data (which was in list format) into a dictionary. I also used AI to help me develop `visuals.py`, adding the animations and colors and making the project look pretty.

**I don't know how to use markdown well, so after I wrote the entire readme by myself I asked Claude to help me format it.
