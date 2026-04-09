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
        if root.state == grid.end:
            return Solution(root, reached)



        # Search loop
        while not frontier.is_empty():
            
            # Remove a node from the frontier (FIFO)
            current_node = frontier.remove()

            # Get all possible neighbours using the grid's method
            successors = grid.get_neighbours(current_node.state)

            for action, next_state in successors.items():

                # Process only if this state has not been reached before
                if next_state not in reached:
                    
                    # Mark the state as explored before adding it to the frontier
                    reached[next_state] = True
                    
                    # Calculate cumulative path cost using 'get_cost'
                    new_cost = current_node.cost + grid.get_cost(next_state)
                    
                    # Create the child node linking it to its parent
                    child_node = Node(
                        value="", 
                        state=next_state, 
                        cost=new_cost, 
                        parent=current_node, 
                        action=action
                    )

                    #  Check if this child is the goal
                    if next_state == grid.end:
                        return Solution(child_node, reached)

                    # Add the child node to the frontier for future expansion
                    frontier.add(child_node)

        # If the frontier is empty, return NoSolution
        return NoSolution(reached)