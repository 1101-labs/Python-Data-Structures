# MiniQueue

A simple implementation of a Queue data structure in Python, built from scratch using classes and linked nodes.

## Features

- `enqueue(value)` — adds an element to the rear of the queue.
- `dequeue()` — removes and returns the front element.
- `peek()` — returns the front element without removing it.
- `__len__()` — returns the number of elements in the queue.
- `is_empty()` — checks whether the queue is empty.

## Implementation

The queue uses a custom `Node` class to store elements and link them together.

It maintains `front` and `rear` references to manage the queue efficiently without using Python's built-in list as its underlying storage.

## Running the Project

```bash
python3 mini_queue.py
```

## Concepts Practiced

- Classes and objects
- References and linked nodes
- FIFO operations
- Python special methods
- Handling empty queues

