# MTH205 Pathfinding Study

**Project:** Impact of Obstacle Density and Heuristics on Pathfinding: A Comparative Study of Dijkstra's Algorithm and A*

This project compares Dijkstra's algorithm with A* using Manhattan and Euclidean heuristics on the same four-direction grid maps. It includes a bilingual browser interface, an animated search visualization, a Tkinter desktop interface, and a repeatable experiment runner.

## Run the web app

Double-click `run_web.bat`, or start a local server from this directory:

```powershell
python -m http.server 8766 --directory web --bind 127.0.0.1
```

Then open `http://127.0.0.1:8766`. The web app uses plain HTML, CSS, and JavaScript and requires no packages or internet connection.

## Run the desktop app

Requires Python 3. Double-click `run_app.bat` or run:

```powershell
python app.py
```

The desktop interface uses Tkinter, which is included with most Python installations.

## Reproduce the experiment

```powershell
python pathfinding.py
```

The runner evaluates 40 deterministic 30 × 30 maps at 10%, 20%, 30%, and 40% obstacle density. It writes per-run path availability, path length, expanded nodes, and elapsed time to `results.csv`. Each algorithm receives the same map for each density and seed.

## Experiment assumptions

- Four-direction movement, with a cost of 1 per step.
- Start and goal are opposite corners and are never blocked.
- Manhattan and Euclidean heuristics are admissible for the movement model.
- Runtime varies by computer; expanded-node count is also reported.
