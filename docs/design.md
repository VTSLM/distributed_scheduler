# Distributed Task Scheduler

## Goal
Build a system that can execute tasks using multiple workers.

## Components
- Scheduler: accepts tasks and assigns them
- Worker: executes tasks
- Task Queue: stores pending tasks

## Task Format
Each task contains:
- id
- command (shell command)
- status (PENDING, RUNNING, SUCCESS, FAILED)

## Flow
User → Scheduler → Queue → Worker → Result

## Future Improvements
- Retry mechanism
- Priority queue
- Distributed workers
- Persistent storage