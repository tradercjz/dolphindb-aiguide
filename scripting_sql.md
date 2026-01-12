# DolphinDB Scripting & SQL

> **Note**: This guide provides language basics and SQL summaries with links to detailed documentation.

## 1. Language Basics

### 1.1 Overview
**Documentation**: [Language Introduction](./docs/progr/lang_intro.md)

DolphinDB Script is a **case-sensitive** programming language that combines:
- SQL-like declarative syntax
- Functional programming paradigms
- Object-oriented programming (OOP)
- Vectorized operations

**Key Characteristics**:
- All identifiers (variables, functions, classes) are case-sensitive
- All keywords are case-sensitive
- Supports both imperative and declarative programming
- Built for high-performance data processing

### 1.2 Comments
```dolphindb
// Single-line comment

/* Multi-line
   comment */
```

## 2. Data Types

**Documentation**: [Data Types Guide](./docs/progr/data_types.md)

### 2.1 Scalar Types

| Type | Example | Size (Bytes) | Range/Notes |
|------|---------|--------------|-------------|
| **BOOL** | `true`, `1b` | 1 | true/false |
| **CHAR** | `'a'`, `97c` | 1 | -127 to 127 |
| **SHORT** | `122h` | 2 | -32,767 to 32,767 |
| **INT** | `22` | 4 | -2³¹+1 to 2³¹-1 |
| **LONG** | `22l` | 8 | -2⁶³+1 to 2⁶³-1 |
| **FLOAT** | `2.1f` | 4 | IEEE 754 |
| **DOUBLE** | `2.1` | 8 | IEEE 754 |
| **STRING** | `"hello"` | Variable | UTF-8 encoded |
| **SYMBOL** | `` `AAPL`` | Variable | Optimized for repeated values |
| **BLOB** | - | Variable | Binary data |
| **UUID** | `uuid("...")` | 16 | Unique identifier |

### 2.2 Temporal Types

| Type | Example | Storage | Precision |
|------|---------|---------|-----------|
| **DATE** | `2024.01.15` | INT (4) | Day |
| **MONTH** | `2024.01M` | INT (4) | Month |
| **TIME** | `13:30:10.008` | INT (4) | Millisecond |
| **MINUTE** | `13:30m` | INT (4) | Minute |
| **SECOND** | `13:30:10` | INT (4) | Second |
| **DATETIME** | `2024.01.15T13:30:10` | INT (4) | Second |
| **TIMESTAMP** | `2024.01.15T13:30:10.008` | LONG (8) | Millisecond |
| **NANOTIME** | `13:30:10.008007006` | LONG (8) | Nanosecond |
| **NANOTIMESTAMP** | `2024.01.15T13:30:10.008007006` | LONG (8) | Nanosecond |

**Temporal Parsing**:
```dolphindb
temporalParse("2024-01-15", "yyyy-MM-dd")  // → 2024.01.15
temporalFormat(2024.01.15, "yyyy/MM/dd")   // → "2024/01/15"
```

### 2.3 Data Forms

**Scalar**: Single value
```dolphindb
x = 10
```

**Vector**: 1D array
```dolphindb
v = 1 2 3 4 5
v = 1..10  // Range
```

**Matrix**: 2D array
```dolphindb
m = matrix(1..9, 3, 3)  // 3x3 matrix
```

**Table**: Columnar data structure
```dolphindb
t = table(1 2 3 as id, `A`B`C as sym)
```

**Dictionary**: Key-value pairs
```dolphindb
d = dict(`a`b`c, 1 2 3)
```

**Set**: Unique values
```dolphindb
s = set(1 2 3 2 1)  // → {1, 2, 3}
```

**Pair**: Two-element tuple
```dolphindb
p = 1:2
```

**Tuple**: Ordered collection
```dolphindb
t = [1, "hello", 2024.01.15]
```

## 3. Operators

### 3.1 Arithmetic
```dolphindb
+  -  *  /  %  (mod)
\  (integer division)
pow(x, y)  // x^y
```

### 3.2 Comparison
```dolphindb
==  !=  >  <  >=  <=
eq  ne  gt  lt  ge  le  // Function forms
```

### 3.3 Logical
```dolphindb
and  or  not
&  |  !  // Bitwise
```

### 3.4 Assignment
```dolphindb
x = 10        // Assignment
x := 10       // Define and assign
@x = 10       // Reference assignment
```

## 4. SQL Basics

**Documentation**: [SQL Introduction](./docs/progr/sql/sql_intro.md)

### 4.1 SELECT Statement
**Documentation**: [SELECT Clause](./docs/progr/sql/Select.md)
```dolphindb
select * from t

select sym, price, qty 
from t 
where price > 100
order by price desc
limit 10
```

### 4.2 Aggregation
```dolphindb
select avg(price), sum(qty), count(*) 
from t 
group by sym
```

### 4.3 Filtering
```dolphindb
// WHERE clause
select * from t where price > 100 and qty < 1000

// HAVING clause
select sym, avg(price) 
from t 
group by sym 
having avg(price) > 50
```

## 5. DolphinDB SQL Extensions

### 5.1 Context By
**Purpose**: Time-series grouped operations that return vectors (not aggregates).

**Documentation**: [Context By](./docs/progr/sql/contextBy.md)

**Difference from GROUP BY**:
- [group by](./docs/progr/sql/groupby.md): Returns aggregated scalars
- `context by`: Returns vectors for each group

**Syntax**:
```dolphindb
select <columns>, <functions> 
from <table> 
context by <grouping_columns>
```

**Examples**:
```dolphindb
// Cumulative sum within each symbol
select sym, time, price, cumsum(qty) as cumQty
from trades
context by sym

// Moving average with context
select sym, time, price, mavg(price, 5) as ma5
from trades
context by sym

// Multiple grouping columns
select sym, date, cumsum(qty)
from trades
context by sym, date

// With csort (context sort)
select sym, time, price
from trades
context by sym
csort time

// Top N per group with limit
select top 3 sym, time, price
from trades
context by sym
limit -3  // Bottom 3
```

**Use Cases**:
- Cumulative calculations per group
- Moving window functions per group
- Ranking within groups
- Time-series analysis per symbol

### 5.2 Pivot By
**Purpose**: Reshape data by pivoting columns into rows or vice versa.

**Documentation**: [Pivot By](./docs/progr/sql/pivotBy.md)

**Syntax**:
```dolphindb
// Return table
select <value_column> 
from <table> 
pivot by <row_dimensions>, <column_dimensions>

// Return matrix
exec <value_column> 
from <table> 
pivot by <row_dimensions>, <column_dimensions>
```

**Examples**:
```dolphindb
// Simple pivot
select price 
from quotes 
pivot by date, sym

// Multiple row dimensions
select volume 
from trades 
pivot by date, minute(time), sym

// With exec (returns matrix)
exec price 
from quotes 
pivot by date, sym

// Array vector result
select factorValue 
from factors 
pivot by date, sym, factorNum
```

**Performance Optimization**:
- Use with DFS tables for best performance
- Combine with specific aggregate functions
- Consider memory constraints for large pivots

### 5.3 Asof Join (aj)
**Purpose**: Join based on nearest time match (time-series join).

**Documentation**: [Asof Join](./docs/progr/sql/asofjoin.md)

**Syntax**:
```dolphindb
aj(leftTable, rightTable, `matchingColumns, `timeColumn)
```

**Example**:
```dolphindb
// Join trades with quotes at or before trade time
aj(trades, quotes, `sym, `time)

// Multiple matching columns
aj(trades, quotes, `sym`exchange, `time)
```

**Behavior**:
- Matches on exact keys (`sym`)
- For time column, finds latest right record ≤ left time
- If no match, fills with NULL

### 5.4 Window Join (wj)
**Purpose**: Join with time window for aggregations.

**Documentation**: [Window Join](./docs/progr/sql/windowjoin.md)

**Syntax**:
```dolphindb
wj(leftTable, rightTable, window, <aggregations>, `matchingColumns, `timeColumn)
```

**Example**:
```dolphindb
// 5-second window aggregation
wj(trades, quotes, -5000:0, 
   <avg(bid) as avgBid, max(ask) as maxAsk>, 
   `sym, `time)
```

### 5.5 Interval Join
**Purpose**: Join records within time intervals.

**Syntax**:
```dolphindb
select ... 
from t1, t2 
where <conditions> and interval(t1.time, t2.startTime, t2.endTime, "[]")
```

**Interval Types**:
- `"[]"`: Closed interval [start, end]
- `"()"`: Open interval (start, end)
- `"[)"`: Half-open [start, end)
- `"(]"`: Half-open (start, end]

### 5.6 Window Functions (Analytical Functions)

**Purpose**: Apply aggregate and ranking functions over specific windows (row sets) with OVER clause.

**Documentation**: [Analytical Functions](./docs/progr/sql/analyticFunction.md)

**Key Difference from GROUP BY**: 
- GROUP BY: Returns one result per group
- Window Functions: Returns one result per row within each group

#### OVER Clause Syntax

```dolphindb
<analytic_function> OVER (
    PARTITION BY <column>
    ORDER BY <column> ASC|DESC
    <window_frame>
) <alias>
```

**Components** (all optional):
- `PARTITION BY`: Divide data into groups
- `ORDER BY`: Specify row order within each group
- `<window_frame>`: Define window boundaries

#### Window Frame Definition

**ROWS-based** (by row number):
```dolphindb
ROWS BETWEEN <lower_bound> AND <upper_bound>
```

**RANGE-based** (by value):
```dolphindb
RANGE BETWEEN <lower_bound> AND <upper_bound>
```

**Boundary Options**:
- `UNBOUNDED PRECEDING`: All rows before current
- `n PRECEDING`: N rows/units before current
- `CURRENT ROW`: Current row only
- `n FOLLOWING`: N rows/units after current
- `UNBOUNDED FOLLOWING`: All rows after current

**Examples**:
```dolphindb
// Row-based window: 1 before to 2 after current row
ROWS BETWEEN 1 PRECEDING AND 2 FOLLOWING

// Range-based window: 200 units before to 100 units after
RANGE BETWEEN 200 PRECEDING AND 100 FOLLOWING

// Time-based window: 1 month before to 1 month after
RANGE BETWEEN 1M PRECEDING AND 1M FOLLOWING
```

**Default Window Frames**:
- With ORDER BY: `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`
- Without ORDER BY: `ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING`

#### Analytical Functions

**Aggregation Functions**:
- `sum`, `avg`, `count`, `min`, `max`, `std`, `var`
- `first`, `last`, `med`, `percentile`
- `corr`, `covar`, `beta`, `wavg`, `wsum`

### 4.6 HINT Keywords

**Purpose**: Provide direct guidance to query optimizer for execution strategy.

**Documentation**: [HINT Keywords](./docs/progr/sql/hint.md)

**Syntax**:
```dolphindb
select [HINT_KEYWORD] columns from table ...
```

**Available HINTs**:

| HINT | Purpose | Example |
|------|---------|--------|
| `HINT_LOCAL` | Query only local node data in cluster | `select [HINT_LOCAL] sum(*) from pt` |
| `HINT_HASH` | Use hash algorithm for GROUP BY | `select [HINT_HASH] count(*) from t group by sym` |
| `HINT_SORT` | Use sort algorithm for GROUP BY | `select [HINT_SORT] avg(price) from trades group by sym` |
| `HINT_VECTORIZED` | Use vectorized operations for GROUP BY | `select [HINT_VECTORIZED] sum(price) from trades group by sym` |
| `HINT_SNAPSHOT` | Query from snapshot engine | `select [HINT_SNAPSHOT] * from loadTable(db,tb)` |
| `HINT_KEEPORDER` | Maintain input order in CONTEXT BY output | `select [HINT_KEEPORDER] cumsum(vol) from t context by sym` |
| `HINT_SEQ` | Execute partition queries sequentially (save memory) | `select [HINT_SEQ] avg(vol) from t` |
| `HINT_NOMERGE` | Skip result merging, return partition handles | `select [HINT_NOMERGE] price from pt context by ticker` |
| `HINT_PRELOAD` | Preload data before WHERE filtering (TSDB only) | `select [HINT_PRELOAD] sum(price) from t where volume > 100000` |
| `HINT_EXPLAIN` | Print execution plan for performance tuning | `select [HINT_EXPLAIN] * from tb where id > 20` |

**Examples**:

**Force Hash Grouping**:
```dolphindb
// Use hash algorithm for large number of groups
select [HINT_HASH] sym, avg(price) as avgPrice
from trades
group by sym
```

**Sequential Execution**:
```dolphindb
// Reduce memory usage by sequential partition processing
select [HINT_SEQ] date, sum(volume) as totalVol
from largeTable
group by date
```

**Explain Query Plan**:
```dolphindb
// Debug query performance
select [HINT_EXPLAIN] sym, price, qty
from trades
where price > 100 and qty > 1000
```

**Keep Order in Context By**:
```dolphindb
// Maintain original order in cumulative calculations
select [HINT_KEEPORDER] sym, time, cumsum(qty) as cumQty
from trades
context by sym
```

---

## 5. SQL Extensions
- `skew`, `kurtosis`

**Ranking Functions**:
- `row_number()`: Unique row number (1, 2, 3, ...)
- `rank()`: Rank with gaps (1, 2, 2, 4, ...)
- `dense_rank()`: Rank without gaps (1, 2, 2, 3, ...)
- `percent_rank()`: Percentile rank [0, 1]
- `cume_dist()`: Cumulative distribution (0, 1]
- `ntile(n)`: Divide into n buckets

**Position Functions**:
- `lead(expr, offset, default)`: Value from row after current
- `lag(expr, offset, default)`: Value from row before current
- `first_value(expr)`: First value in window
- `last_value(expr)`: Last value in window
- `nth_value(expr, n)`: Nth value in window

#### Examples

**Running Total**:
```dolphindb
select sym, time, qty,
       sum(qty) over (partition by sym order by time) as cumQty
from trades
```

**Moving Average**:
```dolphindb
select sym, time, price,
       avg(price) over (
           partition by sym 
           order by time
           rows between 19 preceding and current row
       ) as ma20
from quotes
```

**Ranking**:
```dolphindb
select sym, volume,
       rank() over (order by volume desc) as volumeRank,
       dense_rank() over (order by volume desc) as denseRank
from trades
```

**Lead/Lag for Returns**:
```dolphindb
select sym, time, price,
       price / lag(price, 1) over (partition by sym order by time) - 1 as returns
from quotes
```

---

## 6. Database Operations

**Documentation**: [Database Operations](./docs/db_distr_comp/db_oper/create_db_tb.md)

### 6.1 Create Database

**Distributed Database**:
**SQL**: [CREATE DATABASE](./docs/progr/sql/create.md)
**Function**: [database](./docs/funcs/d/database.md)
```dolphindb
// SQL syntax
CREATE DATABASE "dfs://mydb"
PARTITIONED BY VALUE(2024.01.01..2024.12.31),
ENGINE="TSDB"

// Function syntax
db = database("dfs://mydb", 
              partitionType=VALUE, 
              partitionScheme=2024.01.01..2024.12.31,
              engine='TSDB')
```

**In-Memory Database**:
```dolphindb
mdb = database("", VALUE, 1..10)
```

### 6.2 Partition Types

**VALUE Partition**:
```dolphindb
database("dfs://db", VALUE, 2024.01.01..2024.12.31)
```

**RANGE Partition**:
```dolphindb
database("dfs://db", RANGE, [0, 100, 200, 300, 400])
```

**HASH Partition**:
```dolphindb
database("dfs://db", HASH, [SYMBOL, 10])  // 10 buckets
```

**LIST Partition**:
```dolphindb
database("dfs://db", LIST, [`AAPL`MSFT, `GOOGL`AMZN])
```

**COMPO (Composite) Partition**:
```dolphindb
db1 = database("", VALUE, 2024.01.01..2024.12.31)
db2 = database("", HASH, [SYMBOL, 25])
db = database("dfs://db", COMPO, [db1, db2])
```

**Partitioning Best Practices**:
- Each partition: 100MB - 1GB
- Balanced partition sizes
- Align with query patterns
- Consider data growth

### 6.3 Create Table

**Partitioned Table** (TSDB):
**SQL**: [CREATE TABLE](./docs/progr/sql/create.md)
**Function**: [createPartitionedTable](./docs/funcs/c/createPartitionedTable.md)
```dolphindb
// SQL syntax
CREATE TABLE "dfs://mydb"."pt"(
    date DATE,
    time TIME,
    sym SYMBOL,
    price DOUBLE,
    qty INT
)
PARTITIONED BY date,
sortColumns=`sym`time

// Function syntax
db = database("dfs://mydb")
schema = table(1:0, `date`time`sym`price`qty, 
               [DATE, TIME, SYMBOL, DOUBLE, INT])
pt = createPartitionedTable(db, schema, `pt, 
                             partitionColumns=`date,
                             sortColumns=`sym`time)
```

**Dimension Table**:
```dolphindb
// SQL syntax
CREATE TABLE "dfs://mydb"."dt"(
    sym SYMBOL,
    name STRING,
    sector STRING
)
sortColumns=`sym

// Function syntax
dt = createDimensionTable(db, schema, `dt, sortColumns=`sym)
```

**In-Memory Table**:
```dolphindb
// Empty table
t = table(1:0, `id`sym`price, [INT, SYMBOL, DOUBLE])

// With data
t = table(1 2 3 as id, `A`B`C as sym, 10.5 20.3 15.7 as price)
```

### 6.4 Insert Data

**Direct Insert**:
```dolphindb
insert into pt values(2024.01.15, 09:30:00.000, `AAPL, 150.5, 100)
```

**Batch Insert**:
```dolphindb
data = table(...)
pt.append!(data)
// or
tableInsert(pt, data)
```

**Upsert** (Update or Insert):
```dolphindb
upsert!(pt, data, keyColumns=`sym`time)
```

### 6.5 Update Data

**Documentation**: [UPDATE Statement](./docs/progr/sql/update.md)

```dolphindb
update pt set price = price * 1.1 where sym = `AAPL

// With join
update t1 set price = t2.newPrice 
from t1, t2 
where t1.sym = t2.sym
```

### 6.6 Delete Data

**Documentation**: [DELETE Statement](./docs/progr/sql/delete.md)

```dolphindb
delete from pt where date < 2024.01.01

// Truncate (delete all)
truncate pt
```

### 6.7 Drop Database/Table

```dolphindb
dropTable(database("dfs://mydb"), "tableName")
dropDatabase("dfs://mydb")
```

## 7. Data Import

**Documentation**: [Data Import Guide](./docs/db_distr_comp/db_oper/import_data.md)

### 7.1 Text Files

**Load to Memory**:
- [loadText](./docs/funcs/l/loadText.md): Single-threaded
- [ploadText](./docs/funcs/p/ploadText.md): Parallel loading

**Load to Database**:
- [loadTextEx](./docs/funcs/l/loadTextEx.md): Direct to database
```dolphindb
// Single-threaded
t = loadText("/path/to/file.csv")

// Parallel loading
t = ploadText("/path/to/file.csv")
```

**Load to Database**:
```dolphindb
db = database("dfs://mydb")
loadTextEx(db, `tableName, `partitionColumn, "/path/to/file.csv")
```

**Batch Import**:
```dolphindb
def loadCsvFiles() {
    fileDir = '/data'
    filenames = exec filename from files(fileDir)
    db = database("dfs://mydb")
    for(fname in filenames) {
        jobId = fname.strReplace(".csv", "")
        submitJob(jobId, "", loadTextEx{db, `quotes, `date`sym, fileDir+'/'+fname})
    }
}
```

### 7.2 HDF5 Files

```dolphindb
loadPlugin("HDF5")
h5::load("/path/to/file.h5", "datasetName")
```

### 7.3 Parquet Files

```dolphindb
loadPlugin("parquet")
parquet::load("/path/to/file.parquet")
```

### 7.4 Database Plugins

**MySQL**:
```dolphindb
loadPlugin("mysql")
conn = mysql::connect(`127.0.0.1, 3306, `root, `password, `dbname)
t = mysql::load(conn, "tableName")
mysql::close(conn)
```

**ODBC**:
```dolphindb
loadPlugin("ODBC")
conn = odbc::connect("DSN=myDSN;UID=user;PWD=pass")
t = odbc::query(conn, "SELECT * FROM table")
```

## 8. Partitioning Management

**Documentation**: [Partition Management](./docs/db_distr_comp/db_oper/add_partitions.md)

### 8.1 Add Partitions

**Value Partitions**: [addValuePartitions](./docs/funcs/a/addValuePartitions.md)
```dolphindb
addValuePartitions(database("dfs://mydb"), 2024.08.06, 1)
// Adds 1 partition after 2024.08.06
```

**Range Partitions**:
```dolphindb
addRangePartitions(database("dfs://mydb"), [500, 600, 700])
// Adds partitions at end
```

**Auto-Add Configuration**:
```
autoAddValuePartitions=true  // In config file
```

### 8.2 Drop Partitions

```dolphindb
dropPartition(database("dfs://mydb"), 2024.01.01, "tableName")
```

## 9. Functions

**Documentation**: [Named Functions](./docs/progr/named_func.md) | [Lambda Expressions](./docs/progr/lambda.md)

### 9.1 Named Functions

**Basic Syntax**:
```dolphindb
def functionName(parameters) {
    statements
    return value
}

// Single-expression form
def functionName(parameters): expression
```

**Examples**:
```dolphindb
// Multi-statement function
def add(a, b) {
    result = a + b
    return result
}

// Single-expression function
def square(x): x * x

// Multiple return values
def summary(a) {
    return sum(a), avg(a), std(a)
}
result = summary(1..10)  // → [55, 5.5, 3.027]
```

### 9.2 Function Parameters

**Parameter Passing**: Parameters are passed by reference.

**Immutable Parameters** (default):
```dolphindb
def increment(a) {
    a += 1  // ERROR: Cannot modify immutable parameter
    return a
}
```

**Mutable Parameters**:
```dolphindb
def increment(mutable a) {
    a += 1  // OK: Can modify mutable parameter
    return a
}

x = 10
increment(x)  // → 11
x  // → 11 (x was modified)
```

**Default Parameters**:
```dolphindb
def greet(name, greeting="Hello") {
    return greeting + ", " + name
}

greet("Alice")  // → "Hello, Alice"
greet("Bob", "Hi")  // → "Hi, Bob"

// Skip parameters with comma
def calc(a=1, b=2, c=3) {
    return a + b + c
}
calc(, 5, )  // → 1 + 5 + 3 = 9
```

**Rules**:
- Default values must be constants
- Mutable parameters cannot have default values
- If one parameter has default, all following parameters must have defaults

### 9.3 Lambda Expressions

**Syntax Variations**:
```dolphindb
// Named lambda
def add(x, y): x + y

// Anonymous lambda (full form)
def (x, y): x + y

// Arrow syntax
def (x, y) -> x + y

// Single parameter shorthand
x -> x * x
```

**Usage**:
```dolphindb
// Assign to variable
square = x -> x * x
square(5)  // → 25

// Inline with higher-order functions
each(x -> x + 1, 1..5)  // → [2,3,4,5,6]

// Curly brace syntax (immediate invocation)
{x -> x * x}(10)  // → 100

// Chaining operators with lambdas
{x -> x * x} {x -> x + 1} {x -> x * 2} 10
// Evaluates: ((10 * 2) + 1)^2 = 441
```

**Object Method Syntax**:
```dolphindb
v = 1..6
v.{x -> x * x + 1}()  // → [2,5,10,17,26,37]

// With matrix and high-order functions
m = matrix(1 2 3, 4 5 6)
m.{x -> cumavg(x) * x + x}:H()  // Apply row-wise
```

### 9.4 User-Defined Aggregate Functions

**Purpose**: Ensure function returns scalar value.

**Syntax**: Use `defg` instead of `def`:
```dolphindb
defg customMetric(x, y) {
    a = sum(abs(x + y))
    b = sum(abs(x)) + sum(abs(y))
    return a / b
}

x = -5..5
y = 0..10
customMetric(x, y)  // → 0.858824 (scalar)
```

**Use Cases**:
- Custom aggregations in GROUP BY
- Ensure scalar output in SQL queries
- Domain-specific metrics

### 9.5 Partial Application

```dolphindb
add = def(x, y) { x + y }
add5 = partial(add, 5)
add5(10)  // → 15
```

### 9.3 Higher-Order Functions

**each** (map):
```dolphindb
each(sqrt, 1 2 3 4)  // → [1, 1.414, 1.732, 2]
```

**loop**:
```dolphindb
loop(def(x, y) { x + y }, 1..5)  // Cumulative sum
```

**reduce**:
```dolphindb
reduce(add, 1..10)  // Sum of 1 to 10
```

## 10. Object-Oriented Programming

**Documentation**: [OOP Guide](./docs/progr/oop.md)

### 10.1 Class Definition

```dolphindb
class Stock {
    sym::STRING
    price::DOUBLE
    qty::INT
    
    // Constructor
    def Stock(s, p, q) {
        sym = s
        price = p
        qty = q
    }
    
    // Member function
    def getValue() {
        return price * qty
    }
}
```

### 10.2 Object Creation

```dolphindb
stock = Stock("AAPL", 150.5, 100)
stock.getValue()  // → 15050
```

### 10.3 Inheritance

```dolphindb
class PreferredStock : Stock {
    dividend::DOUBLE
    
    def PreferredStock(s, p, q, d) {
        Stock(s, p, q)  // Call parent constructor
        dividend = d
    }
    
    def getTotalValue() {
        return getValue() + dividend
    }
}
```

## 11. Control Flow

### 11.1 If-Else

```dolphindb
if (x > 10) {
    y = x * 2
} else if (x > 5) {
    y = x + 10
} else {
    y = x
}

// Ternary
y = iif(x > 10, x * 2, x)
```

### 11.2 Loops

**For Loop**:
```dolphindb
for (i in 1..10) {
    print(i)
}
```

**While Loop**:
```dolphindb
i = 0
while (i < 10) {
    i += 1
}
```

**Do-While**:
```dolphindb
i = 0
do {
    i += 1
} while (i < 10)
```

## 12. Null Handling

### 12.1 Check for Nulls

```dolphindb
isNull(x)
isValid(x)  // Opposite of isNull
hasNull(vector)
```

### 12.2 Fill Nulls

```dolphindb
nullFill(vector, fillValue)
ffill(vector)  // Forward fill
bfill(vector)  // Backward fill
lfill(vector)  // Linear fill
```

### 12.3 Drop Nulls

```dolphindb
dropna(table)
```

## 13. Vectorization

DolphinDB operations are vectorized by default:

```dolphindb
v1 = 1 2 3 4 5
v2 = 10 20 30 40 50

v1 + v2  // → [11, 22, 33, 44, 55]
v1 * 2   // → [2, 4, 6, 8, 10]
sqrt(v1) // → [1, 1.414, 1.732, 2, 2.236]
```

**Benefits**:
- Faster than loops
- More concise code
- Optimized internally

## 14. Meta-Programming

### 14.1 Dynamic Execution

```dolphindb
// Execute string as code
eval("1 + 1")  // → 2

// Build expressions
expr = parseExpr("select * from t where price > 100")
eval(expr)
```

### 14.2 Function by Name

```dolphindb
funcByName("sum")(1..10)  // → 55
```

### 14.3 SQL Meta-Programming

```dolphindb
// Build SQL dynamically
cols = `sym`price`qty
filters = "price > 100"
query = sql(select=cols, from=<t>, where=parseExpr(filters))
eval(query)
```

## 15. Best Practices

### 15.1 Performance
- Use vectorized operations instead of loops
- Leverage `context by` for grouped time-series operations
- Partition data appropriately (100MB-1GB per partition)
- Use `ploadText` for large file imports
- Enable parallel execution where possible

### 15.2 Code Organization
- Define reusable functions
- Use modules for code organization
- Leverage OOP for complex data structures
- Comment complex logic

### 15.3 Data Management
- Choose appropriate partition types
- Set proper sort columns for TSDB tables
- Use dimension tables for reference data
- Regular backup of distributed databases

### 15.4 SQL Optimization
- Filter early with WHERE clauses
- Use appropriate join types
- Leverage `context by` for time-series
- Consider `pivot by` for reshaping
- Use `hint` for query optimization

## 16. Common Patterns

### 16.1 Time-Series Analysis
```dolphindb
// OHLC bars
select first(price) as open, 
       max(price) as high, 
       min(price) as low, 
       last(price) as close,
       sum(qty) as volume
from trades
group by sym, bar(time, 5m) as barTime
```

### 16.2 Moving Calculations
```dolphindb
select sym, time, price,
       mavg(price, 20) as ma20,
       mstd(price, 20) as std20
from quotes
context by sym
```

### 16.3 Ranking
```dolphindb
select top 10 sym, price, qty
from trades
context by sym
csort price desc
```

### 16.4 Data Cleaning
```dolphindb
// Remove nulls and outliers
cleanData = select * from rawData
where isValid(price) and price > 0 and price < 1000
```
