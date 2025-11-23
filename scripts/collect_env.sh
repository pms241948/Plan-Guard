#!/bin/bash

# collect_env.sh
# Collects server environment status for Plan-Guard analysis

OUTPUT_DIR="env_output"
mkdir -p $OUTPUT_DIR

echo "Collecting Docker containers..."
docker ps -a --format "table {{.ID}}\t{{.Names}}\t{{.Image}}\t{{.Status}}\t{{.Ports}}" > $OUTPUT_DIR/docker_ps.txt

echo "Collecting Network Ports..."
# Try ss, fallback to netstat if ss not available
if command -v ss &> /dev/null; then
    ss -tulnp > $OUTPUT_DIR/ports.txt
else
    netstat -tulnp > $OUTPUT_DIR/ports.txt
fi

echo "Collecting Docker Networks..."
docker network ls > $OUTPUT_DIR/docker_networks.txt

echo "Collection complete. Data saved to $OUTPUT_DIR/"
echo "Now run: python scripts/build_env_xlsx.py"
