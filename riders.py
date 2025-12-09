# Kirby Air Ride Riders Data
# Each rider has modifiers that affect the final combo stats

class Rider:
    def __init__(self, name, speed_mod, boost_mod, weight_mod, special_ability=None):
        self.name = name
        self.speed_mod = speed_mod      # Multiplier for top speed (1.0 = no change)
        self.boost_mod = boost_mod      # Multiplier for boost (1.0 = no change)
        self.weight_mod = weight_mod    # Multiplier for weight effects
        self.special_ability = special_ability

# List of riders from Kirby Air Ride
# Modifiers are multipliers (1.0 = base, >1.0 = increase, <1.0 = decrease)
RIDERS = [
    Rider("Kirby", 1.0, 1.0, 1.0, "Copy Ability"),
    Rider("King Dedede", 0.9, 1.15, 1.3, "Hammer"),
    Rider("Meta Knight", 1.1, 1.1, 0.85, "Sword"),
    Rider("Waddle Dee", 0.95, 0.9, 0.8, None),
    Rider("Wheelie", 1.05, 1.0, 0.9, None),
    Rider("Fire Kirby", 1.0, 1.2, 1.0, "Fire Boost"),
    Rider("Ice Kirby", 0.95, 1.0, 1.1, "Ice Trail"),
    Rider("Sword Kirby", 1.05, 1.05, 1.0, "Sword Attack"),
    Rider("Wing Kirby", 1.15, 0.95, 0.75, "Glide"),
    Rider("Wheel Kirby", 1.2, 1.1, 0.9, "Speed Dash"),
    Rider("Needle Kirby", 0.9, 1.0, 1.15, "Spike Defense"),
    Rider("Plasma Kirby", 1.05, 1.25, 0.95, "Plasma Charge"),
    Rider("Bomb Kirby", 0.95, 1.1, 1.05, "Bomb Throw"),
    Rider("Mike Kirby", 1.0, 0.95, 1.0, "Sound Wave"),
    Rider("Sleep Kirby", 0.7, 0.7, 1.0, "Sleep"),
    Rider("Crash Kirby", 1.0, 1.3, 1.0, "Crash Boom"),
]

def get_rider(index):
    """Get a rider by index"""
    return RIDERS[index % len(RIDERS)]

def get_rider_count():
    """Get total number of riders"""
    return len(RIDERS)
