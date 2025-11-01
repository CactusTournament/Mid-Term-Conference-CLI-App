-- Description: Sample data for conference database
-- Author: Example Student
-- Date: 2025-10-31

-- Insert speakers (>=5)
INSERT INTO speakers (first_name, last_name, email, specialty) VALUES
('Aisha', 'Nguyen', 'aisha.nguyen@example.com', 'Cloud Infrastructure'),
('Carlos', 'Mendes', 'carlos.mendes@example.com', 'Data Science'),
('Emily', 'Johnson', 'emily.johnson@example.com', 'Security'),
('Ravi', 'Kumar', 'ravi.kumar@example.com', 'DevOps'),
('Lina', 'Peterson', 'lina.peterson@example.com', 'Frontend Performance');

-- Insert attendees (>=10)
INSERT INTO attendees (first_name, last_name, email, organization) VALUES
('Brian', 'Lee', 'brian.lee@example.org', 'Acme Corp'),
('Sofia', 'Martinez', 'sofia.martinez@example.org', 'Beta Ltd'),
('Omar', 'Ali', 'omar.ali@example.org', 'Gamma Co'),
('Hannah', 'Smith', 'hannah.smith@example.org', NULL),
('Marcus', 'Brown', 'marcus.brown@example.org', 'Delta Inc'),
('Yuki', 'Tanaka', 'yuki.tanaka@example.org', 'Epsilon LLC'),
('Priya', 'Desai', 'priya.desai@example.org', 'Sigma'),
('Noah', 'Dawson', 'noah.dawson@example.org', NULL),
('Zoe', 'Hernandez', 'zoe.hernandez@example.org', 'StartupX'),
('Liam', 'O\'Connor', 'liam.oconnor@example.org', 'Innovate');

-- Insert sessions (>=7)
-- Use a variety of dates
INSERT INTO sessions (title, speaker_id, session_start, duration_minutes) VALUES
('Building Resilient Cloud Architectures', 1, '2025-11-05 09:00:00', 60),
('Data Pipelines at Scale', 2, '2025-11-05 10:30:00', 45),
('Modern Application Security', 3, '2025-11-05 14:00:00', 50),
('Kubernetes for Teams', 4, '2025-11-06 09:30:00', 90),
('Optimizing React Performance', 5, '2025-11-06 11:30:00', 60),
('Observability and Monitoring', 1, '2025-11-06 14:00:00', 45),
('MLOps: Productionizing Models', 2, '2025-11-07 10:00:00', 60);

-- Insert registrations (>=15)
-- Mix attendees across sessions
INSERT INTO registrations (session_id, attendee_id) VALUES
(1, 1),(1, 2),(1, 3),
(2, 2),(2, 4),(2, 5),
(3, 6),(3, 7),
(4, 1),(4, 8),(4, 9),
(5, 5),(5, 10),(5, 3),
(6, 2),(6, 7),
(7, 9);

-- That's 17 registrations total.
