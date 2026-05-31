CREATE DATABASE IF NOT EXISTS soc_monitoring;

USE soc_monitoring;

CREATE TABLE IF NOT EXISTS soc_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    failed_attempts INT NOT NULL,
    port INT NOT NULL,
    traffic INT NOT NULL,
    incident_priority VARCHAR(20) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO soc_logs (failed_attempts, port, traffic, incident_priority) VALUES
(0, 80, 5, 'P5 Very Low'),
(12, 8080, 35, 'P4 Low'),
(25, 3389, 50, 'P3 Medium'),
(55, 3389, 80, 'P2 High'),
(100, 22, 99, 'P1 Critical');
