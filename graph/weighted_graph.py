# class WeightedGraph:
#   __init__(file_path)
#   add_result(approach, execution_time, cost, valid) -> record metric
#   get_stats(approach)                               -> avg_time, success_rate
#   save_to_json()                                    -> persist to file
#   load_from_json()                                  -> load from file
#   get_best_approaches()                             -> ranked by success rate
#   should_explore_underexplored(approach)            -> exploration bias flag
#   update_from_db(db_results)                        -> sync with PostgreSQL
