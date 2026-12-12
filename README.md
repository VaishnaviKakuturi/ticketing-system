# Ticketing System API

A small REST API for support tickets, built with Python, FastAPI, SQLAlchemy and SQLite.

## Features
- Create tickets with a title, description and priority
- List tickets, filtered by status or priority
- Controlled status changes: Open -> In-Progress -> Closed (In-Progress can return to Open)
- Index on status and priority

## Run
    pip install -r requirements.txt
    uvicorn main:app --reload

API docs: http://localhost:8000/docs

## Test
    python -m unittest discover tests

## Limits
No authentication or user roles, and priority accepts any text.
