# Kirby Air Ride Riders Data
# Each rider has modifiers that affect the final combo stats

class Rider:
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

# List of riders from Kirby Air Riders
RIDERS = [
    Rider("Kirby", 0.948, 1.08, 0.967, 0.994, 0.997, 0.989, 0.9, 0.977, 0.956, 0.973),
    Rider("King Dedede", 1.046, 0.8, 0.744, 0.747, 0.756, 0.747, 1.132, 1.044, 1.139, 1.044),
    Rider("Meta Knight", 0.919, 0.95, 0.836, 0.939, 1, 0.945, 1.2, 1.013, 1.02, 1),
    Rider("Waddle Dee", 0.919, 1.25, 1.2, 1.12, 1.25, 1.18, 0.78, 0.78, 0.8, 0.83),
    Rider("Bandana Dee", 0.942, 1.15, 1.138, 1.1138, 1.222, 1.194, 0.75, 0.889, 0.811, 0.889),
    Rider("Waddle Doo", 0.925, 1.2, 1.3, 0.919, 0.889, 1.138, 0.75, 0.856, 0.778, 0.811),
    Rider("Chef Kawasaki", 1.029, 0.8, 0.833, 0.833, 0.833, 0.833, 1.156, 1, 1.194, 1.156),
    Rider("Knuckle Joe", 0.971, 1.05, 1.111, 1, 1.222, 0.861, 0.75, 1.1, 0.994, 0.861),
    Rider("Rick", 1.029, 0.8, 0.833, 0.889, 0.875, 0.833, 0.889, 1.1, 1.25, 1.156),
    Rider("Gooey", 0.942, 1.1, 1.138, 1.138, 1.222, 1.222, 0.861, 0.833, 0.833, 0.833),
    Rider("Cappy", 0.896, 1.3, 1.197, 1.25, 1.25, 1.241, 0.939, 1, 0.822, 0.755),
    Rider("Rocky", 1.052, 0.75, 0.75, 0.8, 0.75, 0.78, 1.1, 1.1, 1.4, 1.25),
    Rider("Scarfy", 0.89, 1.15, 1.3, 1.138, 1.222, 1.194, 0.722, 0.833, 0.75, 0.811),
    Rider("Starman", 0.913, 1.08, 0.861, 1.25, 1.333, 1.138, 1.25, 0.806, 0.806, 0.75),
    Rider("LoloLala", 1, 0.9, 0.9, 0.95, 0.78, 0.9, 1, 1.25, 1.15, 1.1),
    Rider("Marx", 0.971, 1.1, 0.9, 1.02, 1.1, 1.03, 1.08, 1.12, 0.76, 0.9),
    Rider("Daroach", 1, 0.9, 0.9, 1, 1.05, 0.9, 0.97, 1.2, 0.97, 1.1),
    Rider("Magolor", 0.994, 0.93, 0.889, 0.861, 0.806, 1.122, 0.861, 1.056, 1.139, 1.122),
    Rider("Taranza", 1.029, 0.95, 0.87, 0.87, 0.87, 0.87, 1.05, 1.22, 1.2, 1.15),
    Rider("Susie", 1.029, 0.8, 0.833, 0.819, 0.792, 1.056, 1.23, 1.1, 1.25, 1.156),
    Rider("Noir Dedede", 1.023, 1.08, 0.82, 0.87, 0.87, 0.92, 0.92, 1.18, 0.8, 1.1),
]

def get_rider(index):
    """Get a rider by index"""
    return RIDERS[index % len(RIDERS)]

def get_rider_count():
    """Get total number of riders"""
    return len(RIDERS)
