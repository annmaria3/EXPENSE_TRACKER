# Expense Tracker

## Overview

A simple expense tracking web application built using Flask and SQLite.

## Features

* Add Expense
* View Expenses
* Edit Expense
* Delete Expense
* Monthly Summary
* Category Filter
* Input Validation

## Tech Stack

* Python
* Flask
* SQLite
* HTML

## How to Run

Install Flask:

pip install flask

Run the application:

python app.py

Open:

http://127.0.0.1:5000

## Database

SQLite database: expenses.db

Table: expenses

Fields:

* id
* title
* amount
* category
* date
* note

## Tradeoffs

* Focused on functionality rather than advanced UI design.
* Used SQLite because it requires no additional setup.
* Prioritized CRUD operations and summary features within the time limit.

## Edge Cases Handled

* Empty title validation
* Invalid amount validation
* Empty expense list handling
* Category filtering
