#!/bin/bash
# Start Jaeger and telemetry infrastructure

set -e

echo "🚀 Starting Jaeger Telemetry Infrastructure..."
echo "================================================"

# Create config directory if it doesn't exist
mkdir -p config/grafana/provisioning

# Create sampling strategies config
cat > config/sampling_strategies.json << EOF
{
  "default_strategy": {
    "type": "probabilistic",
    "param": 1.0
  },
  "per_service_strategies": [
    {
      "service": "ecommerce-app",
      "type": "probabilistic",
      "param": 1.0
    },
    {
      "service": "microservices-demo",
      "type": "probabilistic", 
      "param": 1.0
    }
  ]
}
EOF

# Start Jaeger
echo "📊 Starting Jaeger..."
docker-compose up -d jaeger

# Wait for Jaeger to be ready
echo "⏳ Waiting for Jaeger to start..."
sleep 5

# Check if Jaeger is running
if curl -f http://localhost:16686 > /dev/null 2>&1; then
    echo "✅ Jaeger is running!"
    echo "🌐 Jaeger UI: http://localhost:16686"
    echo "📡 OTLP HTTP: http://localhost:4318"  
    echo "📡 OTLP gRPC: http://localhost:4317"
else
    echo "❌ Failed to start Jaeger"
    exit 1
fi

# Optional: Start metrics stack
if [ "$1" = "--with-metrics" ]; then
    echo "📈 Starting Prometheus and Grafana..."
    docker-compose --profile metrics up -d
    echo "📊 Prometheus: http://localhost:9090"
    echo "📈 Grafana: http://localhost:3000 (admin/admin)"
fi

echo ""
echo "🎯 Next Steps:"
echo "1. Install Python dependencies: pip install -r requirements.txt"
echo "2. Run example applications: python examples/ecommerce_app.py"  
echo "3. View traces at: http://localhost:16686"
echo ""
echo "Happy tracing! 🕵️‍♂️✨"