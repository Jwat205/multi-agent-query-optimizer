# @dataclass Proposal:
#   agent_id, role, sql, timestamp, confidence, error

# @dataclass ValidationResult:
#   proposal_id, agent_id, is_valid, validation_stage
#   error_message, execution_time_ms, rows_returned
#   cost_cents, compliance_passed

# @dataclass OptimizationResult:
#   query_id, user_role, reference_sql
#   best_agent_id, best_sql, execution_time_ms, cost_cents
#   cost_delta_percent, compliance_passed
#   sla_target_seconds, sla_actual_seconds, sla_status
#   query_criticality, confidence, timestamp
