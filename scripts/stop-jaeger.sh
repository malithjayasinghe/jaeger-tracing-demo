#!/bin/bash
# Stop Jaeger and cleanup telemetry infrastructure

set -e

echo "🛑 Stopping Jaeger Telemetry Infrastructure..."
echo "=============================================="

# Stop all services
docker-compose down

# Optional: Remove volumes
if [ "$1" = "--clean" ]; then
    echo "🧹 Cleaning up volumes..."
    docker-compose down -v
    docker system prune -f
fi

echo "✅ Jaeger telemetry infrastructure stopped"
echo "💡 Use './scripts/start-jaeger.sh' to restart"