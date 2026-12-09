import sys

#removed default dict because my file will be already a dict now
from heapq       import heappop, heappush
from typing      import Iterator, Dict, Optional, Tuple
from visuals     import load_building_coordinates, run_campus_app

from campus_data import CAMPUS

NOT_FOUND = "This building doesn't exist or is not in the project data scope. Try fixing grammar or choose another building"
EXIT_WORD = "finish"

# # Types

Graph = Dict[str, Dict[str, float]] #changed ints to strings (names) and float (distances)
Path  = Dict[str, str]

# Functions
#I did not read the read graph function from the homework because I am not reading lines and transforming into a dictionary anymore

def find_shorter_path(origin: str, destination: str, graph: Graph) -> Tuple[Optional[float], Path]: #changed ints into strs and float
    if origin not in graph or destination not in graph:
        print("This building doesn't exist or is not in the project data scope. Try fixing grammar or choose another building")
        
    frontier = [(0, origin)] #the first argument, the origin, where the path starts
    best = {origin: 0} #only path we know for now is origin to origin and its best path is 0
    visited = set()
    path = {} #this is where we will add the cheapest flight paths
    
    while frontier: #keep going as long as frontier is not empty
        distance, building = heappop(frontier) #heap because what you are popping is always sorted --> Always explore the cheapest

        if building == destination:
            return distance, path #if the building we pop from frontier is our destination we are done, we finished what we wanted, this is minnimum

        if building in visited: #if building was already visited by algorithm ignore it
            continue
        else:
            visited.add(building)

        for neighbor, meters in graph[building].items(): #look at my project notes to understand how this works exactly if I forget
            new_distance = distance + meters
            if neighbor not in best or new_distance < best[neighbor]:
                best[neighbor] = new_distance 
                path[neighbor] = building
                heappush(frontier, (new_distance , neighbor))
                
    return None, path


def generate_path(origin: str, destination: str, path: Path) -> Iterator[str]:
    if destination == origin:
        yield origin #origin is destination so that is the only thing in path
    else:
        for building in generate_path(origin, path[destination], path):
            yield building #path to reach destination c for example could be a->b, so this yield will return a then b (both airports in the plan to reach that destination)
        yield destination #then this yield will show the last step of the path which is destination, which is c

def main(args=None) -> None:
    print(f"Type '{EXIT_WORD}' at any prompt to end the program.")

    coords = load_building_coordinates("campus_nodes.csv")
    run_campus_app(CAMPUS, coords, find_shorter_path, generate_path, EXIT_WORD)
    print("Program finished.")

    while True:
        origin = input("Write the name of the starting building: ")
        if origin == EXIT_WORD:
            break
        if origin not in CAMPUS:
            print(NOT_FOUND)
            return

        destination = input("Write the name of the destination building: ")
        if destination == EXIT_WORD:
            break
        if destination not in CAMPUS:
            print(NOT_FOUND)
            return

        distance, path = find_shorter_path(origin, destination, CAMPUS)
        if distance is None:
            print("No walking route between those buildings")
        else:
            # Convert generator yield into a full list of building names
            route_nodes = list(generate_path(origin, destination, path))
            print(f"distance: {distance:.2f} m, Route: {' -> '.join(route_nodes)}")


        print()

    print("Program finished.")


if __name__ == '__main__':
    main()