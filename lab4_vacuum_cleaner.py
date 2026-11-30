class VacuumAgent:
    def __init__(self, environment):
        self.env = environment
        self.position = 'A'
        self.performance = 0

    def perceive(self):
        return self.position, self.env[self.position]

    def act(self):
        location, status = self.perceive()
        if status == 'Dirty':
            self.clean()
        else:
            self.move()

    def clean(self):
        print(f"Cleaning {self.position}")
        self.env[self.position] = 'Clean'
        self.performance += 10

    def move(self):
        if self.position == 'A':
            self.position = 'B'
        else:
            self.position = 'A'
        print(f"Moving to {self.position}")
        self.performance -= 1

    def run(self, steps):
        for step in range(steps):
            print(f"\nStep {step + 1}:")
            location, status = self.perceive()
            print(f"  Position: {location}, Status: {status}")
            self.act()
            print(f"  Environment: {self.env}")
        print(f"\nTotal Performance Score: {self.performance}")

environment = {'A': 'Dirty', 'B': 'Dirty'}
agent = VacuumAgent(environment)
agent.run(6)
