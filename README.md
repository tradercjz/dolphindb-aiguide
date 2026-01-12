# DolphinDB Skills - Standalone Documentation

This directory contains comprehensive DolphinDB documentation and skill files, organized as a standalone project.

## Structure

```
skills/dolphindb/
├── SKILL.md                    # Main entry point
├── streaming.md                # Streaming engines and CEP (963 lines)
├── scripting_sql.md            # SQL and programming (1178 lines)
├── deployment.md               # Deployment and architecture
├── ecosystem.md                # APIs and plugins
├── functions.md                # Function reference index
├── functions_*.md              # 16 function category files (620+ functions)
└── docs/                       # Referenced documentation (497 files)
    ├── stream/                 # Streaming documentation (17 files)
    ├── progr/                  # Programming documentation (43 files)
    ├── funcs/                  # Function documentation (419 files)
    ├── sys_man/                # System management (8 files)
    ├── plugins/                # Plugin documentation (5 files)
    ├── api/                    # API documentation (1 file)
    ├── db_distr_comp/          # Database and distributed computing (3 files)
    └── deploy/                 # Deployment documentation (2 files)
```

## Content Overview

### 1. Streaming & Engines (streaming.md)
- **10 Streaming Engines**: TimeSeries, ReactiveState, CrossSectional, DailyTimeSeries, AsofJoin, SessionWindow, AnomalyDetection, WindowJoin, EquiJoin, LookupJoin
- **CEP**: Complex Event Processing with events, monitors, and pattern matching
- **100+ Operators**: Stateful operators (cumulative, moving window, time-based, sequence, technical indicators), stateless operators, custom operators

### 2. SQL & Scripting (scripting_sql.md)
- **SQL Extensions**: context by, pivot by, asof join, window join
- **Window Functions**: Complete OVER clause with PARTITION BY, ORDER BY, window frames (ROWS/RANGE), 30+ analytical functions
- **HINT Keywords**: 10 query optimization hints
- **Functions**: Named functions, lambda expressions (4 syntax variations), mutable/immutable parameters, user-defined aggregate functions
- **Programming**: Data types, operators, control flow, OOP, vectorization, meta-programming

### 3. Functions Reference (functions.md + functions_*.md)
- **1000+ Functions** organized into 16 categories
- **Categories**: Math/Statistics, Financial, String/Temporal, Data Manipulation, Table/Database, System, Streaming, SQL, ML, Operators, High-Order, Permissions, Filesystem, Environment, Metaprogramming, MCP

### 4. Deployment & Architecture (deployment.md)
- Cluster architecture, deployment modes, high availability

### 5. Ecosystem (ecosystem.md)
- APIs (Python, Java, C++), plugins, connectivity

## Usage

### For AI/LLM Systems
Start with `SKILL.md` to understand the module structure and navigate to specific topics.

### For Developers
1. Browse `SKILL.md` for overview
2. Navigate to specific skill files for detailed guides
3. Follow links to `docs/` for comprehensive documentation

## Path Convention

All documentation links use relative paths:
```markdown
[Text](./docs/stream/str_intro.md)
```

This allows the directory to be:
- Moved independently
- Distributed as standalone package
- Used without parent project dependencies

## Statistics

- **Skill Files**: 22 files (1 main + 5 modules + 16 function categories)
- **Documentation**: 497 files in docs/
- **Total Lines**: ~4000 lines of skill content
- **Documentation Links**: 617 references

## Version

Created: 2026-01-12
Based on: DolphinDB documentation (dolphindbdocs/)

## License

Documentation content © DolphinDB (浙江智臾科技有限公司)
