# HAWK Alpha

Initial static dependency graph for simple top-level Python assignments. Each assignment creates a new variable version; version zero denotes an unresolved external input, not a proven undefined variable. Unsupported syntax fails explicitly. No source code is executed. This is not full SSA, CFG, interprocedural analysis, alias analysis, or a correctness proof. Planned extensions include control-flow joins, scope resolution and graph differencing.
