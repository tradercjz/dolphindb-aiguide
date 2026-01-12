# DolphinDB Functions Reference

> **Complete function reference organized by category**. Each category links to a detailed file with all functions.

## Quick Navigation

### [1. Math & Statistics](./functions_math_stats.md)
**400+ functions** for mathematical operations, statistical analysis, and data processing.

**Categories**:
- Basic Math (abs, sqrt, pow, trigonometric)
- Linear Algebra (matrix operations, decomposition)
- Statistics (avg, sum, std, correlation, percentile)
- Moving Window (mavg, msum, mcorr - m-series)
- Cumulative (cumsum, cumavg, cumprod)
- Time-based (tmavg, tmsum - tm-series)
- Row Operations (rowAvg, rowSum, rowCorr)
- Distribution & Hypothesis Testing (normal, t-test, chi-square)

**Common Functions**: [avg](./docs/funcs/a/avg.md), [sum](./docs/funcs/s/sum.md), [std](./docs/funcs/s/std.md), [corr](./docs/funcs/c/corr.md), [mavg](./docs/funcs/m/mavg.md), [cumsum](./docs/funcs/c/cumsum.md)

---

### [2. Financial Analysis](./functions_financial.md)
**80+ functions** for financial calculations and analysis.

**Categories**:
- Technical Indicators (ema, sma, wma, dema, tema, kama)
- Financial Analysis (VaR, maxDrawdown, trueRange, ARIMA)
- FICC (bonds, options, swaps, yield curves)
- Time Value of Money

**Common Functions**: [ema](./docs/funcs/e/ema.md), [sma](./docs/funcs/s/sma.md), [maxDrawdown](./docs/funcs/m/maxdrawdown.md), [bondPricer](./docs/funcs/b/bondPricer.md)

---

### [3. String & Temporal](./functions_string_temporal.md)
**120+ functions** for string manipulation and time processing.

**Categories**:
- String Operations (concat, split, substr, regex)
- String Formatting (upper, lower, trim, pad)
- Temporal Extraction (year, month, day, hour)
- Temporal Conversion (date, timestamp, temporalParse)
- Business Calendar (businessDay, addMarketHoliday)
- Temporal Arithmetic (temporalAdd, temporalDiff)

**Common Functions**: [concat](./docs/funcs/c/concat.md), [split](./docs/funcs/s/split.md), [year](./docs/funcs/y/year.md), [month](./docs/funcs/m/month.md), [temporalParse](./docs/funcs/t/temporalParse.md)

---

### [4. Data Operations](./functions_data.md)
**300+ functions** for data manipulation and transformation.

**Categories**:
- Type Conversion (cast, int, double, string, date)
- Data Generation (seq, take, til, eye, panel)
- Sorting & Ranking (sort, isort, rank, denseRank)
- Null Handling (nullFill, ffill, bfill, hasNull, isNull)
- Filtering & Searching (find, at, slice, conditionalFilter)
- Merging & Joining (join, merge, union, align)
- Reshaping (reshape, flatten, regroup, transpose)
- Grouping (bucket, bar, segment, groups)

**Common Functions**: [sort](./docs/funcs/s/sort.md), [rank](./docs/funcs/r/rank.md), [nullFill](./docs/funcs/n/nullFill.md), [ffill](./docs/funcs/f/ffill.md)

---

### [5. Table & Database](./functions_table_db.md)
**200+ functions** for database and table operations.

**Categories**:
- Database Operations (database, dropDatabase, existsDatabase)
- Table Creation (createPartitionedTable, createTable, table)
- Table Operations (loadTable, tableInsert, tableUpsert, update!, upsert!)
- Partition Management (addValuePartitions, addRangePartitions, dropPartition)
- Backup & Restore (backupDB, backupTable, restore, migrate)
- Cluster Operations (addNode, removeNode, rebalanceChunks)
- Metadata (schema, columnNames, getTables, getChunksMeta)

**Common Functions**: [database](./docs/funcs/d/database.md), [loadTable](./docs/funcs/l/loadTable.md), [createPartitionedTable](./docs/funcs/c/createPartitionedTable.md), [tableInsert](./docs/funcs/t/tableInsert.md)

---

### [6. Streaming](./functions_streaming.md)
**80+ functions** for real-time stream processing.

**Categories**:
- Stream Tables (streamTable, haStreamTable, keyedStreamTable)
- Subscription (subscribeTable, unsubscribeTable)
- Streaming Engines (createTimeSeriesEngine, createReactiveStateEngine, createCrossSectionalEngine)
- Engine Management (getStreamEngine, dropStreamEngine, getStreamEngineStat)
- Streaming SQL (declareStreamingSQLTable, registerStreamingSQL)

**Common Functions**: [subscribeTable](./docs/funcs/s/subscribeTable.md), [createTimeSeriesEngine](./docs/funcs/c/createTimeSeriesEngine.md), [createReactiveStateEngine](./docs/funcs/c/createReactiveStateEngine.md)

---

### [7. Machine Learning](./functions_ml.md)
**60+ functions** for machine learning and modeling.

**Categories**:
- Regression (ols, ridge, lasso, elasticNet, glm)
- Classification (logisticRegression, randomForestClassifier, adaBoost, knn, gaussianNB)
- Clustering (kmeans, gmm)
- Time Series (arima, varma, garch)
- Model Utilities (predict, residual, polyFit)

**Common Functions**: [ols](./docs/funcs/o/ols.md), [ridge](./docs/funcs/r/ridge.md), [lasso](./docs/funcs/l/lasso.md), [kmeans](./docs/funcs/k/kmeans.md)

---

### [8. System Management](./functions_system.md)
**150+ functions** for system administration and monitoring.

**Categories**:
- Job Management (submitJob, getJobStatus, cancelJob, scheduleJob)
- Performance Monitoring (getPerf, getClusterPerf, getMemoryStat)
- Plugin Management (loadPlugin, installPlugin, listRemotePlugins)
- User & Permissions (login, createUser, grant, revoke)
- Configuration (getConfigure, setMaxConnections, setMemLimitOfQueryResult)

**Common Functions**: [submitJob](./docs/funcs/s/submitJob.md), [getPerf](./docs/funcs/g/getPerf.md), [loadPlugin](./docs/funcs/l/loadPlugin.md), [login](./docs/funcs/l/login.md)

---

### [9. Other Functions](./functions_other.md)
**200+ functions** for SQL, high-order functions, file system, and more.

**Categories**:
- SQL Keywords (select, where, group by, context by, pivot by, joins)
- High-Order Functions (each, loop, reduce, cross, accumulate)
- Meta-Programming (eval, expr, makeCall, sql)
- File System (file, mkdir, readLines, writeLines)
- Environment (getEnv, mem, sleep, shell)
- MCP (Model Context Protocol functions)

**Common Functions**: [select](./docs/progr/sql/Select.md), [context by](./docs/progr/sql/contextBy.md), [each](./docs/funcs/ho_funcs/each.md), [loop](./docs/funcs/ho_funcs/loop.md)

---

## Complete Function List

For a complete alphabetical list of all functions, see:
- [Functions by Topics](./docs/funcs/funcs_by_topics.md) - Official categorized list
- [Function Directory](./docs/funcs) - All function documentation files

## Usage Tips

1. **Browse by Category**: Click a category above to see all functions in that area
2. **Quick Reference**: Common functions are linked directly in each category summary
3. **Detailed Documentation**: Each function link opens the complete documentation with syntax, parameters, and examples
4. **Search**: Use your editor's search to find specific functions across all category files
