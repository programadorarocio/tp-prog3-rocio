from ..models.grid import Grid
from ..models.frontier import StackFrontier
from ..models.solution import NoSolution, Solution
from ..models.node import Node


class DepthFirstSearch:
    @staticmethod
    def search(grid: Grid) -> Solution:
        """Find path between two points in a grid using Depth First Search

        Args:
            grid (Grid): Grid of points

        Returns:
            Solution: Solution found
        """
        # Initialize root node
        root = Node("", state=grid.initial, cost=0, parent=None, action=None)

        # Initialize expanded with the empty dictionary
        expanded = dict()

        # Initialize frontier with StackFrontier 
        frontier = StackFrontier()
        frontier.add(root)

        # Apply initial objective test to the root
        if grid.objective_test(root.state):
            expanded[root.state] = True
            return Solution(root, expanded)

        # Main Search Loop
        while not frontier.is_empty():
            
            # Remove the last node added
            node = frontier.remove()

            # Mark the state as expanded/visited when it is removed from the frontier
            expanded[node.state] = True

            # Explore possible actions from the current state
            for action in grid.actions(node.state):
                
                # Get the successor state resulting from the action
                successor = grid.result(node.state, action)

                # Process only if the successor state has not been expanded yet
                if successor not in expanded:
                    
                    # Calculate cumulative path cost
                    new_cost = node.cost + grid.individual_cost(node.state, action)
                    
                    # Initialize the son node linking it to the current node
                    son = Node(
                        "", 
                        successor, 
                        cost=new_cost, 
                        parent=node, 
                        action=action
                    )

                    # Check if the successor is the goal
                    if grid.objective_test(successor):
                        expanded[successor] = True # Mark goal as visited for visualization
                        return Solution(son, expanded)

                    # Add the son node to the frontier for further exploration
                    frontier.add(son)

        # If the frontier is empty and no solution was found
        return NoSolution(expanded)

        
