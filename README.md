# Data Redundancy Removal System

A Python Flask web application that identifies duplicate records, validates user information, and stores unique verified records using SQLite.

## Features

- User data validation
- Email format validation
- 10-digit phone number validation
- Duplicate email detection
- Similar record detection
- SQLite database storage
- Dashboard with total unique records
- Recent records display
- Parameterized SQL queries

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS

## Project Structure

```text
DataRedundancyRemovalSystem/
├── app.py
├── database.py
├── deduplication.py
├── requirements.txt
├── .gitignore
├── README.md
├── database.db
├── templates/
│   ├── index.html
│   ├── add_data.html
│   └── records.html
└── static/
    └── style.css
```

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python app.py
```

Open your browser:

http://127.0.0.1:5000

## Purpose

The system helps prevent duplicate entries and maintains clean, consistent, and verified records.

## Future Enhancements

- Cloud database integration
- Advanced similarity matching
- User authentication
- Data export functionality
- Deployment to a cloud platform