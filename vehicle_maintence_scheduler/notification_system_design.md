# Vehicle Maintenance Scheduler

This is a backend project developed using FastAPI.

The project gets depot and vehicle data from the given APIs and finds the best maintenance tasks using the Knapsack Algorithm.

## Tools Used

- Python
- FastAPI
- Postman

## API

```http
GET /api/optimize
```

## Run Project

```bash
uvicorn app.main:app --reload
```

## Features

- Fetch depot data
- Fetch vehicle data
- Optimize maintenance tasks
- Return JSON response

## Author

Prabu Arvind M