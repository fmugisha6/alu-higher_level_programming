# SQL - More queries

This project covers MySQL users and privileges, table constraints (NOT NULL,
DEFAULT, UNIQUE, PRIMARY KEY, AUTO_INCREMENT, FOREIGN KEY), subqueries, and
JOINs (INNER and LEFT) with aggregation.

## Usage

Pipe a script into `mysql`, passing the database name when the task asks for it:

    cat 8-cities_of_california_subquery.sql | mysql -hlocalhost -uroot -p hbtn_0d_usa

## Files

| File | Description |
|------|-------------|
| 0-privileges.sql | Lists the privileges of user_0d_1 and user_0d_2 |
| 1-create_user.sql | Creates user_0d_1 with all privileges |
| 2-create_read_user.sql | Creates hbtn_0d_2 and user_0d_2 with SELECT only |
| 3-force_name.sql | Creates force_name with name NOT NULL |
| 4-never_empty.sql | Creates id_not_null with id defaulting to 1 |
| 5-unique_id.sql | Creates unique_id with a unique id defaulting to 1 |
| 6-states.sql | Creates hbtn_0d_usa and the states table |
| 7-cities.sql | Creates the cities table with a foreign key to states |
| 8-cities_of_california_subquery.sql | Cities of California using a subquery |
| 9-cities_by_state_join.sql | Cities with their state using a JOIN |
| 10-genre_id_by_show.sql | Shows with at least one genre |
| 11-genre_id_all_shows.sql | All shows, NULL when there is no genre |
| 12-no_genre.sql | Shows without a genre |
| 13-count_shows_by_genre.sql | Number of shows per genre |
| 14-my_genres.sql | Genres of the show Dexter |
| 15-comedy_only.sql | All Comedy shows |
| 16-shows_by_genre.sql | All shows with their genres |
