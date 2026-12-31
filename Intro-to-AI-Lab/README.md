# Introduction to AI Lab

Lab work from my 3rd semester (second year) of B.Tech Artificial Intelligence at ZHCET, AMU.

This folder covers the basics of search techniques used in Artificial Intelligence, both informed and uninformed search techniques.
The programs are written in Python and show their working step by step, so the logic is easy to follow.

## How to run
From inside this folder: `python3 filename.py`

## Programs

| File | Full form | What it does |
|---|---|---|
| `bfs.py` | Breadth-First Search | Explores level by level. |
| `dfs.py` | Depth-First Search | Goes as deep as possible before backtracking. |
| `ucs.py` | Uniform Cost Search | Expands the cheapest path so far first. |
| `dls.py` | Depth-Limited Search | DFS that stops at a set depth. |
| `iddls.py` | Iterative Deepening Depth-Limited Search | Repeats DLS with a growing depth limit. |
| `gbfs.py` | Greedy Best-First Search | Picks the node that looks closest to the goal. |
| `A*.py` | A* (A-Star) Search | Combines cost so far with estimated cost left. |
| `idastar.py` | Iterative Deepening A* | A* style search with a growing cost limit and less memory. |
| `beam.py` | Beam Search | Keeps only the best few nodes at each level. |
| `8beam.py` | 8-Puzzle using Beam Search | Slides tiles towards the goal board. |
| `mazedfs.py` | Maze Solving using DFS | Finds a path through a grid maze. |
