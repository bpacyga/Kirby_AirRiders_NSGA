# Combo System for Kirby Air Ride
# Combines rider and machine to produce final stats

from machines import get_machine, MACHINES
from riders import get_rider, RIDERS


class Combo:
    """Represents a rider+machine combination with calculated stats"""

    def __init__(self, rider_index, machine_index):
        self.rider_index = rider_index
        self.machine_index = machine_index
        self.rider = get_rider(rider_index)
        self.machine = get_machine(machine_index)

        # Calculate final stats
        self.top_speed = self._calculate_top_speed()
        self.boost = self._calculate_boost()

    def _calculate_top_speed(self):
        """Calculate final top speed from rider modifier and machine base stat"""
        base_speed = self.machine.top_speed
        modifier = self.rider.speed_mod
        return base_speed * modifier

    def _calculate_boost(self):
        """Calculate final boost from rider modifier and machine base stat"""
        base_boost = self.machine.boost
        modifier = self.rider.boost_mod
        return base_boost * modifier

    def get_objectives(self):
        """Return the objectives to maximize: (top_speed, boost)"""
        return (self.top_speed, self.boost)

    def __repr__(self):
        return (f"Combo({self.rider.name} + {self.machine.name}: "
                f"TopSpeed={self.top_speed:.1f}, Boost={self.boost:.1f})")


def create_combo(rider_index, machine_index):
    """Factory function to create a combo from indices"""
    return Combo(rider_index, machine_index)


def get_total_combinations():
    """Get total possible rider-machine combinations"""
    return len(RIDERS) * len(MACHINES)
