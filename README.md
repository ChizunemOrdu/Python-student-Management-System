# Python Student Management System

A Python-based Student Management System built using TCP socket programming. The application uses a client-server architecture to manage student records and stores data in a JSON file.

## Features

- Register new students.
- View individual student information.
- View all registered students.
- Update student information.
- Delete student records.
- Automatically assign student IDs.
- Store student records using JSON.
- Handle multiple client connections using threading.

## Project Structure

```text
Python-Student-Management-System/
│
├── client.py
├── server.py
├── database.py
├── students.json
└── README.md
```

## Technologies Used

- Python
- Socket Programming
- TCP/IP
- JSON
- Threading

## Python Concepts Applied

- Functions and modular programming
- Client-server communication
- File handling
- Data serialization with JSON
- CRUD operations
- Multithreading
- Exception handling

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/ChizunemOrdu/Python-Student-Management-System.git
```

### 2. Navigate into the project directory

```bash
cd Python-Student-Management-System
```

### 3. Start the server

```bash
python server.py
```

### 4. Open another terminal and start the client

```bash
python client.py
```

### 5. Use the application

Follow the menu displayed by the client to register, view, update, and delete student records.

## Database

Student records are stored in `students.json`.

The database file is automatically initialized when the server starts if it does not already exist.

## Requirements

- Python 3.x
- No external Python packages required.

## Learning Purpose

This project was developed to practise Python programming, TCP socket communication, client-server architecture, JSON data storage, and basic database management operations.

## Author

**Chizunem Ordu**

GitHub: [ChizunemOrdu](https://github.com/ChizunemOrdu)
