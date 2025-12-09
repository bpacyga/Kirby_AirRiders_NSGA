# NSGA-II Implementation for Kirby Air Ride Optimization
# Objectives: Maximize Top Speed and Boost
# Genes: (rider_index, machine_index)

import random
from typing import List, Tuple
from combo import Combo, create_combo
from machines import get_machine_count
from riders import get_rider_count


class Individual:
    """
    An individual in the population.
    Genes: [rider_index, machine_index]
    """

    def __init__(self, rider_index: int, machine_index: int):
        self.genes = [rider_index, machine_index]
        self.combo = create_combo(rider_index, machine_index)

        # NSGA-II attributes
        self.rank = None                    # Pareto rank (lower is better)
        self.crowding_distance = 0.0        # Crowding distance for diversity
        self.domination_count = 0           # Number of solutions that dominate this one
        self.dominated_solutions = []        # Solutions this one dominates

    @property
    def rider_index(self):
        return self.genes[0]

    @rider_index.setter
    def rider_index(self, value):
        self.genes[0] = value
        self._update_combo()

    @property
    def machine_index(self):
        return self.genes[1]

    @machine_index.setter
    def machine_index(self, value):
        self.genes[1] = value
        self._update_combo()

    def _update_combo(self):
        """Update combo when genes change"""
        self.combo = create_combo(self.genes[0], self.genes[1])

    def get_objectives(self) -> Tuple[float, float]:
        """Return objectives: (top_speed, boost) - both to maximize"""
        return self.combo.get_objectives()

    def dominates(self, other: 'Individual') -> bool:
        """
        Check if this individual dominates another.
        Dominates if: at least as good in all objectives AND strictly better in at least one.
        Since we're maximizing, higher is better.
        """
        self_obj = self.get_objectives()
        other_obj = other.get_objectives()

        at_least_as_good = all(s >= o for s, o in zip(self_obj, other_obj))
        strictly_better = any(s > o for s, o in zip(self_obj, other_obj))

        return at_least_as_good and strictly_better

    def __repr__(self):
        return f"Individual({self.combo})"


class NSGA2:
    """
    NSGA-II (Non-dominated Sorting Genetic Algorithm II) implementation.
    Optimizes for maximum Top Speed and Boost in Kirby Air Ride combos.
    """

    def __init__(self,
                 population_size: int = 50,
                 generations: int = 100,
                 crossover_rate: float = 0.9,
                 mutation_rate: float = 0.1):
        self.population_size = population_size
        self.generations = generations
        self.crossover_rate = crossover_rate
        self.mutation_rate = mutation_rate

        self.num_riders = get_rider_count()
        self.num_machines = get_machine_count()

        self.population: List[Individual] = []
        self.pareto_fronts: List[List[Individual]] = []

    def initialize_population(self):
        """Create initial random population"""
        self.population = []
        for _ in range(self.population_size):
            rider_idx = random.randint(0, self.num_riders - 1)
            machine_idx = random.randint(0, self.num_machines - 1)
            self.population.append(Individual(rider_idx, machine_idx))

    def fast_non_dominated_sort(self, population: List[Individual]) -> List[List[Individual]]:
        """
        Perform fast non-dominated sorting on the population.
        Returns list of fronts, where front[0] is the Pareto-optimal front.
        """
        fronts = [[]]

        for p in population:
            p.domination_count = 0
            p.dominated_solutions = []

            for q in population:
                if p.dominates(q):
                    p.dominated_solutions.append(q)
                elif q.dominates(p):
                    p.domination_count += 1

            # If no one dominates p, it's in the first front
            if p.domination_count == 0:
                p.rank = 0
                fronts[0].append(p)

        # Generate subsequent fronts
        i = 0
        while fronts[i]:
            next_front = []
            for p in fronts[i]:
                for q in p.dominated_solutions:
                    q.domination_count -= 1
                    if q.domination_count == 0:
                        q.rank = i + 1
                        next_front.append(q)
            i += 1
            fronts.append(next_front)

        # Remove empty last front
        return fronts[:-1] if fronts[-1] == [] else fronts

    def calculate_crowding_distance(self, front: List[Individual]):
        """
        Calculate crowding distance for individuals in a front.
        Higher crowding distance = more isolated = more diversity.
        """
        if len(front) == 0:
            return

        num_objectives = 2  # top_speed and boost

        for ind in front:
            ind.crowding_distance = 0.0

        for obj_idx in range(num_objectives):
            # Sort by objective
            front.sort(key=lambda x: x.get_objectives()[obj_idx])

            # Get objective range
            obj_min = front[0].get_objectives()[obj_idx]
            obj_max = front[-1].get_objectives()[obj_idx]
            obj_range = obj_max - obj_min

            # Boundary points get infinite distance
            front[0].crowding_distance = float('inf')
            front[-1].crowding_distance = float('inf')

            # Calculate crowding distance for middle points
            if obj_range > 0:
                for i in range(1, len(front) - 1):
                    distance = (front[i + 1].get_objectives()[obj_idx] -
                               front[i - 1].get_objectives()[obj_idx]) / obj_range
                    front[i].crowding_distance += distance

    def crowded_comparison(self, ind1: Individual, ind2: Individual) -> Individual:
        """
        Compare two individuals using crowded comparison operator.
        Prefers: lower rank, or if same rank, higher crowding distance.
        """
        if ind1.rank < ind2.rank:
            return ind1
        elif ind2.rank < ind1.rank:
            return ind2
        elif ind1.crowding_distance > ind2.crowding_distance:
            return ind1
        else:
            return ind2

    def tournament_selection(self, population: List[Individual]) -> Individual:
        """Binary tournament selection using crowded comparison"""
        candidates = random.sample(population, min(2, len(population)))
        if len(candidates) == 1:
            return candidates[0]
        return self.crowded_comparison(candidates[0], candidates[1])

    def crossover(self, parent1: Individual, parent2: Individual) -> Tuple[Individual, Individual]:
        """
        Uniform crossover: each gene randomly selected from either parent.
        Genes are: [rider_index, machine_index]
        """
        if random.random() > self.crossover_rate:
            # No crossover, return copies
            return (Individual(parent1.rider_index, parent1.machine_index),
                    Individual(parent2.rider_index, parent2.machine_index))

        # Uniform crossover for each gene
        child1_rider = parent1.rider_index if random.random() < 0.5 else parent2.rider_index
        child1_machine = parent1.machine_index if random.random() < 0.5 else parent2.machine_index

        child2_rider = parent2.rider_index if random.random() < 0.5 else parent1.rider_index
        child2_machine = parent2.machine_index if random.random() < 0.5 else parent1.machine_index

        return (Individual(child1_rider, child1_machine),
                Individual(child2_rider, child2_machine))

    def mutate(self, individual: Individual):
        """
        Mutation: randomly change rider_index or machine_index with mutation_rate probability.
        """
        # Mutate rider
        if random.random() < self.mutation_rate:
            individual.rider_index = random.randint(0, self.num_riders - 1)

        # Mutate machine
        if random.random() < self.mutation_rate:
            individual.machine_index = random.randint(0, self.num_machines - 1)

    def create_offspring(self, population: List[Individual]) -> List[Individual]:
        """Create offspring population through selection, crossover, and mutation"""
        offspring = []

        while len(offspring) < self.population_size:
            # Selection
            parent1 = self.tournament_selection(population)
            parent2 = self.tournament_selection(population)

            # Crossover
            child1, child2 = self.crossover(parent1, parent2)

            # Mutation
            self.mutate(child1)
            self.mutate(child2)

            offspring.extend([child1, child2])

        return offspring[:self.population_size]

    def select_next_generation(self, combined_population: List[Individual]) -> List[Individual]:
        """
        Select next generation from combined parent+offspring population.
        Uses non-dominated sorting and crowding distance.
        """
        # Perform non-dominated sorting
        fronts = self.fast_non_dominated_sort(combined_population)

        # Calculate crowding distance for each front
        for front in fronts:
            self.calculate_crowding_distance(front)

        # Select individuals for next generation
        next_generation = []
        front_idx = 0

        while len(next_generation) + len(fronts[front_idx]) <= self.population_size:
            next_generation.extend(fronts[front_idx])
            front_idx += 1
            if front_idx >= len(fronts):
                break

        # If we need more individuals, sort the next front by crowding distance
        if len(next_generation) < self.population_size and front_idx < len(fronts):
            remaining = self.population_size - len(next_generation)
            fronts[front_idx].sort(key=lambda x: x.crowding_distance, reverse=True)
            next_generation.extend(fronts[front_idx][:remaining])

        return next_generation

    def run(self, verbose: bool = True) -> List[Individual]:
        """
        Run the NSGA-II algorithm.
        Returns the final Pareto-optimal front.
        """
        # Initialize
        self.initialize_population()

        # Initial sorting
        fronts = self.fast_non_dominated_sort(self.population)
        for front in fronts:
            self.calculate_crowding_distance(front)

        if verbose:
            print(f"Generation 0: Pareto front size = {len(fronts[0])}")

        # Main loop
        for gen in range(1, self.generations + 1):
            # Create offspring
            offspring = self.create_offspring(self.population)

            # Combine parent and offspring
            combined = self.population + offspring

            # Select next generation
            self.population = self.select_next_generation(combined)

            # Update fronts
            fronts = self.fast_non_dominated_sort(self.population)
            self.pareto_fronts = fronts

            if verbose and gen % 10 == 0:
                print(f"Generation {gen}: Pareto front size = {len(fronts[0])}")

        # Return the Pareto-optimal front
        return self.pareto_fronts[0] if self.pareto_fronts else []

    def get_pareto_front(self) -> List[Individual]:
        """Return the current Pareto-optimal front"""
        if self.pareto_fronts:
            return self.pareto_fronts[0]
        return []
