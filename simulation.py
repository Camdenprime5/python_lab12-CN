class Simulation:
    """Runs a solar-system simulation for a fixed number of periods."""

    def __init__(self, solar_system, width, height, num_periods):
        self.solar_system = solar_system
        self.width = width
        self.height = height
        self.num_periods = num_periods

    def run(self):
        for period in range(1, self.num_periods + 1):
            self.solar_system.move_planets()
            print(f"Period {period}")
            self.solar_system.show_planets()
