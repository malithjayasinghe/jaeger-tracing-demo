"""
OpenTelemetry Configuration and Setup
Provides reusable telemetry configuration for all applications
"""

import os
from typing import Optional
from opentelemetry import trace, metrics
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.sdk.resources import Resource, SERVICE_NAME, SERVICE_VERSION
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.semconv.trace import SpanAttributes


class TelemetryConfig:
    """Centralized OpenTelemetry configuration"""
    
    def __init__(
        self,
        service_name: str,
        service_version: str = "1.0.0",
        jaeger_endpoint: str = "http://localhost:4318",
        environment: str = "development"
    ):
        self.service_name = service_name
        self.service_version = service_version
        self.jaeger_endpoint = jaeger_endpoint
        self.environment = environment
        self.tracer: Optional[trace.Tracer] = None
        
    def setup_tracing(self) -> trace.Tracer:
        """Configure OpenTelemetry tracing"""
        
        # Create resource with service information
        resource = Resource.create({
            SERVICE_NAME: self.service_name,
            SERVICE_VERSION: self.service_version,
            "service.environment": self.environment,
            "service.team": "telemetry-team",
            "deployment.platform": "docker",
        })
        
        # Configure tracing provider
        trace.set_tracer_provider(TracerProvider(resource=resource))
        tracer_provider = trace.get_tracer_provider()
        
        # OTLP Span Exporter to Jaeger
        span_exporter = OTLPSpanExporter(
            endpoint=f"{self.jaeger_endpoint}/v1/traces",
            timeout=30
        )
        
        # Add span processor
        span_processor = BatchSpanProcessor(span_exporter)
        tracer_provider.add_span_processor(span_processor)
        
        # Get tracer
        self.tracer = trace.get_tracer(__name__)
        
        print(f"🔧 Telemetry configured for: {self.service_name}")
        print(f"📊 Endpoint: {self.jaeger_endpoint}")
        print(f"🌍 Environment: {self.environment}")
        
        return self.tracer
    
    def create_span(
        self, 
        operation_name: str, 
        attributes: Optional[dict] = None
    ):
        """Create a new span with common attributes"""
        
        if not self.tracer:
            raise ValueError("Tracing not configured. Call setup_tracing() first.")
            
        span = self.tracer.start_span(operation_name)
        
        # Add common attributes
        if attributes:
            for key, value in attributes.items():
                span.set_attribute(key, value)
                
        return span
    
    @staticmethod
    def add_http_attributes(span, method: str, url: str, status_code: int):
        """Add HTTP-specific attributes to span"""
        span.set_attributes({
            SpanAttributes.HTTP_METHOD: method,
            SpanAttributes.HTTP_URL: url,
            SpanAttributes.HTTP_STATUS_CODE: status_code
        })
    
    @staticmethod 
    def add_db_attributes(span, system: str, name: str, statement: str = None):
        """Add database-specific attributes to span"""
        span.set_attributes({
            SpanAttributes.DB_SYSTEM: system,
            SpanAttributes.DB_NAME: name
        })
        
        if statement:
            span.set_attribute(SpanAttributes.DB_STATEMENT, statement)
    
    @staticmethod
    def add_error_attributes(span, error: Exception):
        """Add error information to span"""
        span.set_attributes({
            "error.type": error.__class__.__name__,
            "error.message": str(error)
        })
        span.record_exception(error)


def get_default_config(service_name: str) -> TelemetryConfig:
    """Get default telemetry configuration"""
    
    return TelemetryConfig(
        service_name=service_name,
        service_version=os.getenv("SERVICE_VERSION", "1.0.0"),
        jaeger_endpoint=os.getenv("JAEGER_ENDPOINT", "http://localhost:4318"),
        environment=os.getenv("ENVIRONMENT", "development")
    )