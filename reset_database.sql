-- PostgreSQL ke liye complete reset script
-- Pehle database drop karo
DROP DATABASE IF EXISTS ecommerce_db;

-- Naya database create karo
CREATE DATABASE ecommerce_db;

-- Naye database mein connect karo
\c ecommerce_db;

-- Tables create karo
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    phone VARCHAR(20) UNIQUE NOT NULL,
    password TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    description TEXT,
    price NUMERIC(10,2) NOT NULL,
    stock INT NOT NULL DEFAULT 0,
    category VARCHAR(100),
    brand VARCHAR(100)
);

CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    user_id INT NOT NULL,
    total_amount NUMERIC(10,2) NOT NULL,
    status VARCHAR(50) DEFAULT 'Pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE TABLE order_items (
    id SERIAL PRIMARY KEY,
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    price NUMERIC(10,2) NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(id),
    FOREIGN KEY (product_id) REFERENCES products(id)
);

-- Sample user (password: 123456)
INSERT INTO users (name, email, phone, password) VALUES 
('Demo User', 'demo@demo.com', '9876543210', '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92');

-- Sample products
INSERT INTO products (name, description, price, stock, category, brand) VALUES
('Apple iPhone 15 Pro Max', 'Latest smartphone with A17 chip', 159900, 50, 'Electronics', 'Apple'),
('Samsung Galaxy S24 Ultra', 'Premium Android phone with AI', 129999, 45, 'Electronics', 'Samsung'),
('Sony WH-1000XM5', 'Best noise cancellation headphones', 29990, 100, 'Electronics', 'Sony'),
('MacBook Pro M3', 'Apple laptop with M3 chip', 169900, 30, 'Electronics', 'Apple'),
('Nike Air Max', 'Comfortable running shoes', 9999, 200, 'Fashion', 'Nike'),
('Adidas Ultraboost', 'Energy returning shoes', 15999, 180, 'Fashion', 'Adidas'),
('Levis 501 Jeans', 'Original denim jeans', 3999, 300, 'Fashion', 'Levis'),
('Dyson V15 Vacuum', 'Cordless vacuum with laser', 49990, 40, 'Home', 'Dyson'),
('Instant Pot Duo', '7-in-1 pressure cooker', 8999, 150, 'Home', 'Instant Pot'),
('Philips Air Fryer', 'Healthy frying with less oil', 10999, 120, 'Home', 'Philips');

-- Verify data
SELECT 'Users count: ' || COUNT(*) FROM users;
SELECT 'Products count: ' || COUNT(*) FROM products;

\echo '============================================='
\echo 'Database setup completed successfully!'
\echo 'Demo Login:'
\echo 'Phone: 9876543210'
\echo 'Password: 123456'
\echo '============================================='