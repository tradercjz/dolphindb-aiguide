# DolphinDB Deployment & System Administration

> **Note**: This guide provides deployment and administration summaries with links to detailed documentation.

## 1. Installation & Setup

**Documentation**: [Deployment Introduction](./docs/deploy/deploy_intro.md)

### 1.1 Download & Installation
1. Visit https://www.dolphindb.cn/downloads.html
2. Download DolphinDB Server package (Community or Enterprise)
3. Extract the package - no further installation needed
4. Package includes: Server program, Web management tool, license file

**Enterprise Trial**: Apply for enterprise trial license, rename to `dolphindb.lic` and replace in `/server/` directory.

### 1.2 Client Tools
**Recommended**: VS Code Extension for DolphinDB
- Low learning curve
- Direct script execution on server
- Installation: Search "DolphinDB" in VS Code extensions

**Alternative**: DolphinDB GUI client

### 1.3 Development Resources (Optional)
- **APIs**: C++, Java, Python, C#, Go
- **Connectors**: JDBC, Grafana
- **Plugins**: MySQL, Kafka, HDF5, Parquet, etc.

## 2. Deployment Modes

### 2.1 Standalone (Single Node)
**Use Case**: Development, research, small-scale production

**Features**:
- ✓ All database features
- ✓ Streaming & distributed computing
- ✗ No node scaling
- ✗ No high availability

**Setup**: Download and run - zero configuration required.

**ARM Support**: Available for embedded ARM environments.

### 2.2 Single-Server Cluster
**Use Case**: Testing, medium-scale production

**Architecture**: Controller, Agent, Data Nodes, Compute Nodes on same physical machine.

**Features**:
- ✓ Node scaling
- ✓ Data high availability (multi-replica)
- ✗ Limited application HA

### 2.3 Multi-Server Cluster
**Use Case**: Enterprise production environments

**Architecture**: Distributed across multiple physical servers.

**Features**:
- ✓ Full scalability
- ✓ Data high availability
- ✓ Application high availability
- ✓ Metadata high availability

## 3. Cluster Architecture

**Documentation**: [Cluster Management](./docs/sys_man/cluster_manage.md)

### 3.1 Node Types

#### Controller (控制节点)
- **Role**: Cluster core management
- **Responsibilities**:
  - Collect heartbeats from agents and data nodes
  - Monitor node status
  - Manage distributed file system metadata
  - Manage transaction logs
- **Count**: 1 per cluster (single-server), 3+ for HA

#### Agent (代理节点)
- **Role**: Node lifecycle management
- **Responsibilities**:
  - Execute start/stop commands from controller
  - Manage data/compute nodes on same physical server
- **Count**: 1 per physical server

#### Data Node (数据节点)
- **Role**: Data storage and computation
- **Responsibilities**:
  - Store data
  - Execute queries and computations
- **Count**: Multiple per physical server

#### Compute Node (计算节点)
- **Role**: Computation only (storage-compute separation)
- **Responsibilities**:
  - Handle client requests
  - Execute queries without storing data
  - Enable resource isolation
- **Count**: 0-N per physical server

### 3.2 High Availability Architecture

**Metadata HA**:
- Raft-based consensus (3+ controllers)
- Automatic leader election
- Metadata replication

**Data HA**:
- Multi-replica mechanism
- Configurable replica count (typically 2-3)
- Automatic failover

**Client HA**:
- Automatic reconnection
- Load balancing across nodes

## 4. Cluster Management

### 4.1 Node Operations

**Start Data Node**:
```dolphindb
startDataNode("nodeAlias")
```

**Stop Data Node** (Safe Shutdown):
```dolphindb
stopDataNode("nodeAlias")
```

**Safe Shutdown Process**:
1. Stop sending heartbeats to controller
2. Wait for ongoing transactions to complete
3. Flush transactions to disk
4. Recycle cache engine and redo log

**Force Stop** (Not Recommended):
```bash
kill -9 <pid>  # May cause slow restart due to redo log replay
```

**Recommended Shutdown**:
```bash
kill -15 <pid>  # Sends SIGTERM for graceful shutdown
```

### 4.2 Cluster Scaling

**Add Data Node**:
1. Configure new node in cluster.cfg
2. Start agent on target server
3. Start data node via Web UI or `startDataNode()`

**Remove Node**:
1. Stop data node gracefully
2. Migrate data if needed
3. Remove from configuration

### 4.3 Cluster Upgrade
1. Backup all data and metadata
2. Stop all data nodes
3. Stop agents
4. Stop controller
5. Replace binaries
6. Restart in reverse order
7. Verify cluster status

## 5. Backup & Restore

**Documentation**: [Backup & Restore Guide](./docs/sys_man/bak_resto.md)

### 5.1 Backup Methods

**File Copy Method**:
- Direct copy of data files
- Requires node shutdown
- Fast for small datasets

**SQL Backup Method** (Recommended):
- [backupDB](./docs/funcs/b/backupDB.md): Backup entire database
- [backupTable](./docs/funcs/b/backupTable.md): Backup specific table
- [backup](./docs/funcs/b/backup.md): Backup with partition filter
```dolphindb
// Backup entire database
backupDB("dfs://mydb", "/backup/path")

// Backup specific table
backupTable(db, "tableName", "/backup/path")

// Backup with partition filter
backup("/backup/path", <select * from pt where date >= 2024.01.01>)
```

**Advantages**:
- Online backup (no downtime)
- Incremental backup support
- Partition-level granularity

### 5.2 Restore Operations

```dolphindb
// Restore database
restoreDB("dfs://mydb", "/backup/path")

// Restore table
restoreTable(db, "tableName", "/backup/path")

// Check backup integrity
checkBackup("/backup/path")

// List available backups
getBackupList("/backup/path")
```

### 5.3 Backup Best Practices
- Schedule regular backups (daily/weekly)
- Store backups on separate storage
- Test restore procedures regularly
- Monitor backup job status
- Keep multiple backup versions

## 6. Asynchronous Replication (Disaster Recovery)

**Documentation**: [Async Replication](./docs/sys_man/cluster_async_replc.md)

### 6.1 Overview
Cross-cluster data replication for disaster recovery.

**Features**:
- Asynchronous replication to remote cluster
- Supports DDL and DML operations
- Minimal impact on primary cluster performance

### 6.2 Replication Flow
```
Primary Cluster → Redo Log → Network → Standby Cluster → Apply
```

**Supported Operations**:
- CREATE/DROP database/table
- INSERT/UPDATE/DELETE
- Partition operations

### 6.3 Configuration

**Primary Cluster** (controller.cfg):
```
replicationMode=master
replicationSites=standby_ip:port
```

**Standby Cluster** (controller.cfg):
```
replicationMode=slave
replicationMaster=primary_ip:port
```

### 6.4 Monitoring

```dolphindb
// Check replication status
getMasterReplicationStatus()
getSlaveReplicationStatus()

// View replication queue
getSlaveReplicationQueueStatus()
```

## 7. Security & Authentication

**Documentation**: [Secure Connections](./docs/sys_man/secure_conn.md)

### 7.1 HTTPS Configuration

**Enable HTTPS** (controller.cfg):
```
enableHTTPS=true
httpsPort=8443
```

**Install Certificate**:
1. CA-issued certificate (recommended for production)
2. Self-signed certificate (development/testing)

**Certificate Files**:
- `server.crt`: Server certificate
- `server.key`: Private key
- `ca.crt`: CA certificate (optional)

Place in `/server/keys/` directory.

### 7.2 User Authentication

**Create User**:
```dolphindb
createUser("username", "password")
```

**Change Password**:
```dolphindb
changePwd("username", "newPassword")
```

**Lock/Unlock User**:
```dolphindb
lockUser("username")
unlockUser("username")
```

### 7.3 Access Control (ACL)

**Grant Permissions**:
```dolphindb
// Database access
grant("user", DB_READ, "dfs://mydb")
grant("user", DB_WRITE, "dfs://mydb")

// Table access
grant("user", TABLE_READ, "dfs://mydb/table")
grant("user", TABLE_WRITE, "dfs://mydb/table")

// Function execution
grant("user", SCRIPT_EXEC, "functionName")
```

**Revoke Permissions**:
```dolphindb
revoke("user", DB_READ, "dfs://mydb")
```

**Group Management**:
```dolphindb
createGroup("groupName")
addGroupMember("groupName", "username")
grant("groupName", DB_READ, "dfs://mydb")
```

### 7.4 SSO (Single Sign-On)

**Get Authentication Ticket**:
```dolphindb
ticket = getAuthenticatedUserTicket()
```

**Authenticate with Ticket**:
```dolphindb
authenticateByTicket(ticket)
```

## 8. License Management

**Documentation**: [License Fingerprint Collection](./docs/deploy/license_fingerprint_collection.md)

### 8.1 Collect Machine Fingerprint

**Function**: [generateMachineFingerprint](./docs/funcs/g/generateMachineFingerprint.md)

**Host Environment**:
```dolphindb
generateMachineFingerprint("/path/to/fingerprint")
```

**Docker Environment**:
```bash
docker run -v /path/on/host:/output \
  --hostname <HOSTNAME> \
  dolphindb/dolphindb:latest \
  ./dolphindb -console 0 \
  -run "generateMachineFingerprint('/output/fingerprint')"
```

**Important**: Use same hostname when running DolphinDB in Docker.

### 8.2 Update License
1. Receive `dolphindb.lic` from DolphinDB support
2. Replace file in `/server/` directory
3. Restart DolphinDB

**Check License Expiration**:
```dolphindb
getLicenseExpiration()
```

## 9. Performance Monitoring

**Documentation**: [Performance Monitoring](./docs/sys_man/perf_man.md)

### 9.1 Monitoring Methods

**1. Third-Party Tools** (Recommended):
- Prometheus + Grafana
- Real-time dashboards
- Historical metrics
- Alerting

**2. Built-in Functions**:
- [getPerf](./docs/funcs/g/getPerf.md): Local node performance
- [getClusterPerf](./docs/funcs/g/getClusterPerf.md): Cluster-wide performance
- [getJobStat](./docs/funcs/g/getJobStat.md): Job statistics
```dolphindb
// Local node performance
getPerf()

// Cluster-wide performance
getClusterPerf()  // Run on controller

// Job statistics
getJobStat()
```

**3. Web Interface**:
- Memory usage (memUsed, memAlloc)
- Query performance (medLast10QueryTime, maxLast10QueryTime)
- Running queries (maxRunningQueryTime)

### 9.2 Key Metrics

**Memory**:
- `memUsed`: Current memory usage
- `memAlloc`: Memory pool capacity
- `memLimit`: Maximum memory limit

**Query Performance**:
- `medLast10QueryTime`: Median of last 10 queries
- `maxLast100QueryTime`: Max of last 100 queries
- `queuedJobs`: Jobs waiting in queue

**Disk I/O**:
- `diskReadRate`: Read speed
- `diskWriteRate`: Write speed
- `diskCapacity`: Total capacity
- `diskFreeSpace`: Available space

**Network**:
- `networkRecvRate`: Receive rate
- `networkSendRate`: Send rate
- `connectionNum`: Active connections

### 9.3 Enable Monitoring

**Single Node** (dolphindb.cfg):
```
perfMonitoring=true
```

**Cluster** (controller.cfg):
```
perfMonitoring=true  # Applies to all nodes
```

### 9.4 Job Logs
- **Location**: `<homeDir>/log/`
- **File**: `<nodeAlias>_job.log`
- **Configure**: Set `jobLog` parameter in config

## 10. Batch Job Management

**Documentation**: [Batch Job Management](./docs/sys_man/BatchJobManagement.md)

### 10.1 Submit Jobs

**Local Node**:
- [submitJob](./docs/funcs/s/submitJob.md): Submit job
- [submitJobEx](./docs/funcs/s/submitJobEx.md): Submit with priority
```dolphindb
def myJob(n) {
    return sum(1..n)
}

jobId = submitJob("myJobId", "Job Description", myJob, 1000000)
```

**With Priority & Parallelism**:
```dolphindb
submitJobEx("jobId", "description", priority=8, parallelism=4, myJob, args...)
```

**Remote Node**:
```dolphindb
rpc("nodeAlias", submitJob, "jobId", "", myJob, args...)
```

### 10.2 Monitor Jobs

```dolphindb
// Check job status
getJobStatus("jobId")

// Get recent jobs
getRecentJobs(10)

// Get job messages
getJobMessage("jobId")

// Get job result
getJobReturn("jobId")

// Cancel job
cancelJob("jobId")
```

### 10.3 Job Configuration

**Config Parameters**:
- `maxBatchJobWorker`: Max batch job threads
- `batchJobDir`: Job output directory (default: `<homeDir>/batchJobs`)

**Output Files**:
- `<jobId>.msg`: Intermediate messages
- `<jobId>.obj`: Return object
- `batchJob.log`: Job lifecycle log

## 11. Multi-Cluster Management

**Documentation**: [Multi-Cluster Management](./docs/sys_man/multi_cluster_management.md)

### 11.1 Architecture
- **MoM** (Master of Masters): Central management cluster
- **Member Clusters**: Managed clusters
- **Heartbeat**: Status reporting to MoM

### 11.2 Configuration

**MoM Cluster** (controller.cfg):
```
isMasterOfMaster=true
clusterName=MoM_Cluster
momHeartbeatHandler=writeClusterLogToMoM
momHeartbeatDb=dfs://clusterLogs
momHeartbeatTable=logs
momDatanode=dnode1
```

**Member Cluster** (controller.cfg):
```
clusterName=Member_Cluster1
masterOfMasterSite=192.168.1.100:8848
```

### 11.3 Cross-Cluster Data Access

**Query Remote Cluster**:
```dolphindb
// Access table in cluster1 from cluster2
select * from catalog.schema.table@cluster1

// Join local and remote tables
select * from localTable, catalog.schema.table@cluster1 as remote
where localTable.id = remote.id
```

**Note**: Currently read-only (no write/update support).

### 11.4 Cross-Cluster Permissions

**Grant Access** (on MoM):
```dolphindb
// Allow user1@cluster2 to read table in cluster1
grant("user1@cluster2", TABLE_READ, "catalog.schema.table@cluster1")
grant("user1@cluster2", SCHEMA_READ, "catalog.schema@cluster1")
grant("user1@cluster2", CATALOG_READ, "catalog@cluster1")
```

**Supported Permissions**: TABLE_READ, SCHEMA_READ, CATALOG_READ

### 11.5 Web Interface
Access: `http://mom_ip:port/clusters/index.html`

**Features**:
- Cluster status monitoring
- Node overview
- Job management
- Data management (catalog/schema/table)

## 12. Configuration Best Practices

### 12.1 Memory Configuration
```
maxMemSize=32  # GB, total memory limit
memLimitOfQueryResult=8  # GB, per-query result limit
chunkCacheEngineMemSize=4  # GB, cache engine memory
```

### 12.2 Thread Configuration
```
workerNum=8  # Worker threads
localExecutors=4  # Local executors
maxConnections=512  # Max client connections
maxConnectionPerSite=8  # Max connections per remote site
```

### 12.3 Storage Configuration
```
volumes=/data/vol1,/data/vol2  # Data volumes
chunkMetaDir=/meta  # Metadata directory
redoLogDir=/redo  # Redo log directory
```

### 12.4 Network Configuration
```
lanCluster=0  # 0=WAN, 1=LAN
maxFileHandles=10000  # Max open files
tcpNoDelay=1  # Disable Nagle's algorithm
```

## 13. Troubleshooting

**Documentation**: [Shutdown Guide](./docs/sys_man/shutdown.md)

### 13.1 Common Issues

**License Expired**:
- **Error**: "The license has expired"
- **Solution**: Contact support@dolphindb.com for new license

**Node Won't Start**:
- Check log files: `<homeDir>/log/<nodeAlias>.log`
- Verify port availability
- Check disk space
- Verify license validity

**Slow Startup After Crash**:
- **Cause**: Redo log replay
- **Prevention**: Use safe shutdown (`kill -15`)
- **Solution**: Wait for replay to complete

**Node Shows "Not Started" in Web UI**:
- **Cause**: Need manual refresh
- **Solution**: Click refresh button in Web UI

### 13.2 Log Files
- **Controller**: `<homeDir>/log/controller.log`
- **Agent**: `<homeDir>/log/agent.log`
- **Data Node**: `<homeDir>/log/<nodeAlias>.log`
- **Job Log**: `<homeDir>/log/<nodeAlias>_job.log`

### 13.3 Support
- **Email**: support@dolphindb.com
- **Phone**: 0571-82853925
- **Error Codes**: See error_codes documentation

## 14. Deployment Checklist

### Pre-Deployment
- [ ] Hardware requirements verified
- [ ] Network ports opened (8848, 8849, etc.)
- [ ] Storage volumes configured
- [ ] License file obtained
- [ ] Backup strategy planned

### Initial Setup
- [ ] DolphinDB extracted
- [ ] License file placed
- [ ] Configuration files edited
- [ ] Cluster.cfg configured (for cluster mode)
- [ ] Controller started
- [ ] Agents started
- [ ] Data nodes started

### Post-Deployment
- [ ] Cluster status verified
- [ ] User accounts created
- [ ] Permissions configured
- [ ] Monitoring enabled
- [ ] Backup jobs scheduled
- [ ] Performance baseline established
- [ ] Documentation updated

### Production Readiness
- [ ] High availability configured
- [ ] Disaster recovery tested
- [ ] Security hardened (HTTPS, ACL)
- [ ] Monitoring dashboards created
- [ ] Alerting configured
- [ ] Runbooks prepared
- [ ] Team trained
