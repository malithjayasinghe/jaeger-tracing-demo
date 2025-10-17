#!/usr/bin/env python3
"""
E-commerce Application with OpenTelemetry
Simulates a complete online shopping experience with comprehensive tracing
"""

import sys
import os
import time
import random
from datetime import datetime

# Add src to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from telemetry_config import get_default_config, TelemetryConfig


class EcommerceApp:
    """E-commerce application with full OpenTelemetry instrumentation"""
    
    def __init__(self):
        # Setup telemetry
        self.telemetry = get_default_config("ecommerce-app")
        self.tracer = self.telemetry.setup_tracing()
        
        # Mock data
        self.products = [
            {"id": 1, "name": "MacBook Pro M3", "price": 1999, "category": "electronics"},
            {"id": 2, "name": "iPhone 15 Pro", "price": 999, "category": "electronics"},
            {"id": 3, "name": "AirPods Pro", "price": 249, "category": "electronics"},
            {"id": 4, "name": "Organic Coffee Beans", "price": 24, "category": "food"},
            {"id": 5, "name": "Yoga Mat Premium", "price": 89, "category": "fitness"},
            {"id": 6, "name": "Running Shoes", "price": 159, "category": "fitness"},
            {"id": 7, "name": "Bluetooth Speaker", "price": 79, "category": "electronics"}
        ]
        
        self.users = [f"user_{i:03d}" for i in range(100, 120)]
        
    def search_products(self, user_id: str, query: str, category: str = None):
        """Product search with telemetry"""
        
        with self.tracer.start_as_current_span("product_search") as span:
            span.set_attributes({
                "user.id": user_id,
                "search.query": query,
                "search.category": category or "all",
                "search.timestamp": datetime.now().isoformat()
            })
            
            # Simulate search processing
            time.sleep(random.uniform(0.1, 0.3))
            
            # Database search simulation
            with self.tracer.start_as_current_span("database_search") as db_span:
                self.telemetry.add_db_attributes(
                    db_span, 
                    system="postgresql", 
                    name="products_db",
                    statement=f"SELECT * FROM products WHERE name ILIKE '%{query}%'"
                )
                time.sleep(random.uniform(0.05, 0.15))
                
                # Filter products
                results = [p for p in self.products if query.lower() in p["name"].lower()]
                if category:
                    results = [p for p in results if p["category"] == category]
                
                db_span.set_attribute("db.rows_returned", len(results))
            
            # Cache results
            with self.tracer.start_as_current_span("cache_search_results") as cache_span:
                cache_span.set_attributes({
                    "cache.type": "redis",
                    "cache.key": f"search:{user_id}:{query}",
                    "cache.ttl": 300
                })
                time.sleep(random.uniform(0.01, 0.03))
            
            span.set_attributes({
                "search.results_count": len(results),
                "search.duration_ms": random.randint(100, 400)
            })
            
            return results
    
    def add_to_cart(self, user_id: str, product_id: int, quantity: int = 1):
        """Add product to shopping cart"""
        
        with self.tracer.start_as_current_span("add_to_cart") as span:
            span.set_attributes({
                "user.id": user_id,
                "product.id": product_id,
                "cart.quantity": quantity
            })
            
            # Find product
            product = next((p for p in self.products if p["id"] == product_id), None)
            if not product:
                span.set_attribute("error.type", "ProductNotFound")
                raise ValueError(f"Product {product_id} not found")
            
            # Validate inventory
            with self.tracer.start_as_current_span("check_inventory") as inv_span:
                self.telemetry.add_db_attributes(
                    inv_span,
                    system="postgresql", 
                    name="inventory_db",
                    statement=f"SELECT stock FROM inventory WHERE product_id = {product_id}"
                )
                
                available_stock = random.randint(5, 50)
                inv_span.set_attribute("inventory.available", available_stock)
                
                if quantity > available_stock:
                    span.set_attribute("error.type", "InsufficientStock")
                    raise ValueError(f"Only {available_stock} items available")
                
                time.sleep(random.uniform(0.02, 0.06))
            
            # Update cart in database
            with self.tracer.start_as_current_span("update_cart_db") as cart_span:
                self.telemetry.add_db_attributes(
                    cart_span,
                    system="postgresql",
                    name="cart_db", 
                    statement=f"INSERT INTO cart_items (user_id, product_id, quantity) VALUES ('{user_id}', {product_id}, {quantity})"
                )
                time.sleep(random.uniform(0.03, 0.08))
            
            span.set_attributes({
                "cart.product_name": product["name"],
                "cart.item_price": product["price"],
                "cart.total_price": product["price"] * quantity
            })
            
            return {
                "product": product,
                "quantity": quantity,
                "subtotal": product["price"] * quantity
            }
    
    def process_checkout(self, user_id: str, cart_items: list, payment_method: str = "credit_card"):
        """Process order checkout with payment"""
        
        with self.tracer.start_as_current_span("checkout_process") as span:
            order_id = f"ORDER_{random.randint(10000, 99999)}"
            total_amount = sum(item["subtotal"] for item in cart_items)
            
            span.set_attributes({
                "user.id": user_id,
                "order.id": order_id,
                "order.total_amount": total_amount,
                "payment.method": payment_method,
                "order.items_count": len(cart_items)
            })
            
            # Validate order
            with self.tracer.start_as_current_span("validate_order") as val_span:
                val_span.set_attributes({
                    "validation.user_verified": True,
                    "validation.items_available": True,
                    "validation.payment_method_valid": True
                })
                time.sleep(random.uniform(0.05, 0.1))
            
            # Process payment (simulate potential failure)
            payment_success = random.random() > 0.1  # 90% success rate
            
            with self.tracer.start_as_current_span("payment_processing") as pay_span:
                pay_span.set_attributes({
                    "payment.gateway": "stripe",
                    "payment.amount": total_amount,
                    "payment.currency": "USD",
                    "payment.method": payment_method
                })
                
                time.sleep(random.uniform(0.2, 0.5))  # Payment processing delay
                
                if payment_success:
                    transaction_id = f"txn_{random.randint(100000, 999999)}"
                    pay_span.set_attributes({
                        "payment.status": "success",
                        "payment.transaction_id": transaction_id
                    })
                else:
                    error = Exception("Payment declined by bank")
                    self.telemetry.add_error_attributes(pay_span, error)
                    pay_span.set_attribute("payment.status", "failed")
                    span.set_attribute("order.status", "payment_failed")
                    raise error
            
            # Create order record
            with self.tracer.start_as_current_span("create_order") as order_span:
                self.telemetry.add_db_attributes(
                    order_span,
                    system="postgresql",
                    name="orders_db",
                    statement=f"INSERT INTO orders (id, user_id, total_amount, status) VALUES ('{order_id}', '{user_id}', {total_amount}, 'confirmed')"
                )
                time.sleep(random.uniform(0.03, 0.08))
            
            # Send confirmation email
            with self.tracer.start_as_current_span("send_confirmation") as email_span:
                email_span.set_attributes({
                    "email.service": "sendgrid",
                    "email.template": "order_confirmation",
                    "email.recipient": f"{user_id}@example.com",
                    "email.order_id": order_id
                })
                time.sleep(random.uniform(0.05, 0.1))
            
            # Update inventory
            with self.tracer.start_as_current_span("update_inventory") as inv_span:
                for item in cart_items:
                    inv_span.add_event(f"Reduced inventory for product {item['product']['id']}")
                time.sleep(random.uniform(0.02, 0.05))
            
            span.set_attributes({
                "order.status": "confirmed",
                "order.processing_time_ms": random.randint(500, 1200)
            })
            
            return {
                "order_id": order_id,
                "status": "confirmed",
                "total_amount": total_amount,
                "transaction_id": transaction_id if payment_success else None
            }
    
    def simulate_user_journey(self, user_id: str):
        """Simulate a complete user shopping journey"""
        
        with self.tracer.start_as_current_span("user_shopping_journey") as span:
            span.set_attributes({
                "user.id": user_id,
                "session.id": f"session_{random.randint(1000, 9999)}",
                "user.journey": "browse_search_purchase"
            })
            
            try:
                # 1. Search for products
                search_queries = ["MacBook", "iPhone", "coffee", "fitness", "bluetooth"]
                query = random.choice(search_queries)
                
                print(f"👤 {user_id}: Searching for '{query}'")
                results = self.search_products(user_id, query)
                print(f"   Found {len(results)} products")
                
                if not results:
                    span.set_attribute("journey.outcome", "no_results")
                    return
                
                # 2. Add items to cart
                cart_items = []
                num_items = random.randint(1, 3)
                
                for _ in range(num_items):
                    product = random.choice(results)
                    quantity = random.randint(1, 2)
                    
                    print(f"   🛒 Adding {quantity}x {product['name']} to cart")
                    cart_item = self.add_to_cart(user_id, product["id"], quantity)
                    cart_items.append(cart_item)
                
                # 3. Process checkout (70% of users complete purchase)
                if random.random() > 0.3:
                    print(f"   💳 Processing checkout for {len(cart_items)} items")
                    order = self.process_checkout(user_id, cart_items)
                    print(f"   ✅ Order {order['order_id']} confirmed - ${order['total_amount']}")
                    span.set_attribute("journey.outcome", "purchase_completed")
                else:
                    print(f"   👋 {user_id}: Abandoned cart")
                    span.set_attribute("journey.outcome", "cart_abandoned")
                
            except Exception as e:
                print(f"   ❌ {user_id}: Error - {e}")
                self.telemetry.add_error_attributes(span, e)
                span.set_attribute("journey.outcome", "error")


def main():
    """Run e-commerce application simulation"""
    
    print("🛒 E-commerce Application with OpenTelemetry")
    print("=" * 50)
    
    app = EcommerceApp()
    
    # Simulate multiple user journeys
    num_users = 8
    print(f"🎭 Simulating {num_users} user shopping journeys...")
    
    for i in range(num_users):
        user_id = random.choice(app.users)
        
        try:
            app.simulate_user_journey(user_id)
            
            # Add delay between users
            time.sleep(random.uniform(1, 3))
            
        except Exception as e:
            print(f"❌ User journey failed: {e}")
    
    print("\n" + "=" * 50)
    print("✅ E-commerce simulation complete!")
    print("🌐 View traces at: http://localhost:16686")
    print("🔍 Service: ecommerce-app")


if __name__ == "__main__":
    main()