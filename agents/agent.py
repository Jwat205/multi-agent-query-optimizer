# class Agent:
#   __init__(agent_id, role, llm_provider)
#   async generate_prompt(question, reference_sql) -> role-specific prompt
#   async call_llm(prompt)                         -> Groq / Claude / Ollama API call
#   async propose_query(question, reference_sql)   -> return Proposal
#   parse_sql_response(response)                   -> extract SQL from LLM response
