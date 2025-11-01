"""
Conference Management CLI Application
Author: Brendan Maloney
Date: 2025-10-31
"""

import psycopg2
from psycopg2.extras import RealDictCursor
from dateutil import parser as dateparser

DB_NAME = "conference_db"
DB_USER = "postgres"
DB_PASS = "623459"  
DB_HOST = "localhost"
DB_PORT = "5432"

def get_db_connection():
    return psycopg2.connect(
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASS,
        host=DB_HOST,
        port=DB_PORT
    )

def init_db():
    """Create database tables for the conference management system."""
    try:
        conn = get_db_connection()
        cur = conn.cursor()

        # Drop tables if they exist (for clean re-initialization)
        cur.execute("DROP TABLE IF EXISTS registrations;")
        cur.execute("DROP TABLE IF EXISTS sessions;")
        cur.execute("DROP TABLE IF EXISTS attendees;")
        cur.execute("DROP TABLE IF EXISTS speakers;")
        conn.commit()

        # Create speakers table
        cur.execute("""
            CREATE TABLE speakers (
                id SERIAL PRIMARY KEY,
                first_name TEXT NOT NULL,
                last_name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                specialization TEXT
            );
        """)
        print("Created table: speakers")

        # Create attendees table
        cur.execute("""
            CREATE TABLE attendees (
                id SERIAL PRIMARY KEY,
                first_name TEXT NOT NULL,
                last_name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                organization TEXT
            );
        """)
        print("Created table: attendees")

        # Create sessions table
        cur.execute("""
            CREATE TABLE sessions (
                id SERIAL PRIMARY KEY,
                title TEXT NOT NULL,
                speaker_id INTEGER NOT NULL REFERENCES speakers(id) ON DELETE CASCADE,
                session_datetime TIMESTAMP NOT NULL
            );
        """)
        print("Created table: sessions")

        # Create registrations table (many-to-many)
        cur.execute("""
            CREATE TABLE registrations (
                id SERIAL PRIMARY KEY,
                attendee_id INTEGER NOT NULL REFERENCES attendees(id) ON DELETE CASCADE,
                session_id INTEGER NOT NULL REFERENCES sessions(id) ON DELETE CASCADE,
                UNIQUE(attendee_id, session_id)
            );
        """)
        print("Created table: registrations")

        conn.commit()
        cur.close()
        conn.close()
        print("Database initialized successfully.")
    except Exception as e:
        print("Error initializing database:", e)


def seed_data():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        # Sample speakers
        speakers = [
            ('Alice', 'Johnson', 'alice.johnson@example.com', 'AI'),
            ('Bob', 'Smith', 'bob.smith@example.com', 'Cybersecurity'),
            ('Carol', 'Lee', 'carol.lee@example.com', 'Web Development'),
            ('David', 'Nguyen', 'david.nguyen@example.com', 'Cloud Computing'),
            ('Eva', 'Martinez', 'eva.martinez@example.com', 'Data Science')
        ]
        cur.executemany("""
            INSERT INTO speakers (first_name, last_name, email, specialization)
            VALUES (%s,%s,%s,%s)
            ON CONFLICT DO NOTHING
        """, speakers)

        # Sample attendees
        attendees = [
            ('John','Doe','john.doe@example.com','TechCorp'),
            ('Jane','Smith','jane.smith@example.com','InnovateInc'),
            ('Mike','Brown','mike.brown@example.com',None),
            ('Lisa','White','lisa.white@example.com','DevStudio'),
            ('Tom','Harris','tom.harris@example.com','TechCorp'),
            ('Emma','Davis','emma.davis@example.com',None),
            ('Ryan','Wilson','ryan.wilson@example.com','InnovateInc'),
            ('Olivia','Taylor','olivia.taylor@example.com','TechCorp'),
            ('Sophia','Moore','sophia.moore@example.com',None),
            ('Liam','Anderson','liam.anderson@example.com','DevStudio')
        ]
        cur.executemany("""
            INSERT INTO attendees (first_name, last_name, email, organization)
            VALUES (%s,%s,%s,%s)
            ON CONFLICT DO NOTHING
        """, attendees)

        # Sample sessions
        sessions = [
            ('AI Basics', 1, '2025-11-05 10:00:00'),
            ('Advanced AI', 1, '2025-11-05 14:00:00'),
            ('Cybersecurity 101', 2, '2025-11-06 09:00:00'),
            ('Web Dev Workshop', 3, '2025-11-06 11:00:00'),
            ('Cloud Computing Intro', 4, '2025-11-07 10:00:00'),
            ('Data Science Trends', 5, '2025-11-07 13:00:00'),
            ('Full Stack Deep Dive', 3, '2025-11-08 09:30:00')
        ]
        cur.executemany("""
            INSERT INTO sessions (title, speaker_id, session_datetime)
            VALUES (%s,%s,%s)
            ON CONFLICT DO NOTHING
        """, sessions)

        # Sample registrations
        registrations = [
            (1,1),(2,1),(3,2),(4,2),(5,3),(6,3),
            (7,4),(8,4),(9,5),(10,5),(1,6),(2,6),
            (3,7),(4,7),(5,1)
        ]
        cur.executemany("""
            INSERT INTO registrations (attendee_id, session_id)
            VALUES (%s,%s)
            ON CONFLICT DO NOTHING
        """, registrations)

        conn.commit()
        print("Sample data inserted successfully.")
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Error inserting sample data: {e}")

def show_sessions():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("""
            SELECT s.id, s.title, s.session_datetime, sp.first_name, sp.last_name
            FROM sessions s
            JOIN speakers sp ON s.speaker_id = sp.id
            ORDER BY s.session_datetime
        """)
        sessions = cur.fetchall()
        print("Sessions:")
        for s in sessions:
            print(f"ID: {s[0]}, Title: {s[1]}, Date: {s[2]}, Speaker: {s[3]} {s[4]}")
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Error showing sessions: {e}")

def add_attendee():
    try:
        first_name = input("Enter first name: ")
        last_name = input("Enter last name: ")
        email = input("Enter email: ")
        org = input("Enter organization (or leave blank): ") or None
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("INSERT INTO attendees (first_name,last_name,email,organization) VALUES (%s,%s,%s,%s)",
                    (first_name,last_name,email,org))
        conn.commit()
        print("Attendee added successfully.")
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Error adding attendee: {e}")

def edit_attendee_email():
    try:
        attendee_id = input("Enter attendee ID: ")
        new_email = input("Enter new email: ")
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("UPDATE attendees SET email=%s WHERE id=%s", (new_email, attendee_id))
        conn.commit()
        print("Email updated successfully.")
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Error updating email: {e}")

def delete_attendee():
    try:
        attendee_id = input("Enter attendee ID to delete: ")
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM attendees WHERE id=%s", (attendee_id,))
        conn.commit()
        print("Attendee deleted successfully.")
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Error deleting attendee: {e}")

def add_session():
    try:
        title = input("Enter session title: ")
        speaker_id = input("Enter speaker ID: ")
        date_input = input("Enter session date and time (YYYY-MM-DD HH:MM): ")
        dt = dateparser.parse(date_input)
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("INSERT INTO sessions (title,speaker_id,session_datetime) VALUES (%s,%s,%s)",
                    (title,speaker_id,dt))
        conn.commit()
        print("Session added successfully.")
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Error adding session: {e}")

def register_attendee():
    try:
        attendee_id = input("Enter attendee ID: ")
        session_id = input("Enter session ID: ")
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("INSERT INTO registrations (attendee_id, session_id) VALUES (%s,%s)",
                    (attendee_id, session_id))
        conn.commit()
        print("Attendee registered successfully.")
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Error registering attendee: {e}")

def show_registrations():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("""
            SELECT r.id, a.first_name, a.last_name, s.title
            FROM registrations r
            JOIN attendees a ON r.attendee_id = a.id
            JOIN sessions s ON r.session_id = s.id
            ORDER BY r.id
        """)
        regs = cur.fetchall()
        print("Registrations:")
        for r in regs:
            print(f"ID: {r[0]}, Attendee: {r[1]} {r[2]}, Session: {r[3]}")
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Error showing registrations: {e}")

def main():
    options = ["init-db","seed-data","show-sessions","add-session",
               "add-attendee","edit-attendee-email","delete-attendee","register-attendee",
               "show-registrations","exit"]
    while True:
        print(f"\nOptions: {' | '.join(options)}")
        choice = input("Choose an option: ").strip()
        if choice == "init-db":
            init_db()
        elif choice == "seed-data":
            seed_data()
        elif choice == "show-sessions":
            show_sessions()
        elif choice == "add-session":
            add_session()
        elif choice == "add-attendee":
            add_attendee()
        elif choice == "edit-attendee-email":
            edit_attendee_email()
        elif choice == "delete-attendee":
            delete_attendee()
        elif choice == "register-attendee":
            register_attendee()
        elif choice == "show-registrations":
            show_registrations()
        elif choice == "exit":
            print("Exiting...")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
