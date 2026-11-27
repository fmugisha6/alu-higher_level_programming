# SQL - Introduction

This project introduces basic SQL with MySQL 8.0: creating and deleting
databases and tables, inserting, selecting, updating and deleting rows, and
computing averages and groups.

## Usage

Each script is run by piping it into `mysql`, for example:

    cat 10-top_score.sql | mysql -hlocalhost -uroot -p hbtn_0c_0

## Files

| File | Description |
|------|-------------|
| 0-list_databases.sql | Lists all databases |
| 1-create_database_if_missing.sql | Creates hbtn_0c_0 if missing |
| 2-remove_database.sql | Deletes hbtn_0c_0 if it exists |
| 3-list_tables.sql | Lists the tables of a database |
| 4-first_table.sql | Creates first_table |
| 5-full_table.sql | Prints the full description of first_table |
| 6-list_values.sql | Lists all rows of first_table |
| 7-insert_value.sql | Inserts a row in first_table |
| 8-count_89.sql | Counts the records with id = 89 |
| 9-full_creation.sql | Creates second_table and adds rows |
| 10-top_score.sql | Lists records by score, top first |
| 11-best_score.sql | Lists records with a score >= 10 |
| 12-no_cheating.sql | Updates Bob's score to 10 |
| 13-change_class.sql | Removes records with a score <= 5 |
| 14-average.sql | Computes the average score |
| 15-groups.sql | Counts the records per score |
| 16-no_link.sql | Lists records that have a name |
| 100-move_to_utf8.sql | Converts the database, table and field to utf8mb4 |
| 101-avg_temperatures.sql | Average temperature by city |
| 102-top_city.sql | Top 3 cities for July and August |
| 103-max_state.sql | Max temperature of each state |
