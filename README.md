# Jaeger Telemetry Project

A comprehensive project for setting up Jaeger tracing and publishing OpenTelemetry data.

## 🎯 Features

- **Easy Jaeger Setup**: One-command Docker deployment
- **Multiple Telemetry Publishers**: Different sample applications
- **OpenTelemetry Integration**: Full observability stack
- **Real-world Examples**: Microservices, web apps, and batch jobs

## 🚀 Quick Start

### 1. Start Jaeger
```bash
./scripts/start-jaeger.sh
```

### 2. Run Sample Applications
```bash
# E-commerce application
python examples/ecommerce_app.py

# Microservices simulation  
python examples/microservices_demo.py

# Batch processing job
python examples/batch_processor.py
```

### 3. View Traces
Open [http://localhost:16686](http://localhost:16686) in your browser

## 📁 Project Structure

```
jaeger-telemetry-project/
├── README.md                    # This file
├── requirements.txt             # Python dependencies
├── docker-compose.yml          # Jaeger deployment
├── scripts/                    # Utility scripts
│   ├── start-jaeger.sh         # Start Jaeger
│   ├── stop-jaeger.sh          # Stop Jaeger
│   └── setup-env.sh            # Environment setup
├── examples/                   # Sample applications
│   ├── ecommerce_app.py        # E-commerce telemetry
│   ├── microservices_demo.py   # Microservices simulation
│   ├── batch_processor.py      # Batch job telemetry
│   └── simple_web_app.py       # Basic web application
├── src/                        # Core telemetry utilities
│   ├── __init__.py
│   ├── telemetry_config.py     # OpenTelemetry setup
│   ├── trace_publishers.py     # Trace publishing utilities
│   └── demo_data.py           # Mock data generators
└── tests/                      # Test files
    └── test_telemetry.py       # Telemetry tests
```

## 🛠️ Requirements

- Python 3.8+
- Docker & Docker Compose
- macOS/Linux/Windows

## 📊 Sample Applications

### E-commerce Application
Simulates online shopping with:
- Product searches
- Shopping cart operations  
- Payment processing
- Order fulfillment

### Microservices Demo
Multi-service architecture with:
- API Gateway
- User Service
- Product Service
- Order Service
- Notification Service

### Batch Processor
Background job simulation:
- Data processing pipelines
- ETL operations
- Report generation

## 🔧 Configuration

Edit `src/telemetry_config.py` to customize:
- Service names
- Sampling rates
- Export endpoints
- Resource attributes

## 📈 Observability

The project provides comprehensive observability with:
- **Distributed Tracing**: End-to-end request flows
- **Performance Metrics**: Response times and throughput  
- **Error Tracking**: Exception and error monitoring
- **Service Maps**: Visual service dependencies

## 🎓 Learning Resources

- [OpenTelemetry Documentation](https://opentelemetry.io/)
- [Jaeger Documentation](https://www.jaegertracing.io/)
- [Distributed Tracing Guide](https://opentelemetry.io/docs/concepts/observability-primer/)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Add your telemetry examples
4. Submit a pull request

## 📝 License

MIT License - see LICENSE file for details

---

Happy Tracing! 🕵️‍♂️✨