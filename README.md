# Database Services

This project contains Docker Compose configurations for PostgreSQL, MongoDB, and Redis services, along with Python health check scripts.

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

## Usage

### Start Individual Services

```bash
# PostgreSQL
docker-compose -f docker-compose-postgres.yaml up

# MongoDB
docker-compose -f docker-compose-mongo.yaml up

# Redis
docker-compose -f docker-compose-redis.yaml up
```

### Start All Services

```bash
docker-compose -f docker-compose-postgres.yaml -f docker-compose-mongo.yaml -f docker-compose-redis.yaml up
```

### Stop Services

```bash
# Individual
docker-compose -f docker-compose-postgres.yaml down
docker-compose -f docker-compose-mongo.yaml down
docker-compose -f docker-compose-redis.yaml down

# All
docker-compose -f docker-compose-postgres.yaml -f docker-compose-mongo.yaml -f docker-compose-redis.yaml down
```

## Health Checks

Python scripts to verify service availability:

### Setup
```bash
pip install psycopg2-binary pymongo redis
```

### Check Services
```bash
python check_postgres.py    # Prints SUCCESS or FAILED
python check_mongo.py       # Prints SUCCESS or FAILED
python check_redis.py       # Prints SUCCESS or FAILED
```

## Files

- `docker-compose-postgres.yaml` - PostgreSQL service
- `docker-compose-mongo.yaml` - MongoDB service
- `docker-compose-redis.yaml` - Redis service
- `check_postgres.py` - PostgreSQL health check
- `check_mongo.py` - MongoDB health check
- `check_redis.py` - Redis health check