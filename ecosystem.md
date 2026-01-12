# DolphinDB Ecosystem

> **Note**: This guide provides API and plugin summaries with links to detailed documentation.

## 1. Overview

DolphinDB provides comprehensive APIs and plugins for integration with various programming languages and external systems.

**Documentation**: [API Introduction](./docs/api/connapi_intro.md)

**Key Components**:
- **APIs**: Python, Java, C++, C#, Go, R
- **Connectors**: JDBC, ODBC
- **Plugins**: Database connectors, message queues, file formats, ML libraries
- **Tools**: VS Code extension, Web interface, Grafana

## 2. Python API

**Documentation**: [Python API Guide](./docs/api/python/python.md)

### 2.1 Installation
```bash
pip install dolphindb
```

### 2.2 Basic Connection
```python
import dolphindb as ddb

# Create session
s = ddb.session()

# Connect to server
s.connect("localhost", 8848, "admin", "123456")

# Execute script
result = s.run("1 + 1")
print(result)  # 2
```

### 2.3 Data Upload/Download

**Upload DataFrame**:
```python
import pandas as pd

df = pd.DataFrame({
    'sym': ['AAPL', 'MSFT', 'GOOGL'],
    'price': [150.5, 280.3, 2800.7],
    'qty': [100, 200, 50]
})

# Upload to DolphinDB
s.upload({'trades': df})

# Verify
result = s.run("trades")
print(result)
```

**Download to DataFrame**:
```python
# Execute query and get result as DataFrame
df = s.run("select * from loadTable('dfs://stock', 'trades') where date=2024.01.15")
print(type(df))  # pandas.DataFrame
```

### 2.4 Table Operations

**Append to Table**:
```python
# Get table handle
trades = s.table(data="dfs://stock/trades")

# Append data
trades.append(df)
```

**Query with Filters**:
```python
# Build query
result = s.table(data="dfs://stock/trades") \
          .select("sym, price, qty") \
          .where("price > 100") \
          .toDF()
```

### 2.5 Streaming Subscription

**Subscribe to Stream Table**:
```python
def handler(msg):
    print(f"Received: {msg}")

# Subscribe
s.subscribe(
    host="localhost",
    port=8848,
    handler=handler,
    tableName="trades",
    actionName="myHandler",
    offset=-1,  # Start from latest
    resub=True,  # Auto-resubscribe on disconnect
    msgAsTable=True
)

# Unsubscribe
s.unsubscribe("localhost", 8848, "trades", "myHandler")
```

### 2.6 Connection Pool
```python
pool = ddb.DBConnectionPool("localhost", 8848, 10, "admin", "123456")

# Get connection
conn = pool.getConnection()

# Use connection
result = conn.run("select * from t")

# Connection automatically returned to pool
```

### 2.7 Protocol Options

**Arrow Protocol** (Zero-copy, high performance):
```python
s = ddb.session(protocol=ddb.PROTOCOL_ARROW)
s.connect("localhost", 8848)

# Much faster for large datasets
df = s.run("select * from bigTable")
```

**Pickle Protocol**:
```python
s = ddb.session(protocol=ddb.PROTOCOL_PICKLE)
```

### 2.8 Batch Operations
```python
# Batch write
s.run("""
def batchInsert(data) {
    pt = loadTable("dfs://stock", "trades")
    pt.append!(data)
}
""")

# Upload and execute
s.upload({'newData': df})
s.run("batchInsert(newData)")
```

## 3. Java API

**Documentation**: [Java API Guide](./docs/api/java/java.md)

### 3.1 JDBC Driver

**Add Dependency**:
```xml
<dependency>
    <groupId>com.dolphindb</groupId>
    <artifactId>jdbc</artifactId>
    <version>1.30.x</version>
</dependency>
```

**Connect and Query**:
```java
import java.sql.*;

Class.forName("com.dolphindb.jdbc.Driver");
Connection conn = DriverManager.getConnection(
    "jdbc:dolphindb://localhost:8848", 
    "admin", 
    "123456"
);

Statement stmt = conn.createStatement();
ResultSet rs = stmt.executeQuery("select * from trades");

while (rs.next()) {
    String sym = rs.getString("sym");
    double price = rs.getDouble("price");
    System.out.println(sym + ": " + price);
}

rs.close();
stmt.close();
conn.close();
```

### 3.2 Native Java API

**Connect**:
```java
import com.xxdb.DBConnection;

DBConnection conn = new DBConnection();
conn.connect("localhost", 8848, "admin", "123456");

// Execute script
conn.run("1 + 1");

// Upload data
BasicIntVector vec = new BasicIntVector(new int[]{1, 2, 3});
conn.upload("myVec", vec);
```

**Streaming**:
```java
import com.xxdb.streaming.*;

StreamDeserializer deserializer = new StreamDeserializer(schema);
ThreadedClient client = new ThreadedClient(8849);

client.subscribe("localhost", 8848, "trades", "handler", 
    new MessageHandler() {
        public void doEvent(IMessage msg) {
            System.out.println(msg);
        }
    }, 
    -1, true);
```

## 4. C++ API

### 4.1 Basic Usage

**Connect and Execute**:
```cpp
#include "DolphinDB.h"
using namespace dolphindb;

DBConnection conn;
conn.connect("localhost", 8848, "admin", "123456");

// Execute script
ConstantSP result = conn.run("1 + 1");
cout << result->getString() << endl;

// Upload data
VectorSP vec = Util::createVector(DT_INT, 3);
vec->setInt(0, 1);
vec->setInt(1, 2);
vec->setInt(2, 3);
conn.upload("myVec", vec);
```

**Streaming**:
```cpp
#include "Streaming.h"

auto handler = [](Message msg) {
    cout << msg.getString() << endl;
};

ThreadedClient client;
client.subscribe("localhost", 8848, handler, "trades", "handler", -1);
```

## 5. Plugin System

**Documentation**: [Plugin Introduction](./docs/plugins/plg_intro.md)

### 5.1 Plugin Management

**List Available Plugins**: [listRemotePlugins](./docs/funcs/l/listRemotePlugins.md)

**Install Plugin**: [installPlugin](./docs/funcs/i/installPlugin.md)

**Load Plugin**: [loadPlugin](./docs/funcs/l/loadPlugin.md)

**Check Loaded Plugins**:
```dolphindb
getLoadedPlugins()
```

### 5.2 Database Plugins

#### MySQL Plugin

**Documentation**: [MySQL Plugin](./docs/plugins/mysql/mysql.md)

**Connect**: [mysql::connect](./docs/plugins/mysql/mysql.md#connect)
```dolphindb
loadPlugin("mysql")
conn = mysql::connect(`127.0.0.1, 3306, `root, `password, `mydb)
```

**Load Data**:
```dolphindb
// Load entire table
t = mysql::load(conn, "tableName")

// Load with SQL
t = mysql::load(conn, "select * from tableName where id > 100")
```

**Parallel Load** (to DFS):
```dolphindb
db = database("dfs://mydb", VALUE, 2024.01.01..2024.12.31)
mysql::loadEx(conn, db, "trades", "partitionColumn", "tableName")
```

**Close Connection**:
```dolphindb
mysql::close(conn)
```

**Data Type Mapping**:
| MySQL | DolphinDB |
|-------|-----------|
| TINYINT | CHAR |
| SMALLINT | SHORT |
| INT | INT |
| BIGINT | LONG |
| FLOAT | FLOAT |
| DOUBLE | DOUBLE |
| VARCHAR | STRING |
| DATETIME | DATETIME |
| TIMESTAMP | TIMESTAMP |

#### ODBC Plugin

**Connect**:
```dolphindb
loadPlugin("ODBC")
conn = odbc::connect("DSN=myDSN;UID=user;PWD=password")
```

**Query**:
```dolphindb
t = odbc::query(conn, "SELECT * FROM tableName")
```

**Close**:
```dolphindb
odbc::close(conn)
```

#### PostgreSQL Plugin
```dolphindb
loadPlugin("postgresql")
conn = postgresql::connect(`localhost, 5432, `user, `password, `dbname)
t = postgresql::load(conn, "tableName")
```

### 5.3 Message Queue Plugins

#### Kafka Plugin

**Documentation**: [Kafka Plugin](./docs/plugins/kafka/kafka.md)

**Produce Messages**:
```dolphindb
loadPlugin("kafka")

// Create producer
producer = kafka::producer([
    "metadata.broker.list" -> "localhost:9092"
])

// Send message
kafka::produce(producer, "topicName", "key", "value")

// Close
kafka::close(producer)
```

**Consume Messages**:
```dolphindb
// Create consumer
consumer = kafka::consumer([
    "metadata.broker.list" -> "localhost:9092",
    "group.id" -> "myGroup"
])

// Subscribe
kafka::subscribe(consumer, "topicName")

// Poll messages
msgs = kafka::poll(consumer, 1000)  // 1 second timeout

// Close
kafka::close(consumer)
```

**Stream to DolphinDB**:
```dolphindb
// Subscribe Kafka to stream table
share streamTable(1000:0, `time`sym`price, [TIMESTAMP, SYMBOL, DOUBLE]) as trades

def handler(msg) {
    // Parse and insert
    data = parseKafkaMessage(msg)
    trades.append!(data)
}

kafka::subscribeToTable(consumer, "trades", handler)
```

#### MQTT Plugin
```dolphindb
loadPlugin("mqtt")

// Connect
client = mqtt::connect("tcp://localhost:1883", "clientId")

// Subscribe
mqtt::subscribe(client, "topic/name", handler)

// Publish
mqtt::publish(client, "topic/name", "message")
```

### 5.4 File Format Plugins

#### HDF5 Plugin

**Documentation**: [HDF5 Plugin](./docs/plugins/hdf5/hdf5.md)
```dolphindb
loadPlugin("HDF5")

// Load dataset
data = h5::load("/path/to/file.h5", "datasetName")

// Load with schema
schema = table(1:0, `col1`col2, [INT, DOUBLE])
data = h5::loadEx("/path/to/file.h5", "dataset", schema)
```

#### Parquet Plugin

**Documentation**: [Parquet Plugin](./docs/plugins/parquet/parquet.md)
```dolphindb
loadPlugin("parquet")

// Load Parquet file
data = parquet::load("/path/to/file.parquet")

// Load to DFS table
db = database("dfs://mydb")
parquet::loadEx(db, "tableName", "partitionColumn", "/path/to/file.parquet")
```

#### Excel Plugin
```dolphindb
loadPlugin("excel")

// Read Excel
data = excel::load("/path/to/file.xlsx", "Sheet1")

// Write Excel
excel::save(data, "/path/to/output.xlsx", "Sheet1")
```

### 5.5 Cloud Storage Plugins

#### AWS S3 Plugin
```dolphindog
loadPlugin("s3")

// Configure credentials
s3::connect("accessKey", "secretKey", "region")

// List objects
objects = s3::listObjects("bucketName", "prefix")

// Download
data = s3::load("bucketName", "key")

// Upload
s3::save(data, "bucketName", "key")
```

### 5.6 Machine Learning Plugins

#### XGBoost Plugin
```dolphindb
loadPlugin("xgboost")

// Train model
model = xgboost::train(trainX, trainY, params)

// Predict
predictions = xgboost::predict(model, testX)

// Save model
xgboost::saveModel(model, "/path/to/model.bin")

// Load model
model = xgboost::loadModel("/path/to/model.bin")
```

## 6. Integration Patterns

### 6.1 Real-Time Data Pipeline
```
External Source → Kafka → DolphinDB Stream Table → Streaming Engine → DFS Table
```

**Implementation**:
```dolphindb
// 1. Create stream table
share streamTable(1000:0, `time`sym`price`qty, [TIMESTAMP, SYMBOL, DOUBLE, INT]) as trades

// 2. Kafka consumer
loadPlugin("kafka")
consumer = kafka::consumer(config)
kafka::subscribe(consumer, "trades-topic")

// 3. Handler to stream table
def kafkaHandler(msg) {
    data = parseJson(msg)
    trades.append!(data)
}

// 4. Subscribe
kafka::subscribeToTable(consumer, "trades", kafkaHandler)

// 5. Streaming engine
tsEngine = createTimeSeriesEngine(...)
subscribeTable(tableName="trades", actionName="tsEngine", handler=append!{tsEngine})
```

### 6.2 Batch ETL from MySQL
```dolphindb
loadPlugin("mysql")

// Connect
conn = mysql::connect(`localhost, 3306, `root, `password, `sourcedb)

// Create DFS database
db = database("dfs://targetdb", VALUE, 2024.01.01..2024.12.31)

// Parallel load
mysql::loadEx(conn, db, "trades", "date", "source_trades")

mysql::close(conn)
```

### 6.3 Export to Parquet
```dolphindb
loadPlugin("parquet")

// Load from DFS
trades = loadTable("dfs://stock", "trades")
data = select * from trades where date = 2024.01.15

// Save to Parquet
parquet::save(data, "/export/trades_20240115.parquet")
```

## 7. Best Practices

### 7.1 API Usage
- Use connection pools for multi-threaded applications
- Enable Arrow protocol for large data transfers
- Handle exceptions and reconnections
- Close connections properly

### 7.2 Plugin Usage
- Load plugins only when needed
- Check plugin compatibility with DolphinDB version
- Monitor plugin memory usage
- Use parallel loading for large datasets

### 7.3 Performance
- Batch operations instead of row-by-row
- Use appropriate data types
- Leverage DolphinDB's vectorization
- Consider network bandwidth for large transfers

### 7.4 Security
- Use encrypted connections (HTTPS)
- Manage credentials securely
- Implement proper authentication
- Limit API access with ACL

## 8. Troubleshooting

### 8.1 Connection Issues
- Verify server is running
- Check firewall settings
- Confirm port availability
- Validate credentials

### 8.2 Plugin Issues
- Check plugin installation
- Verify plugin compatibility
- Review plugin logs
- Test with simple examples

### 8.3 Performance Issues
- Monitor network latency
- Check data transfer size
- Use compression where appropriate
- Profile API calls
