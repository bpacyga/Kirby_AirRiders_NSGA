# Kirby Air Ride Machines Data
# Each machine has base stats that affect combo performance

class Machine:
    def __init__(self, name, topspeed, boost, charge, turn, grip, lift, airspeed, offense, hp, weight):
        self.name = name
        self.top_speed = topspeed
        self.boost = boost
        self.charge = charge
        self.turn = turn
        self.grip = grip
        self.lift = lift
        self.air_speed = airspeed
        self.offense = offense
        self.hp = hp
        self.weight = weight

# List of machines from Kirby Air Riders
MACHINES = [
    Machine("Warp Star", 44, 22, 100, 110, 100, 110, 21, 24, 50, 30),
    Machine("Winged Star", 37, 18, 80, 85, 70, 160, 30, 18, 45, 24),
    Machine("Shadow Star", 35, 23, 95, 130, 120, 80, 17, 51, 35, 22.5),
    Machine("Wagon Star", 45, 0, 0, 40, 150, 50, 12, 48, 100, 54),
    Machine("Slick Star", 42, 21, 115, 150, 40, 85, 18, 21, 45, 22.5),
    Machine("Formula Star", 70, 12, 50, 60, 75, 70, 15, 27, 55, 36),
    Machine("Bulk Star", 52, 10, 150, 45, 120, 65, 14, 54, 95, 51),
    Machine("Rocket Star", 40, 36, 180, 60, 70, 100, 19, 19.5, 45, 25.5),
    Machine("Swerve Star", 47, 34, 140, 0, 100, 50, 14, 60, 70, 48),
    Machine("Turbo Star", 44, 28, 120, 120, 110, 90, 19, 27, 50, 28.5),
    Machine("Jet Star", 35, 19, 100, 70, 75, 150, 32, 15, 40, 21),
    Machine("Wheelie Bike", 44, 24, 110, 135, 90, 60, 14, 25.5, 50, 27),
    Machine("Rex Wheelie", 47, 25, 105, 120, 100, 65, 15, 39, 65, 36),
    Machine("Wheelie Scooter", 43, 26, 120, 180, 140, 70, 16, 12, 30, 15),
    Machine("Hop Star", 44, 22, 100, 120, 100, 130, 24, 21, 45, 24),
    Machine("Vampire Star", 40, 20, 90, 115, 95, 110, 21, 48, 30, 21),
    Machine("Paper Star", 36, 17, 80, 150, 120, 140, 25, 9, 20, 9),
    Machine("Chariot", 41, 21, 95, 90, 110, 60, 14, 42, 70, 39),
    Machine("Battle Chariot", 47, 18, 60, 90, 130, 30, 12, 45, 80, 45),
    Machine("Tank Star", 45, 14, 80, 70, 160, 40, 11, 42, 90, 49.5),
    Machine("Transform Star", 42, 22, 105, 110, 100, 100, 21, 28.5, 55, 31.5),
    Machine("Bull Tank", 54, 15, 70, 60, 150, 40, 11, 54, 100, 57),
]

def get_machine(index):
    """Get a machine by index"""
    return MACHINES[index % len(MACHINES)]

def get_machine_count():
    """Get total number of machines"""
    return len(MACHINES)
