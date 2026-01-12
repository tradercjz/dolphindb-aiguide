# DolphinDB Streaming

> **Note**: This guide provides streaming concepts and engine summaries with links to detailed documentation.

## 1. Overview

DolphinDB's streaming framework provides real-time data processing capabilities with:
- **Pub/Sub Model**: Publish-subscribe architecture
- **Rich Operators**: Built-in streaming engines for various scenarios  
- **Database Integration**: Seamless integration with DolphinDB databases
- **High Availability**: Raft-based HA support
- **Stream-Batch Unification**: Unified SQL for both streaming and batch

**Documentation**: [Streaming Introduction](./docs/stream/str_intro.md)

**Key Applications**:
- Financial: Real-time factor calculation, risk monitoring, algorithmic trading
- IoT: Sensor data processing, anomaly detection, real-time dashboards

## 2. Core Concepts

### 2.1 Stream Table
A special table type that receives continuous data streams.

**Documentation**: [Stream Tables](./docs/stream/str_intro.md)

**Create Stream Table**:
```dolphindb
share streamTable(1000:0, `time`sym`price`qty, [TIMESTAMP, SYMBOL, DOUBLE, INT]) as trades
```

**HA Stream Table**: [haStreamTable](./docs/funcs/h/haStreamTable.md)
```dolphindb
haStreamTable(1000:0, `time`sym`price`qty, [TIMESTAMP, SYMBOL, DOUBLE, INT], `trades, 100000)
```

### 2.2 Subscription
Subscribe to stream tables to receive real-time updates.

**Function**: [subscribeTable](./docs/funcs/s/subscribeTable.md)

**Basic Subscription**:
```dolphindb
def handler(msg) {
    // Process incoming data
    print(msg)
}

subscribeTable(tableName="trades", 
               actionName="myHandler", 
               offset=-1,  // Start from latest
               handler=handler,
               msgAsTable=true)
```

**Unsubscribe**:
```dolphindb
unsubscribeTable(tableName="trades", actionName="myHandler")
```

### 2.3 Publishing
Write data to stream tables.

```dolphindb
// Direct insert
insert into trades values(now(), `AAPL, 150.5, 100)

// Batch append
data = table(...)
trades.append!(data)
```

## 3. Streaming Engines

### 3.1 TimeSeries Engine
**Purpose**: Window-based aggregation for time-series data.

**Documentation**: [TimeSeries Engine](./docs/stream/time_series_engine.md)

**Create Engine**: [createTimeSeriesEngine](./docs/funcs/c/createTimeSeriesEngine.md)
```dolphindb
tsEngine = createTimeSeriesEngine(
    name="tsAggr",
    windowSize=60000,  // 60 seconds in milliseconds
    step=30000,        // 30 seconds
    metrics=<[sum(qty) as totalQty, avg(price) as avgPrice]>,
    dummyTable=trades,
    outputTable=outputTable,
    timeColumn=`time,
    useSystemTime=false,
    keyColumn=`sym,
    garbageSize=2000
)
```

**Parameters**:
- `windowSize`: Window duration (milliseconds or rows)
- `step`: Slide interval
- `metrics`: Aggregation expressions
- `timeColumn`: Time column for windowing
- `keyColumn`: Grouping column (optional)
- `useSystemTime`: Use system time vs. event time

**Subscribe to Input**:
```dolphindb
subscribeTable(tableName="trades", actionName="tsAggr", offset=0, 
               handler=append!{tsEngine}, msgAsTable=true)
```

**Use Cases**:
- OHLC bar generation
- Moving window aggregations
- Downsampling IoT data

### 3.2 Reactive State Engine
**Purpose**: Event-driven stateful computation, optimized for high-frequency factor calculation.

**Documentation**: [Reactive State Engine](./docs/stream/reactive_state_engine.md)

**Create Engine**: [createReactiveStateEngine](./docs/funcs/c/createReactiveStateEngine.md)
```dolphindb
@state
def myFactor(price) {
    ema20 = ema(price, 20)
    ema40 = ema(price, 40)
    return ema20 - ema40
}

rsEngine = createReactiveStateEngine(
    name="factorCalc",
    metrics=<myFactor(price) as factor>,
    dummyTable=trades,
    outputTable=outputTable,
    keyColumn=`sym
)
```

**State Functions**:
Functions decorated with `@state` maintain internal state across calls.

**Built-in State Functions**:
- `ema`: Exponential moving average
- `cumsum`, `cumavg`, `cummax`, `cummin`
- `msum`, `mavg`, `mmax`, `mmin`
- `beta`, `corr`, `covar`

**Snapshot Mechanism**:
```dolphindog
createReactiveStateEngine(..., snapshotDir="/path/to/snapshots", snapshotIntervalInMsgCount=10000)
```

**Use Cases**:
- Real-time factor calculation
- Event-driven indicators
- Stateful transformations

### 3.3 CrossSectional Engine
**Purpose**: Cross-sectional analysis of snapshot data.

**Documentation**: [CrossSectional Engine](./docs/stream/cross_sectional_engine.md)

**Create Engine**: [createCrossSectionalEngine](./docs/funcs/c/createCrossSectionalEngine.md)
```dolphindb
csEngine = createCrossSectionalEngine(
    name="crossSectional",
    metrics=<[max(qty) as maxQty, sum(price*qty) as totalValue]>,
    dummyTable=trades,
    outputTable=outputTable,
    keyColumn=`sym,
    triggeringPattern=`perRow,  // or `perBatch, `keyCount, `interval
    useSystemTime=false,
    timeColumn=`time
)
```

**Triggering Patterns**:
- `perRow`: Trigger on every row
- `perBatch`: Trigger once per batch
- `keyCount`: Trigger when N unique keys received
- `interval`: Trigger at time intervals

**Use Cases**:
- Market index calculation
- Real-time rankings
- Snapshot retention

### 3.4 Daily TimeSeries Engine
**Purpose**: Time-series aggregation with session-based windowing.

**Create Engine**:
```dolphindb
dtsEngine = createDailyTimeSeriesEngine(
    name="dailyAggr",
    windowSize=300,  // 5 minutes
    step=60,         // 1 minute
    metrics=<[first(price) as open, max(price) as high, 
              min(price) as low, last(price) as close]>,
    dummyTable=trades,
    outputTable=outputTable,
    timeColumn=`time,
    keyColumn=`sym,
    sessionBegin=09:30:00.000,
    sessionEnd=15:00:00.000
)
```

**Session Parameters**:
- `sessionBegin`: Trading session start time
- `sessionEnd`: Trading session end time
- Automatically handles session boundaries

**Use Cases**:
- Intraday bar generation with session boundaries
- Trading hours-aware aggregation

### 3.5 Session Window Engine
**Purpose**: Session-based windowing for activity detection.

**Documentation**: [Session Window Engine](./docs/stream/session_window_engine.md)

**Create Engine**: [createSessionWindowEngine](./docs/funcs/c/createSessionWindowEngine.md)

**Concept**: A session window represents an activity period (data generation phase), with inactive periods (no data) before and after.

```dolphindb
swEngine = createSessionWindowEngine(
    name="sessionAggr",
    sessionGap=5,  // 5ms gap defines session end
    metrics=<sum(volume) as totalVolume>,
    dummyTable=trades,
    outputTable=outputTable,
    timeColumn=`time,
    keyColumn=`sym,
    useSessionStartTime=true,
    forceTriggerTime=1000  // Force trigger after 1000ms
)
```

**Parameters**:
- `sessionGap`: Time gap that triggers session end
- `useSessionStartTime`: Use session start or end time in output
- `forceTriggerTime`: Force trigger all groups after specified time

**Use Cases**:
- IoT device activity detection
- User session analysis
- Event clustering by time proximity

### 3.6 Anomaly Detection Engine
**Purpose**: Real-time anomaly detection with custom rules.

**Documentation**: [Anomaly Detection Engine](./docs/stream/anomaly_detection_engine.md)

**Create Engine**: [createAnomalyDetectionEngine](./docs/funcs/c/createAnomalyDetectionEngine.md)

**Anomaly Metrics Types**:
1. **Column vs Constant**: `qty < 4`, `isNull(qty) == false`
2. **Aggregation vs Constant**: `avg(qty) > 10`, `max(qty) < 100`
3. **Aggregation vs Column**: `avg(qty) > qty`, `med(qty) < price`

```dolphindb
adEngine = createAnomalyDetectionEngine(
    name="tempAnomaly",
    metrics=<[temp > 65, temp > percentile(temp, 75)]>,
    dummyTable=sensor,
    outputTable=anomalies,
    timeColumn=`time,
    windowSize=6,
    step=3
)
```

**Output Columns**:
- Original data columns
- `anomalyType`: Index of triggered metric
- `anomalyString`: Description of anomaly condition

**Use Cases**:
- IoT sensor monitoring (temperature, pressure, voltage)
- Financial risk control (order filtering, volume alerts)
- Real-time data quality checks

### 3.7 Window Join Engine
**Purpose**: Join left and right streams with time-based windows.

**Documentation**: [Window Join Engine](./docs/stream/window_join_engine.md)

**Create Engine**: [createWindowJoinEngine](./docs/funcs/c/createWindowJoinEngine.md)

**Concept**: For each left table record, join with right table records within a time window defined by the left record's timestamp.

```dolphindb
wjEngine = createWindowJoinEngine(
    name="windowJoin",
    leftTable=snapshot,
    rightTable=trades,
    outputTable=output,
    window=-2:2,  // 2 units before to 2 units after
    metrics=<[price, sum(qty) as totalQty, avg(price) as avgPrice]>,
    matchingColumn=`sym,
    timeColumn=`time,
    useSystemTime=false
)
```

**Window Types**:
- **Regular Window**: `window=-1:2` (1 before, 2 after)
- **Special Window**: `window=0:0` (between consecutive left records)

**Subscription**:
```dolphindb
subscribeTable(tableName="snapshot", actionName="joinLeft", 
               handler=getLeftStream(wjEngine), msgAsTable=true)
subscribeTable(tableName="trades", actionName="joinRight",
               handler=getRightStream(wjEngine), msgAsTable=true)
```

**Use Cases**:
- Merge snapshot and tick data
- Calculate metrics over time windows
- Event correlation analysis

### 3.8 Equi Join Engine
**Purpose**: Equal-value join on matching and time columns.

**Documentation**: [Equi Join Engine](./docs/stream/equi_join_engine.md)

**Create Engine**: [createEquiJoinEngine](./docs/funcs/c/createEquiJoinEngine.md)

**Concept**: Join left and right tables when both matching column and time column are equal. Designed for data with unique (matchingColumn, timeColumn) keys.

```dolphindb
ejEngine = createEquiJoinEngine(
    name="equiJoin",
    leftTable=tradesMin,
    rightTable=snapshotMin,
    outputTable=output,
    metrics=<[avgBid1Amt, buyTradeQty, sellTradeQty]>,
    matchingColumn=`sym,
    timeColumn=`updateTime
)
```

**Behavior**:
- Outputs when both left and right records match
- Internal cache with expiration
- Symmetric: left/right order doesn't affect results

**Use Cases**:
- Join minute-level indicators from different sources
- Combine real-time metrics with same timestamp
- Merge aligned time-series data

### 3.9 Lookup Join Engine
**Purpose**: Left join with dimension tables or reference data.

**Documentation**: [Lookup Join Engine](./docs/stream/lookup_join_engine.md)

**Create Engine**: [createLookupJoinEngine](./docs/funcs/c/createLookupJoinEngine.md)

**Concept**: For each left table record, immediately join with current right table state. Right table can be a stream or a dataset.

```dolphindb
ljEngine = createLookupJoinEngine(
    name="lookupJoin",
    leftTable=snapshot,
    rightTable=historicalData,  // Can be table or stream
    outputTable=output,
    metrics=<[time, open, high, low, close, preWeight, preClose]>,
    matchingColumn=`sym,
    checkTimes=10s  // Refresh right table every 10s
)
```

**Right Table Types**:
- **Stream**: Updated by incoming data
- **Dataset**: Refreshed at `checkTimes` intervals

**Join Modes**:
- **Left Join** (default): Always output, null fill if no match
- **Inner Join**: Only output when match found

**Use Cases**:
- Join real-time data with historical indicators
- Enrich streams with dimension data
- Add reference data to events

### 3.10 Asof Join Engine
**Purpose**: Real-time asof joins between two streams.

**Documentation**: [Asof Join](./docs/progr/sql/asofjoin.md)

**Create Engine**: [createAsofJoinEngine](./docs/funcs/c/createAsofJoinEngine.md)
```dolphindb
ajEngine = createAsofJoinEngine(
    name="asofJoin",
    leftTable=trades,
    rightTable=quotes,
    outputTable=outputTable,
    metrics=<[trades.price as tradePrice, quotes.bid as quoteBid]>,
    matchingColumn=`sym,
    timeColumn=`time
)
```

**Subscribe Both Streams**:
```dolphindb
subscribeTable(tableName="trades", actionName="ajLeft", handler=getLeftStream(ajEngine))
subscribeTable(tableName="quotes", actionName="ajRight", handler=getRightStream(ajEngine))
```

### 3.6 Window Join Engine
**Purpose**: Join with time window for aggregations.

**Create Engine**:
```dolphindb
wjEngine = createWindowJoinEngine(
    name="windowJoin",
    leftTable=trades,
    rightTable=quotes,
    outputTable=outputTable,
    window=-5000:0,  // 5 seconds before
    metrics=<[avg(bid) as avgBid, max(ask) as maxAsk]>,
    matchingColumn=`sym,
    timeColumn=`time
)
```

### 3.7 Session Window Engine
**Purpose**: Session-based windowing (gap-based).

**Create Engine**:
```dolphindb
swEngine = createSessionWindowEngine(
    name="sessionWindow",
    sessionGap=300000,  // 5 minutes gap
    metrics=<[count(*) as cnt, sum(qty) as totalQty]>,
    dummyTable=trades,
    outputTable=outputTable,
    timeColumn=`time,
    keyColumn=`sym
)
```

**Behavior**:
- New session starts after `sessionGap` milliseconds of inactivity
- Outputs when session closes

### 3.8 Anomaly Detection Engine
**Purpose**: Real-time anomaly detection using statistical methods.

**Create Engine**:
```dolphindb
adEngine = createAnomalyDetectionEngine(
    name="anomalyDetect",
    metrics=<price>,
    dummyTable=trades,
    outputTable=outputTable,
    timeColumn=`time,
    keyColumn=`sym,
    windowSize=100,
    step=1,
    algorithm="ESD",  // or "MAD", "PERCENTILE"
    alpha=0.05
)
```

**Algorithms**:
- `ESD`: Extreme Studentized Deviate
- `MAD`: Median Absolute Deviation
- `PERCENTILE`: Percentile-based

## 4. Complex Event Processing (CEP)

**Documentation**: [CEP Overview](./docs/stream/cep.md) | [CEP Basic Concepts](./docs/stream/cep_basic_concept.md)

DolphinDB CEP enables pattern matching and complex event detection in real-time streams.

### 4.1 Core Concepts

**Event**: A class describing object state changes with attributes.
```dolphindb
class StockQuote{
    sym::STRING
    bidPrice::DOUBLE
    askPrice::DOUBLE
    volume::INT
}
```

**Monitor**: A class that detects specified events or event patterns.
```dolphindb
class PriceMonitor{
    // Event listeners
    // Callback functions
    // onload method
}
```

**Event Listener**: Monitors event streams and triggers on pattern matches.

**Event Matcher**: Analyzes streams to identify predefined patterns.

### 4.2 Event Definition

**Documentation**: [Defining Events](./docs/stream/cep_events_defining.md)

```dolphindb
// Define event class
class TradeEvent{
    timestamp::TIMESTAMP
    symbol::SYMBOL
    price::DOUBLE
    quantity::INT
    
    // Constructor
    def TradeEvent(ts, sym, p, q){
        timestamp = ts
        symbol = sym
        price = p
        quantity = q
    }
}
```

### 4.3 Monitor Definition

**Documentation**: [Defining Monitors](./docs/stream/cep_monitor_defining.md)

```dolphindb
class VolumeMonitor{
    totalVolume = 0
    
    // Event listener
    @EventListener
    def onTrade(event::TradeEvent){
        totalVolume += event.quantity
        if(totalVolume > 1000000){
            alert("High volume detected for " + event.symbol)
        }
    }
    
    // Initialization
    def onload(){
        // Start monitoring
        subscribeTable(..., handler=onTrade)
    }
}
```

### 4.4 Pattern Matching

CEP supports complex event patterns:
- **Sequence**: Event A followed by Event B
- **Conjunction**: Event A and Event B occur
- **Disjunction**: Event A or Event B occurs
- **Negation**: Event A occurs without Event B
- **Time constraints**: Within specified time window

**Example**:
```dolphindb
// Detect: Price spike followed by high volume within 5 minutes
class SpikeAndVolumeMonitor{
    @EventListener
    def detectPattern(){
        // Pattern: PriceSpike -> HighVolume within 5min
        if(priceIncrease > 0.05 && 
           volumeIncrease > 2.0 && 
           timeDiff < 5min){
            triggerAlert()
        }
    }
}
```

### 4.5 CEP Engine

**Documentation**: [CEP Engine](./docs/stream/cep_engine.md)

```dolphindb
cepEngine = createCEPEngine(
    name="patternDetection",
    monitors=[VolumeMonitor(), SpikeAndVolumeMonitor()],
    eventSchema=TradeEvent,
    outputTable=alerts
)
```

**Use Cases**:
- Algorithmic trading signals
- Fraud detection
- System monitoring
- IoT event correlation

---

## 5. Stateful and Stateless Operators

### 5.1 Stateful Operators

**Documentation**: [Stateful Operators](./docs/stream/stateful_operators.md)

**Concept**: Operators that maintain internal state across calls. Output depends on both current input and historical state.

**Built-in Stateful Operators**:

**Cumulative Functions** (cum-series):
- [cumavg](./docs/funcs/c/cumavg.md), [cumsum](./docs/funcs/c/cumsum.md), [cumprod](./docs/funcs/c/cumprod.md), [cumcount](./docs/funcs/c/cumcount.md)
- [cummin](./docs/funcs/c/cummin.md), [cummax](./docs/funcs/c/cummax.md), [cumvar](./docs/funcs/c/cumvar.md), [cumstd](./docs/funcs/c/cumstd.md)
- [cumcorr](./docs/funcs/c/cumcorr.md), [cumcovar](./docs/funcs/c/cumcovar.md), [cumbeta](./docs/funcs/c/cumbeta.md)

**Moving Window Functions** (m-series):
- [mavg](./docs/funcs/m/mavg.md), [msum](./docs/funcs/m/msum.md), [mcount](./docs/funcs/m/mcount.md), [mprod](./docs/funcs/m/mprod.md)
- [mmin](./docs/funcs/m/mmin.md), [mmax](./docs/funcs/m/mmax.md), [mvar](./docs/funcs/m/mvar.md), [mstd](./docs/funcs/m/mstd.md)
- [mcorr](./docs/funcs/m/mcorr.md), [mcovar](./docs/funcs/m/mcovar.md), [mbeta](./docs/funcs/m/mbeta.md)

**Time-based Moving Window** (tm-series):
- [tmavg](./docs/funcs/t/tmavg.md), [tmsum](./docs/funcs/t/tmsum.md), [tmcount](./docs/funcs/t/tmcount.md)
- [tmmin](./docs/funcs/t/tmmin.md), [tmmax](./docs/funcs/t/tmmax.md), [tmstd](./docs/funcs/t/tmstd.md)
- [tmcorr](./docs/funcs/t/tmcorr.md), [tmcovar](./docs/funcs/t/tmcovar.md)

**Sequence Functions**:
- [deltas](./docs/funcs/d/deltas.md), [ratios](./docs/funcs/r/ratios.md), [ffill](./docs/funcs/f/ffill.md)
- [move](./docs/funcs/m/move.md), [prev](./docs/funcs/p/prev.md), [iterate](./docs/funcs/i/iterate.md)
- [ewmMean](./docs/funcs/e/ewmMean.md), [ewmVar](./docs/funcs/e/ewmVar.md), [ewmCorr](./docs/funcs/e/ewmCorr.md)

**Technical Indicators**:
- [ema](./docs/funcs/e/ema.md), [sma](./docs/funcs/s/sma.md), [wma](./docs/funcs/w/wma.md)
- [dema](./docs/funcs/d/dema.md), [tema](./docs/funcs/t/tema.md), [trima](./docs/funcs/t/trima.md)

### 5.2 Custom Stateful Operators

**Define with @state decorator**:
```dolphindb
@state
def priceChange(lastPrice){
    return lastPrice \ prev(lastPrice) - 1
}

@state
def volatility(price, window){
    return mstd(price, window)
}
```

**Rules**:
1. Must use `@state` decorator
2. Can only contain assignment and return statements
3. Supports if-else (conditions must be scalar)
4. Supports for loops (non-nested, max 100 iterations)
5. Cannot nest stateful functions in stateless functions

**Example**:
```dolphindb
@state
def momentum(price, shortWindow, longWindow){
    shortMA = mavg(price, shortWindow)
    longMA = mavg(price, longWindow)
    return shortMA - longMA
}
```

### 5.3 Stateless Operators

**Documentation**: [Stateless Operators](./docs/stream/stateless_operators.md)

**Concept**: Operators whose output depends only on current input, no state maintained.

**Examples**:
- Arithmetic: `+`, `-`, `*`, `/`, `%`
- Comparison: `>`, `<`, `>=`, `<=`, `==`, `!=`
- Logical: `and`, `or`, `not`
- Math functions: `abs`, `sqrt`, `log`, `exp`
- String functions: `upper`, `lower`, `strlen`

**Use in Streaming**:
```dolphindb
rsEngine = createReactiveStateEngine(
    name="calc",
    metrics=<[
        price * qty as notional,  // Stateless
        abs(price - prevPrice) as priceChange,  // Stateless
        mavg(price, 20) as ma20  // Stateful
    ]>,
    dummyTable=trades,
    outputTable=output,
    keyColumn=`sym
)
```

---

## 6. Subscription Patterns

### 4.1 Overview
CEP focuses on detecting patterns and relationships in event streams.

**Documentation**: [CEP Guide](./docs/stream/cep.md)

**Differences from Standard Engines**:
- Pattern matching capabilities
- Temporal relationships
- Complex event composition

### 4.2 Rule Engine
**Purpose**: Pattern-based event detection.

**Create Engine**: [createRuleEngine](./docs/funcs/c/createRuleEngine.md)

**Create Engine**:
```dolphindb
rules = dict(STRING, ANY)
rules["rule1"] = <price > 100 and qty > 1000>
rules["rule2"] = <price < prev(price) * 0.95>

ruleEngine = createRuleEngine(
    name="ruleEngine",
    rules=rules,
    dummyTable=trades,
    outputTable=outputTable,
    keyColumn=`sym
)
```

**Dynamic Rule Management**:
```dolphindb
// Get current rules
getRules("ruleEngine")

// Add metrics dynamically
addMetrics("ruleEngine", <newRule>, "rule3")
```

## 5. Streaming SQL

### 5.1 Overview
Execute SQL queries on streaming data with incremental computation.

**Documentation**: [Streaming SQL](./docs/stream/streaming_sql.md)

**Architecture**:
1. Declare stream tables as SQL inputs
2. Register SQL query
3. Subscribe to query results
4. Incremental updates pushed to subscribers

### 5.2 Declare Streaming SQL Table
**Function**: [declareStreamingSQLTable](./docs/funcs/d/declareStreamingSQLTable.md)
```dolphindb
declareStreamingSQLTable(leftTable)
declareStreamingSQLTable(rightTable)
```

### 5.3 Register Streaming SQL
```dolphindb
queryId = registerStreamingSQL(
    "select id, leftTable.value + rightTable.value as total
     from leftTable left join rightTable 
     on leftTable.id = rightTable.id"
)
```

**Supported Clauses**:
- SELECT, WHERE, JOIN
- GROUP BY, ORDER BY
- Aggregate functions

**Limitations**:
- No window functions in current version
- Limited subquery support

### 5.4 Subscribe to Results
```dolphindb
resultTable = subscribeStreamingSQL(, queryId)
```

**Result Table**:
- Shared table receiving incremental updates
- Real-time materialized view

### 5.5 Unsubscribe
```dolphindb
unsubscribeStreamingSQL(queryId)
revokeStreamingSQL(queryId)
```

## 6. Engine Management

### 6.1 Get Engine
```dolphindb
engine = getStreamEngine("engineName")
```

### 6.2 Get Engine Statistics
```dolphindb
getStreamEngineStat("engineName")
```

**Returns**:
- Input message count
- Output message count
- Processing time
- Memory usage

### 6.3 Drop Engine
```dolphindb
dropStreamEngine("engineName")
```

### 6.4 List Engines
```dolphindb
getStreamEngineList()
```

## 7. High Availability

### 7.1 HA Configuration
```
streamingHAMode=raft  // In config file
streamingRaftGroups=group1:node1:port1:node2:port2,group2:...
```

### 7.2 HA Stream Table
```dolphindb
haStreamTable(capacity, colNames, colTypes, tableName, cacheSize)
```

**Features**:
- Automatic failover
- Data replication
- Leader election

### 7.3 Monitoring
```dolphindb
getStreamingLeader()
getStreamingRaftGroups()
getStreamingStat()
```

## 8. Performance Optimization

### 8.1 Batch Processing
- Use `msgAsTable=true` in subscriptions
- Process batches instead of individual messages
- Reduces function call overhead

### 8.2 Parallel Processing
```dolphindb
// Reactive State Engine with parallelism
createReactiveStateEngine(..., parallelLevel=4)
```

### 8.3 Memory Management
- Set appropriate `garbageSize` for engines
- Monitor memory usage with `getStreamEngineStat()`
- Use snapshots for stateful engines

### 8.4 Filtering
```dolphindog
// Filter at subscription level
subscribeTable(..., filter=<sym in [`AAPL`MSFT`GOOGL]>)
```

## 9. Common Patterns

### 9.1 Real-Time OHLC Bars
```dolphindb
tsEngine = createTimeSeriesEngine(
    name="ohlc",
    windowSize=60000,  // 1 minute
    step=60000,
    metrics=<[first(price) as open, max(price) as high, 
              min(price) as low, last(price) as close, 
              sum(qty) as volume]>,
    dummyTable=trades,
    outputTable=bars,
    timeColumn=`time,
    keyColumn=`sym
)
```

### 9.2 Real-Time Factor Calculation
```dolphindb
@state
def momentum(price) {
    return price / mavg(price, 20) - 1
}

@state
def volatility(price) {
    return mstd(price, 20)
}

rsEngine = createReactiveStateEngine(
    name="factors",
    metrics=<[momentum(price) as mom, volatility(price) as vol]>,
    dummyTable=quotes,
    outputTable=factors,
    keyColumn=`sym
)
```

### 9.3 Market Snapshot
```dolphindb
csEngine = createCrossSectionalEngine(
    name="snapshot",
    metrics=<[last(price) as lastPrice, sum(qty) as totalQty]>,
    dummyTable=trades,
    outputTable=snapshot,
    keyColumn=`sym,
    triggeringPattern=`interval,
    triggeringInterval=1000  // Every second
)
```

### 9.4 Anomaly Alert
```dolphindb
adEngine = createAnomalyDetectionEngine(
    name="priceAnomaly",
    metrics=<price>,
    dummyTable=trades,
    outputTable=alerts,
    keyColumn=`sym,
    windowSize=100,
    algorithm="ESD",
    alpha=0.01
)

// Subscribe to alerts
subscribeTable(tableName="alerts", actionName="alertHandler", 
               handler=def(msg){
                   // Send alert notification
                   print("Anomaly detected: " + msg)
               })
```

## 10. Best Practices

### 10.1 Design
- Choose appropriate engine for use case
- Use `keyColumn` for grouped processing
- Set reasonable window sizes
- Consider memory constraints

### 10.2 Development
- Test with sample data first
- Monitor engine statistics
- Use snapshots for stateful engines
- Handle backpressure appropriately

### 10.3 Production
- Enable HA for critical streams
- Monitor system resources
- Set up alerting
- Regular snapshot backups
- Load testing before deployment

### 10.4 Debugging
- Check engine statistics
- Verify subscription offsets
- Monitor output tables
- Use logging for handlers
- Test handlers independently
