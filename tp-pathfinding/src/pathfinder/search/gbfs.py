from ..models.grid import Grid
from ..models.frontier import PriorityQueueFrontier
from ..models.solution import NoSolution, Solution
from ..models.node import Node


class GreedyBestFirstSearch:
    @staticmethod
    def search(grid: Grid) -> Solution:
        """Find path between two points in a grid using Greedy Best First Search

        Args:
            grid (Grid): Grid of points

        Returns:
            Solution: Solution found
        """
        # Initialize root node
        root = Node("", state=grid.initial, cost=0, parent=None, action=None)

        # Initialize reached with the initial state
        reached = {}
        reached[root.state] = root.cost

        # Initialize frontier with PriorityQueueFrontier
        frontier = PriorityQueueFrontier()
        
        # Priority for GBFS is only the heuristic: f(n) = h(n)
        # We calculate Manhattan distance inline
        h_root = abs(grid.initial[0] - grid.end[0]) + abs(grid.initial[1] - grid.end[1])
        frontier.add(root, h_root)

        # Apply initial objective test
        if grid.objective_test(root.state):
            return Solution(root, reached)

        # Search loop
        while not frontier.is_empty():
            
            # Remove the node with the lowest heuristic value (pop)
            node = frontier.pop()

            # Explore possible actions
            for action in grid.actions(node.state):
                
                # Get the successor state
                successor = grid.result(node.state, action)

                # Process only if this successor has not been reached
                if successor not in reached:
                    
                    # Mark the successor as reached
                    reached[successor] = True
                    
                    # Calculate cumulative path cost g(n) for the node structure
                    new_cost = node.cost + grid.individual_cost(node.state, action)
                    
                    # Initialize the son node
                    son = Node(
                        "", 
                        successor, 
                        cost=new_cost, 
                        parent=node, 
                        action=action
                    )

                    # Check if the successor is the goal
                    if grid.objective_test(successor):
                        return Solution(son, reached)

                    # Calculate heuristic for the successor (Manhattan distance)
                    h_successor = abs(successor[0] - grid.end[0]) + abs(successor[1] - grid.end[1])
                    
                    # Add son to frontier using ONLY the heuristic as priority
                    frontier.add(son, h_successor)

        # If no solution is found
        return NoSolution(reached)

        
