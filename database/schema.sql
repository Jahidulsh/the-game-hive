-- The Game Hive database.
-- Tables and columns match the SQL statements used by the games.

CREATE DATABASE IF NOT EXISTS db_game;
USE db_game;

CREATE TABLE IF NOT EXISTS players (
    player_uid VARCHAR(50) PRIMARY KEY,
    player_name VARCHAR(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS brickbuster_leaderboard (
    player_id VARCHAR(50) PRIMARY KEY,
    total_score INT NOT NULL DEFAULT 0,
    highest_level INT NOT NULL DEFAULT 1,
    difficulty VARCHAR(20) NOT NULL DEFAULT 'normal',
    last_played DATETIME,
    FOREIGN KEY (player_id) REFERENCES players(player_uid) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS hangman_leaderboard (
    player_id VARCHAR(50) PRIMARY KEY,
    score INT NOT NULL DEFAULT 0,
    FOREIGN KEY (player_id) REFERENCES players(player_uid) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS maze_leaderboard (
    player_id VARCHAR(50) PRIMARY KEY,
    points INT NOT NULL DEFAULT 0,
    FOREIGN KEY (player_id) REFERENCES players(player_uid) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS tictactoe_leaderboard (
    player_id VARCHAR(50) PRIMARY KEY,
    wins INT NOT NULL DEFAULT 0,
    losses INT NOT NULL DEFAULT 0,
    ties INT NOT NULL DEFAULT 0,
    FOREIGN KEY (player_id) REFERENCES players(player_uid) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS trapper_leaderboard (
    player_id VARCHAR(50) PRIMARY KEY,
    time_survived INT NOT NULL DEFAULT 0,
    walls_placed INT NOT NULL DEFAULT 0,
    FOREIGN KEY (player_id) REFERENCES players(player_uid) ON DELETE CASCADE
);
