class VacuumCleaner:
    def __init__(self, roomA, roomB, location):
        self.roomA = roomA
        self.roomB = roomB
        self.location = location

    def run(self):
        while True:

            # If current room is dirty, clean it
            if self.location == 'A' and self.roomA == "Dirty":
                print("Location: A -> Action: SUCK")
                self.roomA = "Clean"

            elif self.location == 'B' and self.roomB == "Dirty":
                print("Location: B -> Action: SUCK")
                self.roomB = "Clean"

            # If both rooms are clean, stop
            elif self.roomA == "Clean" and self.roomB == "Clean":
                print("Both rooms are clean -> Action: STOP")
                break

            # Move between rooms
            elif self.location == 'A':
                print("Location: A -> Action: MOVE RIGHT")
                self.location = 'B'

            elif self.location == 'B':
                print("Location: B -> Action: MOVE LEFT")
                self.location = 'A'


# Input
roomA = input("Enter status of Room A (Clean/Dirty): ")
roomB = input("Enter status of Room B (Clean/Dirty): ")
location = input("Enter vacuum location (A/B): ")

# Create agent
agent = VacuumCleaner(roomA, roomB, location)

# Run agent
agent.run()