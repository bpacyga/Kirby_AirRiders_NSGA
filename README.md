# Kirby Air Riders NSGA-II Optimizer

A multi-objective optimization tool that uses the **NSGA-II** (Non-dominated Sorting Genetic Algorithm II) to find Pareto-optimal rider-machine combinations in Kirby Air Ride, maximizing both **Top Speed** and **Boost**.

## 📋 Table of Contents

-   [Features](#features)
-   [Requirements](#requirements)
-   [Installation](#installation)
-   [Usage](#usage)
-   [Project Structure](#project-structure)
-   [How It Works](#how-it-works)
-   [Sample Output](#sample-output)
-   [Configuration](#configuration)

## ✨ Features

-   **Multi-objective optimization** - Simultaneously maximizes Top Speed and Boost
-   **NSGA-II algorithm** - Industry-standard evolutionary algorithm for Pareto optimization
-   **Visual output** - Generates a plot showing the Pareto front vs all combinations
-   **Comprehensive data** - 21 riders × 22 machines = 462 possible combinations
-   **Detailed results** - Shows best for each objective and most balanced solution

## 📦 Requirements

-   Python 3.7+
-   matplotlib

## 🚀 Installation

1. **Clone the repository**

    ```bash
    git clone https://github.com/bpacyga/Kirby_AirRiders_NSGA.git
    cd Kirby_AirRiders_NSGA
    ```

2. **Install dependencies**

    ```bash
    pip install matplotlib
    ```

    Or using a virtual environment:

    ```bash
    python3 -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    pip install matplotlib
    ```

## 🎮 Usage

Run the optimizer:

```bash
python3 main.py
```

The program will:

1. Initialize a random population of rider-machine combinations
2. Run NSGA-II for 100 generations
3. Display the Pareto-optimal solutions
4. Show a plot comparing the Pareto front to all other combinations

## 📁 Project Structure

```
Kirby_AirRiders_NSGA/
├── main.py          # Entry point - runs the optimization
├── nsga2.py         # NSGA-II algorithm implementation
├── combo.py         # Combo class combining rider + machine stats
├── riders.py        # Rider data (21 riders with stat modifiers)
├── machines.py      # Machine data (22 machines with base stats)
├── report.md        # Methodology report
└── README.md        # This file
```

## 🧬 How It Works

### Genetic Representation

Each individual is encoded as two genes:

-   `rider_index` - Index into the riders list (0-20)
-   `machine_index` - Index into the machines list (0-21)

### Objectives (Maximization)

1. **Top Speed** = `rider.top_speed × machine.top_speed`
2. **Boost** = `rider.boost × machine.boost`

### NSGA-II Components

-   **Selection**: Binary tournament with crowded comparison
-   **Crossover**: Uniform crossover (90% rate)
-   **Mutation**: Random gene replacement (15% rate per gene)
-   **Survival**: Elitist (μ + λ) selection with crowding distance

## 📊 Sample Output

```
============================================================
Kirby Air Ride NSGA-II Optimizer
============================================================

Total possible combinations: 462

Objectives to maximize:
  1. Top Speed
  2. Boost

Genes: [rider_index, machine_index]

Running NSGA-II optimization...
----------------------------------------
Generation 0: Pareto front size = 7
Generation 10: Pareto front size = 50
Generation 20: Pareto front size = 50
...
Generation 100: Pareto front size = 50

============================================================
PARETO-OPTIMAL SOLUTIONS
============================================================

Found 25 unique Pareto-optimal combinations:

Rank  Rider           Machine           Top Speed   Boost
--------------------------------------------------------------
1     Rocky / Formula Star              73.6        9.0
2     King Dedede / Formula Star        73.2        9.6
3     Taranza / Formula Star            72.0        11.4
4     Noir Dedede / Formula Star        71.6        13.0
5     Marx / Formula Star               68.0        13.2
6     Bandana Dee / Formula Star        65.9        13.8
7     Waddle Doo / Formula Star         64.8        14.4
8     Waddle Dee / Formula Star         64.3        15.0
9     Cappy / Formula Star              62.7        15.6
10    Noir Dedede / Bull Tank           55.2        16.2
11    Marx / Bull Tank                  52.4        16.5
12    Bandana Dee / Bull Tank           50.9        17.2
13    Waddle Doo / Bull Tank            50.0        18.0
14    Waddle Dee / Bull Tank            49.6        18.8
15    Rocky / Swerve Star               49.4        25.5
16    King Dedede / Swerve Star         49.2        27.2
17    Taranza / Swerve Star             48.4        32.3
18    Noir Dedede / Swerve Star         48.1        36.7
19    Marx / Swerve Star                45.6        37.4
20    Bandana Dee / Swerve Star         44.3        39.1
21    Waddle Doo / Swerve Star          43.5        40.8
22    Waddle Dee / Swerve Star          43.2        42.5
23    Cappy / Swerve Star               42.1        44.2
24    Waddle Dee / Rocket Star          36.8        45.0
25    Cappy / Rocket Star               35.8        46.8

============================================================
BEST FOR EACH OBJECTIVE
============================================================

Best Top Speed: Combo(Rocky / Formula Star: TopSpeed=73.6, Boost=9.0)
Best Boost: Combo(Cappy / Rocket Star: TopSpeed=35.8, Boost=46.8)
Most Balanced: Combo(Noir Dedede / Swerve Star: TopSpeed=48.1, Boost=36.7)
```

### Pareto Front Visualization

The program generates a scatter plot showing:

-   **Gray dots**: All possible combinations
-   **Red dots/line**: Pareto-optimal front (non-dominated solutions)

![Pareto Front](pareto_front.png)

## ⚙️ Configuration

You can modify the NSGA-II parameters in `main.py`:

```python
nsga = NSGA2(
    population_size=50,    # Number of individuals per generation
    generations=100,       # Number of generations to evolve
    crossover_rate=0.9,    # Probability of crossover
    mutation_rate=0.15     # Probability of mutation per gene
)
```

## 📚 References

-   Deb, K., Pratap, A., Agarwal, S., & Meyarivan, T. (2002). A fast and elitist multiobjective genetic algorithm: NSGA-II. _IEEE Transactions on Evolutionary Computation_, 6(2), 182-197.

## 📄 License

This project is for educational purposes.
