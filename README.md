# Operating Systems Homework

A collection of **Operating Systems** coursework implementations covering **CPU scheduling**, **deadlock detection**, and **process management** with shared memory and IPC.

**Author:** Melika Zare

---

## Projects

| Directory | Description |
|-----------|-------------|
| [`cpu-scheduling/`](cpu-scheduling/) | FCFS, SJF, Round Robin, and Priority scheduling algorithms |
| [`deadlock-detection/`](deadlock-detection/) | Deadlock simulation, wait-for graph, and Banker's Algorithm |
| [`process-management/`](process-management/) | Shared memory IPC and parallel random-walk simulation |

---

## Requirements

### C Programs
- GCC or Clang
- POSIX environment (macOS / Linux) for IPC examples

### Python Programs
- Python 3.9+
- `networkx`, `matplotlib` (only for `wait_for_graph.py`)

```bash
pip install -r requirements.txt
```

---

## Build & Test

### Compile all C programs

```bash
make all
```

Binaries are placed in `build/`.

### Run automated tests

```bash
python tests/run_tests.py
```

### Clean build artifacts

```bash
make clean
```

---

## CPU Scheduling

| File | Algorithm |
|------|-----------|
| `fcfs.c` | First-Come First-Served |
| `sjf_non_preemptive.c` | Shortest Job First (non-preemptive) |
| `round_robin.c` | Round Robin with time quantum |
| `priority_non_preemptive.c` | Non-preemptive Priority Scheduling |

### Example

```bash
make cpu
./build/cpu-scheduling/fcfs
./build/cpu-scheduling/round_robin
```

---

## Deadlock Detection

| File | Description |
|------|-------------|
| `deadlock_simulation.py` | Multi-threaded resource allocation deadlock demo |
| `wait_for_graph.py` | Interactive wait-for graph construction and visualization |
| `bankers_algorithm.py` | Classic Banker's Algorithm with user input |
| `bankers_algorithm_oop.py` | Object-oriented Banker's Algorithm with resource request handling |

### Example

```bash
python deadlock-detection/bankers_algorithm_oop.py
python deadlock-detection/deadlock_simulation.py
python deadlock-detection/wait_for_graph.py
```

---

## Process Management

| File | Description |
|------|-------------|
| `shared_memory_basic.c` | Parent/child communication via shared memory |
| `shared_memory_producer_consumer.c` | Producer-consumer pattern with busy-wait synchronization |
| `random_walk_sequential.c` | Sequential random-walk histogram simulation |
| `random_walk_parallel.c` | Parallel version using `fork`, shared memory, and semaphores |

### Example

```bash
make process
./build/process-management/random_walk_sequential
./build/process-management/shared_memory_basic
```

> **Note:** IPC programs require a POSIX system and may need to be run with appropriate permissions.

---

## Project Structure

```text
operating-systems/
├── cpu-scheduling/
├── deadlock-detection/
├── process-management/
├── tests/
│   └── run_tests.py
├── Makefile
├── requirements.txt
└── README.md
```

---

## License

Academic coursework — shared for portfolio and educational purposes.
