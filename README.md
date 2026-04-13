# Task Scheduler Environment

This project implements a **Task Scheduler Environment** designed for AI agents. In this environment, an agent must select and execute system tasks based on their priority levels to maximize rewards and ensure efficient processing.

## Project Description

The Task Scheduler Environment simulates a real-world task queue where tasks are assigned priorities ranging from High to Low. An AI agent interacts with the environment to decide the execution order, aiming for the highest cumulative reward.

## Task Difficulty

The environment supports three difficulty levels, each with a pre-configured set of tasks:

- **Easy**: 2 tasks
- **Medium**: 3 tasks
- **Hard**: 6 tasks

## Reward Logic

Rewards are distributed based on the priority of the task successfully executed:

- **High Priority**: 1.0 reward
- **Medium Priority**: 0.6 reward
- **Low Priority**: 0.3 reward

The final score is normalized based on the total potential reward, providing a performance metric between 0.0 and 1.0.

## How to Run

To execute the environment and run the inference for all difficulty levels, use the following command:

```bash
python inference.py
```

## Deployment

This project contains a `Dockerfile` and is designed to be lightweight and compatible with containerized deployments, including Hugging Face Spaces.
