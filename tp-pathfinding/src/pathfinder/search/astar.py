from ..models.grid import Grid
from ..models.frontier import PriorityQueueFrontier
from ..models.solution import NoSolution, Solution
from ..models.node import Node


class AStarSearch:
    @staticmethod
    def search(grid: Grid) -> Solution:
        """Find path between two points in a grid using A* Search

        Args:
            grid (Grid): Grid of points

        Returns:
            Solution: Solution found
        """
    
        
        # Initialize root node
        root = Node("", state=grid.initial, cost=0, parent=None, action=None)

        # Initialize reached with the initial stateand its cost
        reached = {}
        reached[root.state] = root.cost

        
        # Initialize priority queue frontier
        frontier = PriorityQueueFrontier()
        
        
        # Calculate h y f  (h = Manhattan)
        h = abs(grid.initial[0] - grid.end[0]) + abs(grid.initial[1] - grid.end[1])
        f = root.cost + h
        frontier.add(root, f)

        # Check if the start state is already the goal
        if grid.objective_test(root.state):
            return Solution(root, reached)

        # Search loop
        while not frontier.is_empty():
            
            # Remove node with the lowest f(n) from the frontier
            node = frontier.pop()

            # Explore possible actions
            for action in grid.actions(node.state):

                # Get the successor state
                successor = grid.result(node.state, action)

                # Calculate cumulative path cost + individual cost
                new_cost = node.cost + grid.individual_cost(node.state, action)

                # If the successor is new OR we found a cheaper path to it
                if successor not in reached or new_cost < reached[successor]:
                    
                    # Mark the successor with the new cost
                    reached[successor] = new_cost

                    # h = Manhattan distance manual for successor
                    h_successor = abs(successor[0] - grid.end[0]) + abs(successor[1] - grid.end[1])
                    f_successor = new_cost + h_successor
                    
                    # Initialize the son node
                    son = Node(
                        value="", 
                        state=successor, 
                        cost=new_cost, 
                        parent=node, 
                        action=action
                    )

                    # Apply objective test
                    if grid.objective_test(successor):
                        return Solution(son, reached)

                    # Add to frontier with priority
                    frontier.add(son, f_successor)

        # If no solution is found
        return NoSolution(reached)

        