# Python - Object-relational mapping

Scripts that talk to MySQL with `MySQLdb` (tasks 0-5) and with
`SQLAlchemy` (tasks 6-14).

| File | Description |
|------|-------------|
| 0-select_states.py | Lists all states |
| 1-filter_states.py | Lists states starting with N |
| 2-my_filter_states.py | Filters states by user input (with format) |
| 3-my_safe_filter_states.py | Same, safe from SQL injection |
| 4-cities_by_state.py | Lists all cities with their state |
| 5-filter_cities.py | Lists the cities of a given state |
| model_state.py | State class (SQLAlchemy) |
| 7-model_state_fetch_all.py | Lists all State objects |
| 8-model_state_fetch_first.py | Prints the first State |
| 9-model_state_filter_a.py | Lists states containing the letter a |
| 10-model_state_my_get.py | Prints the id of a state by name |
| 11-model_state_insert.py | Adds the state Louisiana |
| 12-model_state_update_id_2.py | Renames the state with id 2 |
| 13-model_state_delete_a.py | Deletes states containing the letter a |
| model_city.py | City class (SQLAlchemy) |
| 14-model_city_fetch_by_state.py | Lists all cities with their state |
| relationship_state.py | State class with the cities relationship |
| relationship_city.py | City class (state reference comes from the relationship) |
| 100-relationship_states_cities.py | Creates California with San Francisco |
| 101-relationship_states_cities_list.py | Lists states with their cities |
| 102-relationship_cities_states_list.py | Lists cities with their state |
