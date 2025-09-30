# Development Services

This project contains Docker Compose configurations for development services including databases, message brokers, and cloud simulation tools, along with Python health check scripts.

## Services

### PostgreSQL
- **Image**: postgres:16
- **Port**: 5432
- **Credentials**: test/test
- **Database**: test

### MongoDB
- **Image**: mongo:7
- **Port**: 27017
- **Credentials**: test/test

### Redis
- **Image**: redis:8
- **Port**: 6379
- **No authentication**

### LocalStack (AWS Cloud Stack)
- **Image**: localstack/localstack:3.8
- **Port**: 4566 (main), 4510-4559 (extended services)
- **Services**: S3, DynamoDB, Lambda, SQS, SNS, Secrets Manager, IAM, STS, CloudFormation
- **Credentials**: test/test (dummy credentials)

### Kafka
- **Images**: confluentinc/cp-kafka:7.6.0, confluentinc/cp-zookeeper:7.6.0, provectuslabs/kafka-ui:latest
- **Ports**: 9092 (Kafka), 2181 (Zookeeper), 8080 (Kafka UI)
- **Internal Port**: 29092
- **Web UI**: http://localhost:8080
- **No authentication**

## Usage

### Start Individual Services

```bash
# PostgreSQL
cd postgres && ./postgres.sh

# MongoDB
cd mongo && ./mongo.sh

# Redis
cd redis && ./redis.sh

# LocalStack
cd localstack && ./localstack.sh

# Kafka
cd kafka && ./kafka.sh
```

Or using Docker Compose directly:

```bash
# PostgreSQL
docker-compose -f postgres/docker-compose-postgres.yaml up

# MongoDB
docker-compose -f mongo/docker-compose-mongo.yaml up

# Redis
docker-compose -f redis/docker-compose-redis.yaml up

# LocalStack
docker-compose -f localstack/docker-compose-localstack.yaml up

# Kafka
docker-compose -f kafka/docker-compose-kafka.yaml up
```

### Start All Services

```bash
docker-compose \
  -f postgres/docker-compose-postgres.yaml \
  -f mongo/docker-compose-mongo.yaml \
  -f redis/docker-compose-redis.yaml \
  -f localstack/docker-compose-localstack.yaml \
  -f kafka/docker-compose-kafka.yaml \
  up
```

### Stop Services

```bash
# Individual (from service directory)
cd postgres && docker-compose -f docker-compose-postgres.yaml down
cd mongo && docker-compose -f docker-compose-mongo.yaml down
cd redis && docker-compose -f docker-compose-redis.yaml down
cd localstack && docker-compose -f docker-compose-localstack.yaml down
cd kafka && docker-compose -f docker-compose-kafka.yaml down

# All services
docker-compose \
  -f postgres/docker-compose-postgres.yaml \
  -f mongo/docker-compose-mongo.yaml \
  -f redis/docker-compose-redis.yaml \
  -f localstack/docker-compose-localstack.yaml \
  -f kafka/docker-compose-kafka.yaml \
  down
```

## Health Checks

Python scripts to verify service availability:

### Setup
```bash
pip install psycopg2-binary pymongo redis boto3 kafka-python
```

### Check Services
```bash
cd postgres && python3 check_postgres.py    # Prints SUCCESS or FAILED
cd mongo && python3 check_mongo.py          # Prints SUCCESS or FAILED
cd redis && python3 check_redis.py          # Prints SUCCESS or FAILED
cd localstack && python3 check_localstack.py # Prints SUCCESS or FAILED
cd kafka && python3 check_kafka.py          # Prints SUCCESS or FAILED
```

## Directory Structure

```
services/
├── postgres/
│   ├── docker-compose-postgres.yaml
│   ├── postgres.sh
│   └── check_postgres.py
├── mongo/
│   ├── docker-compose-mongo.yaml
│   ├── mongo.sh
│   └── check_mongo.py
├── redis/
│   ├── docker-compose-redis.yaml
│   ├── redis.sh
│   └── check_redis.py
├── localstack/
│   ├── docker-compose-localstack.yaml
│   ├── localstack.sh
│   └── check_localstack.py
├── kafka/
│   ├── docker-compose-kafka.yaml
│   ├── kafka.sh
│   └── check_kafka.py
└── README.md
```

## Web UIs

- **Kafka UI**: http://localhost:8080 - Manage topics, view messages, monitor cluster health
- **LocalStack Health**: http://localhost:4566/_localstack/health - Check service status

## Notes

- All services use persistent volumes for data storage
- Health checks include timeouts and proper error handling
- LocalStack provides local AWS services for development
- Kafka includes Kafka, Zookeeper, and Kafka UI containers
- Kafka UI provides a web interface for managing topics, viewing messages, and monitoring
- All scripts are executable and follow consistent patterns