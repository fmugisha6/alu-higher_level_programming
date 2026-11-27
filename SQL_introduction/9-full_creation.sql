-- Creates the table second_table and adds multiple rows to it.
CREATE TABLE IF NOT EXISTS second_table (
    id INT,
    name VARCHAR(256),
    score INT
);
-- Adds the record John.
INSERT INTO second_table (id, name, score) VALUES (1, 'John', 10);
-- Adds the record Alex.
INSERT INTO second_table (id, name, score) VALUES (2, 'Alex', 3);
-- Adds the record Bob.
INSERT INTO second_table (id, name, score) VALUES (3, 'Bob', 14);
-- Adds the record George.
INSERT INTO second_table (id, name, score) VALUES (4, 'George', 8);
