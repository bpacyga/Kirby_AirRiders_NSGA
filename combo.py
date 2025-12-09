# Combo System for Kirby Air Riders
# Combines rider and machine to produce final stats

from machines import get_machine, MACHINES
from riders import get_rider, RIDERS

class Combo:
    """Represents a rider+machine combination with calculated stats"""

    def __init__(self, rider, machine, r_index, m_index):
        self.name = rider.name + " / " + machine.name
        self.top_speed = rider.top_speed * machine.top_speed
        self.boost = rider.boost * machine.boost
        self.charge = rider.charge * machine.charge
        self.turn = rider.turn * machine.turn
        self.grip = rider.grip * machine.grip
        self.lift = rider.lift * machine.lift
        self.air_speed = rider.air_speed * machine.air_speed
        self.offense = rider.offense * machine.offense
        self.hp = rider.hp * machine.hp
        self.weight = rider.weight * machine.weight
        self.rider_index = r_index;
        self.machine_index = m_index;

    def get_objectives(self):
        """Return the objectives to maximize: (top_speed, boost)"""
        return (self.top_speed, self.boost)

    def __repr__(self):
        return (f"Combo({self.name}: "
                f"TopSpeed={self.top_speed:.1f}, Boost={self.boost:.1f})")


def create_combo(rider_index, machine_index):
    """Factory function to create a combo from indices"""
    return Combo(RIDERS[rider_index], MACHINES[machine_index], rider_index, machine_index)


def get_total_combinations():
    """Get total possible rider-machine combinations"""
    return len(RIDERS) * len(MACHINES)
