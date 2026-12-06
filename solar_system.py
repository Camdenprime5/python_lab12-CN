import math

from universal_gravity import UniversalGravity as U


class SolarSystem:
    """Manages a sun and the planets that orbit it."""

    def __init__(self):
        self.the_sun = None
        self.planets = []

    def add_sun(self, the_sun):
        self.the_sun = the_sun

    def add_planet(self, new_planet):
        self.planets.append(new_planet)

    def show_planets(self):
        for planet in self.planets:
            print(planet)

    def move_planets(self):
        if self.the_sun is None:
            raise ValueError("A sun must be added before planets can be moved.")

        dt = 0.001

        for planet in self.planets:
            planet.move_to(
                planet.get_x_pos() + dt * planet.get_x_vel(),
                planet.get_y_pos() + dt * planet.get_y_vel()
            )

            dist_x = self.the_sun.get_x_pos() - planet.get_x_pos()
            dist_y = self.the_sun.get_y_pos() - planet.get_y_pos()
            new_distance = math.sqrt(dist_x ** 2 + dist_y ** 2)

            if new_distance == 0:
                raise ValueError("A planet cannot occupy the same position as the sun.")

            planet.set_distance(new_distance)

            acc_x = U.G * self.the_sun.get_mass() * dist_x / new_distance ** 3
            acc_y = U.G * self.the_sun.get_mass() * dist_y / new_distance ** 3

            planet.set_x_vel(planet.get_x_vel() + dt * acc_x)
            planet.set_y_vel(planet.get_y_vel() + dt * acc_y)
