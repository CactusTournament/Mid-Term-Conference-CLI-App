
# Conference Management CLI Application

**Author:** Brandon Maloney 
**Date:** October 31, 2025  

A console-based Python application to manage a conference event. Tracks speakers, attendees, sessions, and registrations. Provides an interactive CLI to view, add, update, and remove records.

---

## Table of Contents

- [ Project Overview](#-project-overview)
- [ Requirements](#-requirements)
- [ Setup](#-setup)
- [ Database Initialization](#-database-initialization)
- [ Seeding Sample Data](#-seeding-sample-data)
- [ CLI Commands](#-cli-commands)
- [ Usage Examples](#-usage-examples)
- [ Notes](#-notes)

---

## Project Overview

This project implements a conference management system using:

- **PostgreSQL** for database storage  
- **Python CLI** for user interaction  
- **psycopg2** to connect Python to PostgreSQL  

### Features

- Create and manage **speakers**, **attendees**, and **sessions**
- Register attendees to multiple sessions (**many-to-many relationships**)
- Query sessions by **speaker** or **attendee**
- Update attendee information and manage registrations
- Database normalized to **3NF** for data integrity and efficiency

---

## Requirements

- Python **3.10+**  
- PostgreSQL **13+**  
- Python package: `psycopg2`

### Install Dependencies

```bash
pip install psycopg2



Setup
- Start your PostgreSQL server
- Create the database:
CREATE DATABASE conference_db;


- Update DB_CONFIG in app.py with your PostgreSQL credentials

Database Initialization
Create tables by running:
py app.py init-db


Tables Created
- speakers – Stores speaker information
- attendees – Stores attendee information
- sessions – Stores session details
- registrations – Maps attendees to sessions (many-to-many)

Seeding Sample Data
Insert sample data for testing:
py app.py seed-data


Sample Data Includes
- 5 speakers
- 10 attendees
- 7 sessions
- 15 attendee registrations

🖥️ CLI Commands
|  |  | 
| init-db |  | 
| seed-data |  | 
| show-sessions |  | 
| add-session |  | 
| add-attendee |  | 
| edit-attendee-email |  | 
| delete-attendee |  | 
| register-attendee |  | 
| show-registrations |  | 
| sessions-by-speaker |  | 
| attendees-for-session |  | 
| attendee-count-per-session |  | 
| exit |  | 



Usage Examples
----------------------

Show all sessions
py app.py show-sessions


Update an attendee email
py app.py edit-attendee-email


Follow prompts to enter current and new email.
Add a new session
py app.py add-session


Enter:
- Session title
- Speaker ID
- Date & time (format: YYYY-MM-DD HH:MM)
Remove an attendee
py app.py delete-attendee


Enter the attendee’s email.
List attendees for a session
py app.py attendees-for-session


Enter the session ID.
List sessions by a speaker
py app.py sessions-by-speaker


Enter the speaker ID.
Count attendees per session
py app.py attendee-count-per-session




