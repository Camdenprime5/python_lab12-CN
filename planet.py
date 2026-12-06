class Planet:
    """Represents a planet orbiting a sun."""

    def __init__(self, name, radius, mass, distance, vel_x, vel_y, color):
        self.name = name
        self.radius = radius
        self.mass = mass
        self.distance = distance
        self.x = float(distance)
        self.y = 0.0
        self.vel_x = float(vel_x)
        self.vel_y = float(vel_y)
        self.color = color

    def get_mass(self):
        return self.mass

    def get_distance(self):
        return self.distance

    def get_x_pos(self):
        return self.x

    def get_y_pos(self):
        return self.y

    def get_x_vel(self):
        return self.vel_x

    def get_y_vel(self):
        return self.vel_y

    def set_x_vel(self, new_x_vel):
        self.vel_x = new_x_vel

    def set_y_vel(self, new_y_vel):
        self.vel_y = new_y_vel

    def set_distance(self, new_distance):
        self.distance = new_distance

    def move_to(self, new_x, new_y):
        self.x = new_x
        self.y = new_y

    def __str__(self):
        return (
            f"{self.name}: position=({self.x:.3f}, {self.y:.3f}), "
            f"velocity=({self.vel_x:.3f}, {self.vel_y:.3f}), "
            f"distance={self.distance:.3f}"
        )
