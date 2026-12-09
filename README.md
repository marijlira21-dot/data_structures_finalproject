#Notre Dame Pathfinding Map - Campus Pathfinder & Interactive Map Visualizer

This program finds the shortest walking path between two Notre Dame buildings using Dijkstra's algorithm, then draws the route on an interactive campus map. I started this project because ever since freshman year, I have been basically using the same paths to go from my dorm to class buildings. Then this year my friends told me there are some quicker paths that would make me spend less time walking. This motivated me to map the Notre Dame campus and create a pathfinder based on the Dijkstra algorithm to help me find the quickest ways to my classes.

How to Run: python3 codefile.py (to run the project, its final version with the graphs)
            python3 run_on_terminal.py (to run the raw dijkstra coding, that works but asking for the user input on the terminal and showing a list of buildings separated by arrows for the path)


Project Coding Files:

    -codefile.py: The main program based on Dijkstra's algorithm HW10B (my bootstrap project)

        -Main file with the project. find_shorter_path(origin, destination, graph) runs Dijkstra's algorithm. generate_path(origin, destination, path) rebuilds the route based on the quickest path found. Main asks the user for the start and destination buildings, runs the search, and prints the route.

    -run_on_terminal.py: The first version of the project: plain Dijkstra in the terminal, with no map or matplotlib

        -This is the first version of the project, before I added any visuals. It uses the same Dijkstra logic as codefile.py, but everything happens in the terminal. It imports the graph from campus_data.py. Then it asks for the starting building and the destination with input(). If a name isn't in the map, it asks again. Write finish to stop the program.
    

    -campus_data.py: Every building and the distances to its adjacent  (the dataset I created)

        -This file holds the data set I created in the shape of a dictionary to use in the code (the building and its distance to the adjacent ones)

    -campus_nodes.csv: The x/y coordinates adapted with AI from my campus_data file and used to place each building on the map

    -visuals.py: The matplotlib map creation, route colors, animation, and hover labels. 

        -This file draws the map with matplotlib. Each building is plotted as a node, and each walkway as a line between two nodes. The shortest route is highlighted in color and animated.

Design Choices:

    -For the final project I made some final design choices to make sure it looked good. One of them was making the dropdown with options for the names of the buildings in the map so you can choose from it. This idea came from seeing that my code was case sensitive and if I put the name of a building any differently than how it is on the dictionary, it would fail and show the building doesn't exist. With the dropdown that mistake will not happen. I also wanted the names to not be showing on the map all the time, because if they were it would be too much information. So to avoid that I put the hovering feature, where the names only show when you hover the cursor over them.


Bootstrap Project:
    My bootstrap project was the HW10B. What changed from it?
        Nodes: airports as integers became buildings as strings. 
        Weights: flight prices as whole numbers became walking distances in meters, as decimals.
        Graph type: dict[int, dict[int, int]] became Dict[str, Dict[str, float]].
        read_graph() was removed because my graph is already a dictionary in campus_data.py. 
        Renamed functions: find_cheapest_flight_plan became find_shorter_path, and generate_flight_path became generate_path.
        variables: cost, airport, price and plan became distance, building, meters and path.
        Input: command-line arguments became input() asked twice, with a check that each building exists.
        Output: Cost: $X, Plan: ... became the buildings with arrows plus total meters, and later the matplotlib map.

Use of AI:
    I used AI (the class notebook and Claude) to help me transform my data (that was in list format) into a dictionary. I also used AI to help me develop visuals.py, adding the animations, colors and making the project look pretty.