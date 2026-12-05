# SEVEN: Multi-agent engineering architecture

## Scope
SEVEN is a model-independent evidence SDK for multi-agent coding, not an LLM evaluator replacement. Planner, Generator and Evaluator are external roles. This architecture is our design, inspired by agentic workflows, not an official Anthropic specification.

## Evidence contract
Each run records specification ID, source revision, tool version, input hash, environment, findings, measurements and verification outcomes. Missing evidence is UNKNOWN. A detector finding is not automatically a proven defect. PASS applies only to explicit checked criteria.

## Trust boundaries
Generator cannot modify frozen acceptance criteria or evaluator fixtures without approval. Evaluator consumes evidence but cannot rewrite raw results. Untrusted generated code must not execute until an isolated runner is implemented. Enforce bounded repair iterations and human approval for specification changes.

## Proposed dataflow
Specification -> Planner -> Generator -> ULTRA EYE -> HAWK Alpha -> HAWK Beta -> HAWK Gamma -> Evidence -> Evaluator -> acceptance gate. Failed checks may trigger bounded repair; UNKNOWN is not PASS.

## Experiments
Compare single agent, generator/evaluator, planner/generator/evaluator, multi-agent with conventional tools, and multi-agent with SEVEN. Freeze tasks, acceptance tests and resource budgets. Measure defect precision/recall, task success, mutation score, latency, token use and repair iterations. Report missing measurements and negative results.

## Implementation status
Architecture proposal only. Existing ULTRA EYE AST checks are preliminary; orchestration, sandbox, evidence store and experimental evaluation are not yet implemented.
