import turtle
from sun import Sun
from planet import Planet
from solar_system import SolarSystem


class Simulation:
    def __init__(self, solar_system: SolarSystem, width: int, height: int, num_periods: int):
        self.__solar_system = solar_system
        self.__width = width
        self.__height = height
        self.__num_periods: int = num_periods
        self.__t = turtle.Turtle()
        self.__t.hideturtle()
        self.__screen = turtle.Screen()
        self.__screen.setup(width=self.__width, height=self.__height)
        self.__screen.bgcolor("black")
        self.__t.clear()

    def run(self):
        self.__solar_system.show_planets()
        for a_move in range(self.__num_periods):
            self.__solar_system.move_planets()
            self.__solar_system.move_planets()
            # sleep(.1)
        self.freeze()

    def freeze(self):
        self.__screen.exitonclick()

if __name__ == "__main__":
    solar_system = SolarSystem()
    simulation = Simulation(solar_system, 800, 800, 150000)

    sol = Sun("Sol", 15, 1000000000000000, 5800, 0, 0)
    solar_system.add_sun(sol)
# -------------------------------------------------------------------
    mercury = Planet("MERCURY", 2, 0.0553, 40, 34.6, 20.0, -20.42, 35.38, "gray")
    solar_system.add_planet(mercury)

    venus = Planet("VENUS", 4, 0.815, 55, -47.6, 27.5, -17.42, -30.17, "orange")
    solar_system.add_planet(venus)

    earth = Planet("EARTH", 4, 1.0, 65, 0.0, -65.0, 32.04, 0.0, "dodger blue")
    solar_system.add_planet(earth)

    mars = Planet("MARS", 3, 0.107, 80, 40.0, 69.3, -25.01, 14.44, "red")
    solar_system.add_planet(mars)

    jupiter = Planet("JUPITER", 10, 317.8, 148, -139.1, -50.6, 7.26, -19.96, "tan")
    solar_system.add_planet(jupiter)

    saturn = Planet("SATURN", 9, 95.2, 201, 154.0, -129.2, 11.71, 13.96, "khaki")
    solar_system.add_planet(saturn)

    uranus = Planet("URANUS", 6, 14.5, 285, -49.5, 280.7, -15.07, -2.66, "light blue")
    solar_system.add_planet(uranus)

    neptune = Planet("NEPTUNE", 6, 17.1, 356, -178.0, -308.3, 11.86, -6.85, "royal blue")
    solar_system.add_planet(neptune)

    simulation.run()