# Analytics API

FastAPI-based analytics service.

## Docker Configuration

### Build the Docker Image

```bash
docker build -t analytics-api .
```

### Run the Container

```bash
docker run -p 8000:8000 analytics-api
```

### Run with Environment Variables

```bash
docker run -p 8000:8000 -e PORT=8000 -e HOST=0.0.0.0 analytics-api
```

### Test the API

```bash
# Test root endpoint
curl http://localhost:8000/

# Test items endpoint
curl http://localhost:8000/items/1?q=test
```

### Useful Docker Commands

```bash
# List running containers
docker ps

# Stop a container
docker stop <container_id>

# View container logs
docker logs <container_id>

# Remove unused images
docker image prune
```

## Local Development

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Locally

```bash
uvicorn src.main:app --reload
```
