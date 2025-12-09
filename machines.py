# Kirby Air Ride Machines Data
# Each machine has base stats that affect combo performance

class Machine:
    def __init__(self, name, top_speed, boost, weight, turn, charge):
        self.name = name
        self.top_speed = top_speed  # Base top speed stat
        self.boost = boost          # Base boost stat
        self.weight = weight        # Affects handling
        self.turn = turn            # Turning ability
        self.charge = charge        # Charge speed for boost

# List of machines from Kirby Air Ride
# Stats are on a scale of 0-100
MACHINES = [
    Machine("Warp Star", 70, 65, 50, 60, 55),
    Machine("Compact Star", 55, 50, 30, 80, 70),
    Machine("Winged Star", 75, 60, 40, 70, 50),
    Machine("Shadow Star", 90, 85, 60, 40, 45),
    Machine("Formula Star", 95, 70, 45, 35, 40),
    Machine("Rocket Star", 85, 95, 55, 30, 60),
    Machine("Jet Star", 80, 80, 50, 50, 55),
    Machine("Slick Star", 65, 55, 35, 90, 65),
    Machine("Swerve Star", 60, 60, 40, 95, 60),
    Machine("Turbo Star", 88, 90, 65, 45, 50),
    Machine("Bulk Star", 70, 75, 90, 25, 40),
    Machine("Wagon Star", 50, 45, 85, 40, 35),
    Machine("Wheelie Bike", 75, 70, 55, 55, 60),
    Machine("Wheelie Scooter", 60, 55, 40, 75, 70),
    Machine("Rex Wheelie", 80, 75, 70, 45, 55),
    Machine("King Dedede", 65, 80, 95, 20, 30),
    Machine("Meta Knight", 85, 85, 45, 65, 65),
    Machine("Hydra", 100, 100, 80, 30, 25),
    Machine("Dragoon", 98, 95, 50, 55, 45),
    Machine("Flight Warp Star", 72, 58, 45, 65, 60),
]

def get_machine(index):
    """Get a machine by index"""
    return MACHINES[index % len(MACHINES)]

def get_machine_count():
    """Get total number of machines"""
    return len(MACHINES)
