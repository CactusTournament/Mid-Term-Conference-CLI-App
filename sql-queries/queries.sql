-- Description: Required query examples for the assignment
-- Author: Brandon Maloney
-- Date: 2025-10-31

-- 1) Find all sessions a specific attendee is registered for (given their email).
-- Parameter: attendee_email
-- Returns: session title, start time, duration, speaker name
PREPARE sessions_for_attendee(text) AS
SELECT s.session_id, s.title, s.session_start, s.duration_minutes,
       sp.first_name || ' ' || sp.last_name AS speaker_name
FROM attendees a
JOIN registrations r ON a.attendee_id = r.attendee_id
JOIN sessions s ON s.session_id = r.session_id
JOIN speakers sp ON s.speaker_id = sp.speaker_id
WHERE a.email = $1
ORDER BY s.session_start;

-- Example execution:
-- EXECUTE sessions_for_attendee('brian.lee@example.org');

-- 2) Given a session title, list all attendees registered for that session.
-- Parameter: session_title (exact match)
PREPARE attendees_for_session(text) AS
SELECT a.attendee_id, a.first_name, a.last_name, a.email, a.organization
FROM sessions s
JOIN registrations r ON s.session_id = r.session_id
JOIN attendees a ON r.attendee_id = a.attendee_id
WHERE s.title = $1
ORDER BY a.last_name, a.first_name;

-- Example:
-- EXECUTE attendees_for_session('Kubernetes for Teams');

-- 3) Retrieve the schedule (title, time, and speaker) for all sessions presented by a specific speaker.
-- Parameter: speaker_email
PREPARE sessions_by_speaker(text) AS
SELECT s.session_id, s.title, s.session_start, s.duration_minutes
FROM speakers sp
JOIN sessions s ON sp.speaker_id = s.speaker_id
WHERE sp.email = $1
ORDER BY s.session_start;

-- Example:
-- EXECUTE sessions_by_speaker('aisha.nguyen@example.com');

-- 4) Find all attendees attending at least one session from a specific speaker.
-- Parameter: speaker_email
PREPARE attendees_for_speaker(text) AS
SELECT DISTINCT a.attendee_id, a.first_name, a.last_name, a.email, a.organization
FROM speakers sp
JOIN sessions s ON s.speaker_id = sp.speaker_id
JOIN registrations r ON r.session_id = s.session_id
JOIN attendees a ON a.attendee_id = r.attendee_id
WHERE sp.email = $1
ORDER BY a.last_name, a.first_name;

-- Example:
-- EXECUTE attendees_for_speaker('carlos.mendes@example.com');

-- 5) List all sessions occurring on a specific date.
-- Parameter: date (YYYY-MM-DD)
PREPARE sessions_on_date(date) AS
SELECT s.session_id, s.title, s.session_start, s.duration_minutes,
       sp.first_name || ' ' || sp.last_name AS speaker_name
FROM sessions s
JOIN speakers sp ON s.speaker_id = sp.speaker_id
WHERE s.session_start::date = $1
ORDER BY s.session_start;

-- Example:
-- EXECUTE sessions_on_date('2025-11-06'::date);
