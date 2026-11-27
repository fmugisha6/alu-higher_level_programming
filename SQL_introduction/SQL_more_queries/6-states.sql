-- Creates the database hbtn_0d_usa and the table states in it.
-- Creates the database if it doesn't already exist.
CREATE DATABASE IF NOT EXISTS hbtn_0d_usa;
-- Creates the table if it doesn't already exist.
CREATE TABLE IF NOT EXISTS hbtn_0d_usa.states (
    id INT UNIQUE NOT NULL AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(256) NOT NULL
);
