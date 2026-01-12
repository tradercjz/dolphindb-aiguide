---
name: dolphindb
description: Master skill for DolphinDB - High performance time-series database. Covers Deployment, Streaming, SQL, and Ecosystem.
---

# DolphinDB Skill

DolphinDB is a high-performance distributed time-series database with built-in streaming and analytics.

## Skill Modules
This skill is organized into specialized modules using progressive disclosure.

### 1. [Deployment & Architecture](./deployment.md)
- **Content**: Cluster architecture (Controller/Agent/Data Node), Deployment modes (Single/Cluster), and High Availability (HA).
- **When to use**: Questions about installation, server configuration, crash recovery, or system design.
- **Documentation**: [Deployment Guide](./docs/deploy/deploy_intro.md) | [Cluster Management](./docs/sys_man/cluster_manage.md)

### 2. [Streaming & Engines](./streaming.md)
- **Content**: Real-time data processing with comprehensive engine coverage.
    - **Concepts**: Pub/Sub, Stream Tables, Subscription, Persistence, Filtering.
    - **10 Engines**: `TimeSeriesEngine` (OHLC), `ReactiveStateEngine` (Factors/Signals), `CrossSectionalEngine`, `DailyTimeSeriesEngine`, `AsofJoinEngine`, `SessionWindowEngine`, `AnomalyDetectionEngine`, `WindowJoinEngine`, `EquiJoinEngine`, `LookupJoinEngine`.
    - **CEP**: Complex Event Processing with events, monitors, patterns (Sequence, Conjunction, Disjunction, Negation).
    - **Operators**: 100+ stateful operators (cumulative, moving window, time-based, sequence, technical indicators), stateless operators, custom operators with @state decorator.
- **When to use**: Questions about real-time calculation, building pipelines, processing market data feeds, anomaly detection, complex event patterns, or custom streaming operators.
- **Documentation**: [Streaming Intro](./docs/stream/str_intro.md) | [TimeSeries Engine](./docs/stream/time_series_engine.md) | [CEP](./docs/stream/cep.md) | [Stateful Operators](./docs/stream/stateful_operators.md)

### 3. [SQL & Scripting](./scripting_sql.md)
- **Content**: The query language and programming fundamentals.
    - **SQL Extensions**: `context by` (grouping), `pivot by` (reshaping), `aj` (asof join), `wj` (window join).
    - **Window Functions**: Complete OVER clause with PARTITION BY, ORDER BY, window frames (ROWS/RANGE), 30+ analytical functions (aggregate, ranking, position).
    - **HINT Keywords**: 10 query optimization hints (HINT_HASH, HINT_SORT, HINT_VECTORIZED, HINT_EXPLAIN, etc.).
    - **Functions**: Named functions, lambda expressions (4 syntax variations), mutable/immutable parameters, default parameters, user-defined aggregate functions (defg).
    - **Programming**: Data types, operators, control flow, OOP (classes, inheritance), vectorization, meta-programming.
- **When to use**: Writing queries, debugging performance, window functions, query optimization with HINTs, function definitions, lambda expressions, or explaining language syntax.
- **Documentation**: [SQL Intro](./docs/progr/sql/sql_intro.md) | [Context By](./docs/progr/sql/contextBy.md) | [Window Functions](./docs/progr/sql/analyticFunction.md) | [HINT Keywords](./docs/progr/sql/hint.md) | [Named Functions](./docs/progr/named_func.md)

### 4. [Functions Reference](./functions.md)
- **Content**: Comprehensive function reference (1000+ functions).
    - **Categories**: Math, Statistics, Financial, String, Temporal, Data Manipulation, Table, System, Database, Plugins, ML.
- **When to use**: Looking up specific function syntax, parameters, or examples.
- **Documentation**: [Functions by Topics](./docs/funcs/funcs_by_topics.md) | [Function Directory](./docs/funcs)

### 5. [Ecosystem (API & Plugins)](./ecosystem.md)
- **Content**: Connectivity.
    - **APIs**: Java/Python/C++ drivers and Protocol basics.
    - **Plugins**: Loading/Installing plugins (`installPlugin`, `loadPlugin`) for MySQL, Kafka, etc.
- **When to use**: Questions about connecting clients, importing data from other DBs, or message queues.
- **Documentation**: [Python API](./docs/api/python/python.md) | [Plugin Intro](./docs/plugins/plg_intro.md) | [MySQL Plugin](./docs/plugins/mysql/mysql.md)
