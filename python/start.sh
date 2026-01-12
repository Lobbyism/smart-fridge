#!/bin/bash

# Stop Docker Compose
echo "Stopping Docker Compose..."
docker-compose -p dagster down

# Start messaging service first
echo "Building and starting messaging service..."
docker-compose -p dagster up -d --no-deps --build messaging

# Start dagster service next
echo "Building and starting dagster service..."
docker-compose -p dagster up -d --no-deps --build dagster

echo "Building and starting API service..."
docker-compose -p dagster up -d --no-deps --build api

echo "All services started."
