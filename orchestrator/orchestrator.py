# class Orchestrator:
#   __init__(reference_sql, question, user_role)
#   async run_optimization()
#   async spawn_agents()            -> create 4 agents (JOIN, SUBQUERY, CTE, WINDOW)
#   async process_event_queue()     -> sequential proposal processing
#   async validate_proposals(proposals) -> multi-level validation pipeline
#   rank_and_select(valid_proposals)    -> pick best proposal
#   update_metrics(result)          -> record to PostgreSQL + weighted graph
#   get_query_criticality(question) -> CRITICAL / HIGH / NORMAL
