PRAGMA foreign_keys = ON;
CREATE TABLE customers (
  customer_id TEXT PRIMARY KEY, customer_unique_id TEXT NOT NULL,
  city TEXT, state TEXT NOT NULL);
CREATE TABLE products (
  product_id TEXT PRIMARY KEY, category TEXT NOT NULL);
CREATE TABLE orders (
  order_id TEXT PRIMARY KEY, customer_id TEXT NOT NULL REFERENCES customers,
  status TEXT NOT NULL, purchased_at TEXT NOT NULL, delivered_at TEXT, estimated_at TEXT);
CREATE TABLE order_items (
  order_id TEXT NOT NULL REFERENCES orders, order_item_id INTEGER NOT NULL,
  product_id TEXT NOT NULL REFERENCES products, seller_id TEXT NOT NULL,
  price REAL NOT NULL, freight_value REAL NOT NULL,
  PRIMARY KEY (order_id, order_item_id));
CREATE TABLE payments (
  order_id TEXT NOT NULL REFERENCES orders, payment_sequential INTEGER NOT NULL,
  payment_type TEXT NOT NULL, installments INTEGER, payment_value REAL NOT NULL,
  PRIMARY KEY (order_id, payment_sequential));
CREATE TABLE reviews (
  review_id TEXT NOT NULL, order_id TEXT NOT NULL REFERENCES orders,
  score INTEGER NOT NULL, PRIMARY KEY (review_id, order_id));
CREATE INDEX idx_orders_customer ON orders(customer_id);
CREATE INDEX idx_items_product ON order_items(product_id);
CREATE INDEX idx_reviews_order ON reviews(order_id);
