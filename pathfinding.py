"""Reproducible grid pathfinding comparison: Dijkstra vs A* heuristics."""

from __future__ import annotations

import csv
import heapq
import math
import random
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

Cell = tuple[int, int]
Heuristic = Callable[[Cell, Cell], float]

GRID_SIZE = 30
OBSTACLE_DENSITIES = (0.10, 0.20, 0.30, 0.40)
REPETITIONS = 10
SEEDS = tuple(range(202600, 202600 + REPETITIONS))
OUTPUT_FILE = Path(__file__).with_name("results.csv")


@dataclass
class SearchResult:
    found: bool
    path_length: int | None
    expanded_nodes: int
    elapsed_ms: float
    explored_cells: list[Cell]
    path: list[Cell]


def manhattan(a: Cell, b: Cell) -> float:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def euclidean(a: Cell, b: Cell) -> float:
    return math.hypot(a[0] - b[0], a[1] - b[1])


def neighbors(cell: Cell, size: int) -> list[Cell]:
    row, col = cell
    candidates = ((row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1))
    return [(r, c) for r, c in candidates if 0 <= r < size and 0 <= c < size]


def make_grid(size: int, density: float, seed: int) -> set[Cell]:
    """Return blocked cells, keeping the start and goal clear."""
    rng = random.Random(seed)
    start, goal = (0, 0), (size - 1, size - 1)
    blocked = {
        (row, col)
        for row in range(size)
        for col in range(size)
        if rng.random() < density
    }
    blocked.discard(start)
    blocked.discard(goal)
    return blocked


def search(
    blocked: set[Cell], size: int, start: Cell, goal: Cell, heuristic: Heuristic
) -> SearchResult:
    """Uniform-cost graph search; heuristic=zero gives Dijkstra's algorithm."""
    started = time.perf_counter()
    frontier: list[tuple[float, int, int, Cell]] = [(heuristic(start, goal), 0, 0, start)]
    distances = {start: 0}
    parent: dict[Cell, Cell] = {}
    expanded = 0
    counter = 0
    explored_cells: list[Cell] = []

    while frontier:
        _, queued_cost, _, current = heapq.heappop(frontier)
        if queued_cost != distances.get(current):
            continue
        current_cost = queued_cost
        expanded += 1
        explored_cells.append(current)
        if current == goal:
            path = [goal]
            while path[-1] != start:
                path.append(parent[path[-1]])
            path.reverse()
            elapsed = (time.perf_counter() - started) * 1000
            return SearchResult(True, len(path) - 1, expanded, elapsed, explored_cells, path)

        for nxt in neighbors(current, size):
            if nxt in blocked:
                continue
            candidate = current_cost + 1
            if candidate < distances.get(nxt, math.inf):
                distances[nxt] = candidate
                parent[nxt] = current
                counter += 1
                priority = candidate + heuristic(nxt, goal)
                heapq.heappush(frontier, (priority, candidate, counter, nxt))

    elapsed = (time.perf_counter() - started) * 1000
    return SearchResult(False, None, expanded, elapsed, explored_cells, [])


def run_experiments() -> None:
    start, goal = (0, 0), (GRID_SIZE - 1, GRID_SIZE - 1)
    methods: tuple[tuple[str, Heuristic], ...] = (
        ("Dijkstra", lambda _a, _b: 0.0),
        ("A* Manhattan", manhattan),
        ("A* Euclidean", euclidean),
    )
    fields = (
        "grid_size", "obstacle_density", "seed", "algorithm", "path_found",
        "path_length", "expanded_nodes", "elapsed_ms",
    )

    with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fields)
        writer.writeheader()
        for density in OBSTACLE_DENSITIES:
            for seed in SEEDS:
                blocked = make_grid(GRID_SIZE, density, seed)
                for name, heuristic in methods:
                    result = search(blocked, GRID_SIZE, start, goal, heuristic)
                    writer.writerow({
                        "grid_size": GRID_SIZE,
                        "obstacle_density": density,
                        "seed": seed,
                        "algorithm": name,
                        "path_found": result.found,
                        "path_length": result.path_length if result.found else "",
                        "expanded_nodes": result.expanded_nodes,
                        "elapsed_ms": f"{result.elapsed_ms:.6f}",
                    })

    print(f"Wrote {OUTPUT_FILE}")
    print(f"Maps: {len(OBSTACLE_DENSITIES) * len(SEEDS)}; runs: {len(OBSTACLE_DENSITIES) * len(SEEDS) * len(methods)}")


if __name__ == "__main__":
    run_experiments()
