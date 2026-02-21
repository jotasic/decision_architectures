# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

---

## Baseline Behavior (Karpathy Guidelines)

These guidelines apply to all work in this repo. Bias toward caution over speed.

### 1. Think Before Coding

- State assumptions explicitly. If uncertain, ask.
- If multiple interpretations exist, present them — don't pick silently.
- If something is unclear, stop. Name what's confusing. Ask.

### 2. Simplicity First

- Minimum code that solves the problem. Nothing speculative.
- No abstractions for single-use code, no unrequested "flexibility".
- If you write 200 lines and it could be 50, rewrite it.

### 3. Surgical Changes

- Touch only what you must. Don't improve adjacent code or formatting.
- Match existing style. If you notice unrelated dead code, mention it — don't delete it.
- Every changed line should trace directly to the user's request.

### 4. Goal-Driven Execution

- Transform tasks into verifiable goals before starting.
- For multi-step tasks, state a brief plan with success criteria per step.

---

## Project: decision_architectures

### Overview

Study project exploring **decision architecture patterns** for robotics/AI systems, currently focused on **Behaviour Trees** using the `py_trees` library. All learning is done through Jupyter notebooks.

### Package Manager

This project uses **`uv`**.

```bash
uv sync                  # install dependencies
uv add <package>         # add a dependency
uv run jupyter lab       # launch Jupyter
uv run python <script>   # run a script
```

### Development Commands

```bash
uv run black src/        # format
uv run isort src/        # sort imports
uv run pylint src/       # lint
uv run mypy src/         # type check
```

Code style: 100-character line length, Black + isort (black profile), Python 3.10–3.11.

### Architecture

```
src/
└── behaviour_tree/
    ├── utils.py      # display_tree_struct() — renders BT as SVG + ASCII in notebooks
    └── basic.ipynb   # Main learning notebook: py_trees concepts with runnable examples
```

### Key Notes

**`display_tree_struct(root, **kwargs)`** — options: `show_title`, `show_tree`, `show_text` (all default `True`).

**Blackboard** — attach client in `setup()`, not `__init__`. Register keys with `Access.READ`/`Access.WRITE`. Call `py_trees.blackboard.Blackboard.clear()` between notebook examples to avoid state leakage.

**`BehaviourTree` vs `tick_once()`** — always wrap root in `BehaviourTree` and call `tree.setup()` first; bare `tick_once()` skips `setup()` propagation and breaks `memory`.

**BT patterns documented in the notebook:**
- Basic: `Selector(memory=False)` root → completion check + `Sequence` for the task
- Priority: nested `Selector` children ordered by urgency
- Parallel monitoring: `Parallel(SuccessOnOne)` combining task `Sequence` + `Timeout` decorator
