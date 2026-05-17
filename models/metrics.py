# @dataclass QueryMetrics:
#   query_id, timestamp
#   total_latency_ms, agent_proposals, valid_proposals
#   invalid_proposals, hallucination_caught
#   ground_truth_matches, cost_savings_percent
#   sla_passed, compliance_passed
#   methods: hallucination_rate(), validity_rate()

# @dataclass BenchmarkMetrics:
#   total_queries, total_latency_ms, total_valid_proposals
#   total_invalid_proposals, total_hallucinations_caught
#   total_cost_savings, sla_passes, compliance_passes
#   latencies list (for percentile computation)
#   methods: avg_latency(), hallucination_catch_rate()
#            validity_rate(), avg_cost_savings()
#            sla_compliance_rate(), compliance_rate()
#            p50(), p95(), p99()
#            report()
