-- Drop existing tables if they exist
DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS users;

-- Create database
CREATE DATABASE IF NOT EXISTS ecommerce_db;

-- Users table with phone number
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(150) UNIQUE,
    phone VARCHAR(20) UNIQUE,
    password TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Products table
CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(200),
    description TEXT,
    price NUMERIC(10,2),
    stock INT,
    image_url TEXT
);

-- Orders table
CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    user_id INT,
    total_amount NUMERIC(10,2),
    status VARCHAR(50) DEFAULT 'Pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- Order Items table
CREATE TABLE order_items (
    id SERIAL PRIMARY KEY,
    order_id INT,
    product_id INT,
    quantity INT,
    price NUMERIC(10,2),
    FOREIGN KEY (order_id) REFERENCES orders(id),
    FOREIGN KEY (product_id) REFERENCES products(id)
);

-- Insert sample users
INSERT INTO users (name, email, phone, password) VALUES 
('John Doe', 'john@example.com', '9876543210', 'password123'),
('Jane Smith', 'jane@example.com', '9876543211', 'password456');

-- Insert sample products
INSERT INTO products (name, description, price, stock, image_url) VALUES 
('Premium Wireless Headphones', 'High-quality wireless headphones with noise cancellation', 2999.00, 50, NULL),
('Smart Watch Pro', 'Advanced smartwatch with health tracking', 4999.00, 30, NULL),
('Ultra HD 4K Camera', 'Professional 4K camera with 20MP sensor', 24999.00, 15, NULL),
('Gaming Laptop', 'High-performance gaming laptop with RTX 3060', 89999.00, 10, NULL),
('Noise Cancelling Earbuds', 'True wireless earbuds with active noise cancellation', 3999.00, 100, NULL);

-- Insert sample orders for user 1
INSERT INTO orders (user_id, total_amount, status) VALUES 
(1, 5998.00, 'Delivered'),
(1, 89999.00, 'Processing'),
(1, 3999.00, 'Pending');

-- Insert sample order items
INSERT INTO order_items (order_id, product_id, quantity, price) VALUES 
(1, 1, 2, 2999.00),
(2, 4, 1, 89999.00),
(3, 5, 1, 3999.00);