from ..models.grid import Grid
from ..models.frontier import PriorityQueueFrontier
from ..models.solution import NoSolution, Solution
from ..models.node import Node


class UniformCostSearch:
    @staticmethod
    def search(grid: Grid) -> Solution:
        """Find path between two points in a grid using Uniform Cost Search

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

        # Initialize priority queue frontier
        frontier = PriorityQueueFrontier()
        
        # In UCS, priority is simply the cumulative cost g(n)
        frontier.add(root, root.cost)

        # Apply initial objective test
        if grid.objective_test(root.state):
            return Solution(root, reached)

        # Search loop
        while not frontier.is_empty():
            
            # Remove the node with the lowest cumulative cost (pop)
            node = frontier.pop()

            # Explore possible actions
            for action in grid.actions(node.state):
                
                # Get the successor state
                successor = grid.result(node.state, action)

                # Calculate cumulative path cost g(n)
                # new_cost = current_node_cost + step_cost
                new_cost = node.cost + grid.individual_cost(node.state, action)

                # Process if successor is new OR we found a cheaper path to it
                if successor not in reached or new_cost < reached[successor]:
                    
                    # Update reached with the lowest cost found
                    reached[successor] = new_cost
                    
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

                    # Add the son to the frontier using its cost as priority
                    frontier.add(son, new_cost)

        # If the frontier is empty and no goal was reached
        return NoSolution(reached)

        
