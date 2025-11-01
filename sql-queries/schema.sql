-- Description: Schema for Conference Event Management System
-- Author: Brandon Maloney
-- Date: 2025-10-27

-- Drop existing tables (safe to run during development)
DROP TABLE IF EXISTS registrations;
DROP TABLE IF EXISTS sessions;
DROP TABLE IF EXISTS attendees;
DROP TABLE IF EXISTS speakers;

-- Speakers table
CREATE TABLE speakers (
    speaker_id SERIAL PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    specialty VARCHAR(255) NOT NULL
);

-- Attendees table
CREATE TABLE attendees (
    attendee_id SERIAL PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    organization VARCHAR(255) 
);

-- Sessions table
CREATE TABLE sessions (
    session_id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    speaker_id INTEGER NOT NULL REFERENCES speakers(speaker_id) ON DELETE RESTRICT,
    session_start TIMESTAMP NOT NULL,
    duration_minutes INTEGER NOT NULL CHECK (duration_minutes > 0)
);

-- Registrations table (many-to-many between attendees and sessions)
CREATE TABLE registrations (
    session_id INTEGER NOT NULL REFERENCES sessions(session_id) ON DELETE CASCADE,
    attendee_id INTEGER NOT NULL REFERENCES attendees(attendee_id) ON DELETE CASCADE,
    registered_at TIMESTAMP DEFAULT now() NOT NULL,
    PRIMARY KEY (session_id, attendee_id)
);

-- Helpful indexes
CREATE INDEX idx_sessions_speaker ON sessions(speaker_id);
CREATE INDEX idx_sessions_start ON sessions(session_start);
CREATE INDEX idx_registrations_attendee ON registrations(attendee_id);
