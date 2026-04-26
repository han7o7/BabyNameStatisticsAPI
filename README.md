# Baby Name Statistics API

## Project Overview
This project is a Baby Name Statistics system built using Python, SQLite, and FastAPI. It allows users to load, store, and analyze baby name data from the U.S. Social Security dataset.

The system supports both:
- A console-based application (for direct interaction)
- A web API (for querying data through a browser)

---

## Group Members
- Atahan Ors
- Daniel Episcopo
- Troy Naill

---

## Features

### Database (SQLite)
- Stores baby name data in a table called `names`
- Fields: id, name, sex, count, year

### Console Application
Users can:
- Load data from CSV
- Add new records
- Search names
- Update records
- Delete records
- View sample records

### API (FastAPI)
Users can:
- Retrieve name statistics via HTTP requests
- View API documentation in browser

---

## Project Structure
