# Docker Application Deployment

## Project Overview

This project demonstrates how to build a Docker image and run a containerized application using Docker. The application runs on **port 5000**.

## Docker Commands and Execution

### 1. Navigate to Downloads

```bash
cd Downloads
```

Moves into the Downloads directory.

### 2. Navigate to Project Directory

```bash
cd project
```

Moves into the project folder containing the Dockerfile.

### 3. List Project Files

```bash
ls
```

Displays all files and folders in the current directory.

### 4. Build Docker Image

```bash
docker build -t fit:latest .
```

Builds a Docker image named `fit` with the `latest` tag using the Dockerfile in the current directory.

### 5. Check Docker Images

```bash
docker images
```

Displays all locally available Docker images.

### 6. Run Docker Container

```bash
docker run -d -p 5000:5000 fit:latest
```

Runs the application in detached mode and maps host port 5000 to container port 5000.

### 7. Check Container Logs

```bash
docker logs <container_id>
```

Displays application logs to check whether the application started successfully.

To get the container ID:

```bash
docker ps
```

## Application Running

Once the container starts successfully, open your browser and access:

[**http://localhost:5000**](http://localhost:5000)

The application will be accessible on port **5000**.

## Verify Application Status

```bash
docker ps
```

Checks whether the Docker container is running.

## Stop the Container

```bash
docker stop <container_id>
```

Stops the running Docker container.

## Technologies Used

- Docker
- Dockerfile
- Python / Flask (if applicable)
- Containerization
