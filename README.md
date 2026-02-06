# Python Beginner Mini Projects (Day Assignments)

These assignments are designed for **beginner Python students** learning backend fundamentals **without frameworks**.

Focus areas:
- Python basics
- Functions and modules
- File handling (JSON)
- Validation
- **Error handling with custom exceptions**
- Clean, readable code

Each assignment:
- Must be written in **ONE `.py` FILE**
- Uses **ONLY Python standard library**
- Is expected to take **TWO DAY**

---

## General Rules (Read Carefully)

- ✅ One Python file only (`app.py` or `main.py`)
- ✅ Use JSON files for storage
- ❌ No databases
- ❌ No frameworks (Flask, FastAPI, Django not allowed)
- ❌ No external libraries
- ✅ Must define **custom exceptions**
- ✅ Must handle errors using `try/except`
- ✅ Program must NOT crash on bad input

---

# Assignment 1: Student Marks Tracker

## Objective
Build a command-line program to manage students and their marks using a JSON file.

---

## Features to Implement

### Commands
```bash
add_student "Student Name"
add_mark student_id subject score
report student_id
top subject
delete_student student_id

Data Rules
Student

id → auto-generated integer

name → required, at least 3 characters

marks → dictionary {subject: score}

Validation Rules

score must be between 0 and 100

subject must contain letters only

student_id must exist

Required Errors

Create custom exceptions:

ValidationError

NotFoundError

StorageError

Examples:

Adding marks to non-existing student

Invalid score (e.g. -10 or 120)

Corrupted JSON file

Example Usage
python app.py add_student "Amina"
python app.py add_mark 1 math 78
python app.py add_mark 1 english 65
python app.py report 1
python app.py top math

Expected Output (Example)
Student: Amina
Math: 78
English: 65
Average: 71.5

Assignment 2: Mini Library System
Objective

Create a library system that allows books to be borrowed and returned.

Features to Implement
Commands
add_book "Book Title"
list
borrow book_id borrower_name
return book_id
remove book_id

Data Rules
Book

id → auto-generated

title

available → true/false

borrowed_by → name or null

Validation Rules

A book cannot be borrowed if already borrowed

A book cannot be returned if it is not borrowed

book_id must exist

Required Errors

Custom exceptions:

NotFoundError

ValidationError

ConflictError

StorageError

Example Usage
python app.py add_book "Python Basics"
python app.py borrow 1 Evans
python app.py return 1
python app.py list

Example Output
[1] Python Basics - Available

Assignment 3: ATM Simulator
Objective

Simulate a basic ATM system using file storage.

Features to Implement
Commands
create "Account Holder Name"
deposit account_id amount
withdraw account_id amount
balance account_id

Data Rules
Account

id

name

balance

Validation Rules

Deposit amount must be positive

Withdraw amount must be positive

Withdraw cannot exceed balance

Account must exist

Required Errors

Custom exceptions:

ValidationError

NotFoundError

InsufficientFundsError

StorageError

Logging (Required)

Every deposit and withdrawal must be logged to:

transactions.log


Example log:

2026-02-06 DEPOSIT account=1 amount=500
2026-02-06 WITHDRAW account=1 amount=200

Example Usage
python app.py create "John"
python app.py deposit 1 500
python app.py withdraw 1 200
python app.py balance 1

Example Output
Account: John
Balance: 300

Submission Instructions (VERY IMPORTANT)

Clone this repository

Create a folder for EACH assignment:

assignment-1/
assignment-2/
assignment-3/


Inside each folder:

app.py


Your program MUST run using:

python app.py <command>


Commit and push your code:

git add .
git commit -m "Completed assignment 2"
git push
