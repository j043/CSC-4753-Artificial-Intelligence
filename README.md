# CSC-4753 Artificial Intelligence

Course projects and assignments for CSC-4753 Artificial Intelligence.

## Course overview

The catalog description for CSC 475 reads:

> The design and implementation of artificially intelligent programs. Topics include game playing, heuristic search, logic, knowledge representation, and reasoning strategies. Social implications are also discussed.

The course builds on this foundation with an exploration of AI's history, current developments, societal impact, and potential, alongside machine learning and classical AI methods.

### Planned course outline

The quarter's schedule is approximate and subject to change.

| Topic | Coverage | Approximate duration |
| --- | --- | --- |
| Introduction to AI | Overview, current events, history, impact, implications, and potential of AI | 2 weeks |
| Machine learning | Perceptrons, multi-layer networks, and deep learning | 4 weeks |
| Classical AI | Game playing and search; first-order logic and inference | 3 weeks |

## Assignments

This index will grow as new assignments are added. The links below point to each assignment's documentation or source files.

| Assignment | Description | Documentation |
| --- | --- | --- |
| A1 — Blackwell: Last Shift | A first-person 3D atmospheric horror game built in Godot with GDScript. Features include commandable NPCs, branching dialogue, cooperative puzzles, and decision-based endings. | [Project README](https://github.com/j043/CSC-4753-Artificial-Intelligence/blob/Development/Assignment-1/A1/README.md) · [Specification](https://github.com/j043/CSC-4753-Artificial-Intelligence/blob/Development/Assignment-1/A1/spec.md) |
| A2, Part 1 — Neural Network | A Java implementation of a 4–3–2 neural network using sigmoid activations, backpropagation, and mini-batch stochastic gradient descent. Trains on four provided examples over six epochs and prints activations, gradients, and updated weights and biases. | [Main.java](https://github.com/j043/CSC-4753-Artificial-Intelligence/blob/Development/Assignment-2-part1/A2/Main.java) · [Matrix.java](https://github.com/j043/CSC-4753-Artificial-Intelligence/blob/Development/Assignment-2-part1/A2/Matrix.java) |
| A2, Part 2 — MNIST Digit Recognition | A Java implementation of a 784–100–10 neural network for handwritten digit classification using MNIST data, backpropagation, and mini-batch stochastic gradient descent. Includes a console menu for training, evaluating accuracy, viewing digit predictions and misclassified images, and saving or loading network state. | [Main.java](A2/Main.java) · [Network.java](A2/Network.java) · [Matrix.java](A2/Matrix.java) |
| A3 — Othello | A Python console game for two human players or one human against an AI that uses minimax with optional alpha-beta pruning. Includes adjustable search depth and a debug mode that traces the AI's search. | [othello.py](A3/othello.py) |

Assignment 2, Part 1 is preserved on the [`Development/Assignment-2-part1` branch](https://github.com/j043/CSC-4753-Artificial-Intelligence/tree/Development/Assignment-2-part1/A2). Part 2 replaces the Part 1 implementation in the `A2/` directory, so the Part 1 links above point to its original branch.
