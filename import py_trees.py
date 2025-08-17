import py_trees
import time

class MoveTowardsRoomDoor(py_trees.behaviour.Behaviour):
    def __init__(self):
        super().__init__("Move Towards Room Door")
        
    def update(self):
        print("Moving towards the door of the room")
        return py_trees.common.Status.SUCCESS

class IsRoomDoorClosed(py_trees.behaviour.Behaviour):
    def __init__(self):
        super().__init__("Is Room Door Closed?")
        
    def update(self):
        print("Is the room door closed? Yes")
        return py_trees.common.Status.SUCCESS

class OpenRoomDoor(py_trees.behaviour.Behaviour):
    def __init__(self):
        super().__init__("Open Room Door")
        
    def update(self):
        print("Opening the room door")
        return py_trees.common.Status.SUCCESS

class EnterRoom(py_trees.behaviour.Behaviour):
    def __init__(self):
        super().__init__("Enter Room")
        
    def update(self):
        print("Entering the room")
        return py_trees.common.Status.SUCCESS

class MoveTowardsFridgeDoor(py_trees.behaviour.Behaviour):
    def __init__(self):
        super().__init__("Move Towards Fridge Door")
        
    def update(self):
        print("Moving towards the door of the fridge")
        return py_trees.common.Status.SUCCESS

class IsFridgeDoorClosed(py_trees.behaviour.Behaviour):
    def __init__(self):
        super().__init__("Is Fridge Door Closed?")
        
    def update(self):
        print("Is the fridge door closed? Yes")
        return py_trees.common.Status.SUCCESS

class OpenFridgeDoor(py_trees.behaviour.Behaviour):
    def __init__(self):
        super().__init__("Open Fridge Door")
        
    def update(self):
        print("Opening the fridge door")
        return py_trees.common.Status.SUCCESS

class FindApple(py_trees.behaviour.Behaviour):
    def __init__(self):
        super().__init__("Find Apple")
        
    def update(self):
        print("Finding the apple")
        return py_trees.common.Status.SUCCESS

class PickApple(py_trees.behaviour.Behaviour):
    def __init__(self):
        super().__init__("Pick Apple")
        
    def update(self):
        print("Picking the apple")
        return py_trees.common.Status.SUCCESS

class CloseFridgeDoor(py_trees.behaviour.Behaviour):
    def __init__(self):
        super().__init__("Close Fridge Door")
        
    def update(self):
        print("Closing the fridge door")
        return py_trees.common.Status.SUCCESS

class ExitRoom(py_trees.behaviour.Behaviour):
    def __init__(self):
        super().__init__("Exit Room")
        
    def update(self):
        print("Exiting the room")
        return py_trees.common.Status.SUCCESS

def create_behavior_tree():
    root = py_trees.composites.Sequence(name="Root", memory=True)
    
    # Enter room sequence
    enter_room_sequence = py_trees.composites.Sequence(name="Enter Room Sequence", memory=True)
    enter_room_sequence.add_child(MoveTowardsRoomDoor())
    
    door_check = py_trees.composites.Sequence(name="Door Check", memory=True)
    door_check.add_child(IsRoomDoorClosed())
    door_check.add_child(OpenRoomDoor())
    
    enter_room_sequence.add_child(door_check)
    enter_room_sequence.add_child(EnterRoom())
    
    # Fridge interaction sequence
    fridge_sequence = py_trees.composites.Sequence(name="Fridge Sequence", memory=True)
    fridge_sequence.add_child(MoveTowardsFridgeDoor())
    
    fridge_door_check = py_trees.composites.Sequence(name="Fridge Door Check", memory=True)
    fridge_door_check.add_child(IsFridgeDoorClosed())
    fridge_door_check.add_child(OpenFridgeDoor())
    
    fridge_sequence.add_child(fridge_door_check)
    fridge_sequence.add_child(FindApple())
    fridge_sequence.add_child(PickApple())
    fridge_sequence.add_child(CloseFridgeDoor())
    
    # Exit room sequence
    exit_sequence = py_trees.composites.Sequence(name="Exit Sequence", memory=True)
    exit_sequence.add_child(MoveTowardsRoomDoor())
    exit_sequence.add_child(ExitRoom())
    
    # Build the entire tree
    root.add_child(enter_room_sequence)
    root.add_child(fridge_sequence)
    root.add_child(exit_sequence)
    
    return root

def main():
    py_trees.logging.level = py_trees.logging.Level.INFO
    behavior_tree = create_behavior_tree()
    
    # Setup the tree
    tree = py_trees.trees.BehaviourTree(behavior_tree)
    
    # Print the tree structure
    print(py_trees.display.unicode_tree(tree.root, show_status=True))
    
    # Execute the tree
    tree.setup(timeout=15)
    
    # Manually tick the tree until completion
    while tree.root.status != py_trees.common.Status.SUCCESS:
        tree.tick()
        time.sleep(0.5)  # Slow down execution for readability
        print("\n--- Next Tick ---\n")

if __name__ == "__main__":
    main()