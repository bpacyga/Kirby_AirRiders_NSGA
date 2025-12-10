#!/usr/bin/env python3
"""
Kirby Air Ride NSGA-II Optimizer
================================
Finds Pareto-optimal rider+machine combinations that maximize Top Speed and Boost.

The genetic algorithm uses:
- Genes: [rider_index, machine_index] - indices into the rider and machine lists
- Objectives: Maximize Top Speed, Maximize Boost
- Selection: Binary tournament with crowded comparison
- Crossover: Uniform crossover
- Mutation: Random gene replacement
"""

from nsga2 import NSGA2
from combo import get_total_combinations, Combo
from machines import get_machine, MACHINES
from riders import get_rider, RIDERS
import matplotlib.pyplot as plt

def main():
    print("=" * 60)
    print("Kirby Air Ride NSGA-II Optimizer")
    print("=" * 60)
    print(f"\nTotal possible combinations: {get_total_combinations()}")
    print("\nObjectives to maximize:")
    print("  1. Top Speed")
    print("  2. Boost")
    print("\nGenes: [rider_index, machine_index]")
    print()

    # Configure NSGA-II
    nsga = NSGA2(
        population_size=50,
        generations=100,
        crossover_rate=0.9,
        mutation_rate=0.15
    )

    print("Running NSGA-II optimization...")
    print("-" * 40)

    # Run the algorithm
    pareto_front = nsga.run(verbose=True)

    # Display results - filter to unique solutions
    print("\n" + "=" * 60)
    print("PARETO-OPTIMAL SOLUTIONS")
    print("=" * 60)

    # Get unique solutions based on rider+machine combo
    seen = set()
    unique_front = []
    for ind in pareto_front:
        key = (ind.rider_index, ind.machine_index)
        if key not in seen:
            seen.add(key)
            unique_front.append(ind)

    print(f"\nFound {len(unique_front)} unique Pareto-optimal combinations:\n")

    # Sort by top speed for display
    unique_front.sort(key=lambda x: x.get_objectives()[0], reverse=True)

    print(f"{'Rank':<6}{'Rider':<16}{'Machine':<18}{'Top Speed':<12}{'Boost':<10}")
    print("-" * 62)

    for i, ind in enumerate(unique_front, 1):
        combo = ind.combo
        top_speed, boost = ind.get_objectives()
        print(f"{i:<6}{combo.name:<34}{top_speed:<12.1f}{boost:<10.1f}")

    print("\n" + "=" * 60)
    print("BEST FOR EACH OBJECTIVE")
    print("=" * 60)

    # Find best for each objective
    best_speed = max(pareto_front, key=lambda x: x.get_objectives()[0])
    best_boost = max(pareto_front, key=lambda x: x.get_objectives()[1])

    print(f"\nBest Top Speed: {best_speed.combo}")
    print(f"Best Boost: {best_boost.combo}")

    # Find balanced solution (closest to ideal point)
    # Normalize objectives for fair comparison
    speeds = [ind.get_objectives()[0] for ind in pareto_front]
    boosts = [ind.get_objectives()[1] for ind in pareto_front]

    if max(speeds) > min(speeds) and max(boosts) > min(boosts):
        best_balanced = min(pareto_front,
            key=lambda x: (
                (1 - (x.get_objectives()[0] - min(speeds)) / (max(speeds) - min(speeds))) ** 2 +
                (1 - (x.get_objectives()[1] - min(boosts)) / (max(boosts) - min(boosts))) ** 2
            ))
        print(f"Most Balanced: {best_balanced.combo}")

    front_x = []
    front_y = []
    for i in range(len(unique_front)):
        front_x.append(unique_front[i].get_objectives()[0])
        front_y.append(unique_front[i].get_objectives()[1])

    combo_list = []
    for i in range(len(RIDERS)):
        for j in range(len(MACHINES)):
            isPresent = False
            for ind in unique_front:
                if ind.combo.rider_index == i and ind.combo.machine_index == j:
                    isPresent = True
            if isPresent == False:
                combo_list.append(Combo(RIDERS[i], MACHINES[j], i, j))

    all_x = []
    all_y = []
    for i in range(len(combo_list)):
        all_x.append(combo_list[i].top_speed)
        all_y.append(combo_list[i].boost)

    plt.plot(all_x, all_y, ".", color="lightgray")
    plt.plot(front_x, front_y, "o", color="red", label="Pareto Front")
    plt.plot(front_x, front_y, "-", color="red")
    plt.xlabel("Top Speed")
    plt.ylabel("Boost")
    plt.title("Pareto Front found by NSGA-II")
    plt.legend()
    plt.show()
    plt.plot()

    return pareto_front


if __name__ == "__main__":
    main()
