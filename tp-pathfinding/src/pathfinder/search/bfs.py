from ..models.grid import Grid
from ..models.frontier import QueueFrontier
from ..models.solution import NoSolution, Solution
from ..models.node import Node


class BreadthFirstSearch:
    @staticmethod
    def search(grid: Grid) -> Solution:
        """Find path between two points in a grid using Breadth First Search

        Args:
            grid (Grid): Grid of points

        Returns:
            Solution: Solution found
        """
        # Initialize root node
        root = Node("", state=grid.initial, cost=0, parent=None, action=None)

        # Initialize reached with the initial state
        reached = {}
        reached[root.state] = True

        # Initialize frontier with the root node
        frontier = QueueFrontier()
        frontier.add(root)
        

        # Check if the start state is already the goal
        if grid.objective_test(root.state):
            return Solution(root, reached)
        


        # Search loop
        while not frontier.is_empty():
            
            # Remove a node from the frontier (FIFO)
            node = frontier.remove()

            for action in grid.actions(node.state):

                # Get the successor state using the action
                successor = grid.result(node.state, action)


                # Process only if this state has not been reached before
                if successor not in reached:
                    
                    # Mark the successor as reached
                    reached[successor] = True
                    
                    # Calculate cumulative path cost
                    new_cost = node.cost + grid.individual_cost(node.state, action)
                    
                    # Create the son node linking it to its parent
                    son = Node(
                        value="", 
                        state=successor, 
                        cost=new_cost, 
                        parent=node, 
                        action=action
                    )

                    #  Check if this son is the goal
                    if grid.objective_test(successor):
                        return Solution(son, reached)

                    # Add the son node to the frontier for future expansion
                    frontier.add(son)

        # If the frontier is empty, return NoSolution
        return NoSolution(reached)