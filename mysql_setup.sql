-- MySQL Database Setup for Eatzy Application
-- Run this script to create the database and tables

-- Create database if it doesn't exist
CREATE DATABASE IF NOT EXISTS eatzy_db;
USE eatzy_db;

-- Users table
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    phone VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Food spots table
CREATE TABLE IF NOT EXISTS food_spots (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    location VARCHAR(255) NOT NULL,
    cuisine_type VARCHAR(100),
    rating DECIMAL(3,2),
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Reviews table
CREATE TABLE IF NOT EXISTS reviews (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    food_spot_id INT,
    rating INT CHECK (rating >= 1 AND rating <= 5),
    comment TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (food_spot_id) REFERENCES food_spots(id) ON DELETE CASCADE
);

-- Favorites table
CREATE TABLE IF NOT EXISTS favorites (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    food_spot_id INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (food_spot_id) REFERENCES food_spots(id) ON DELETE CASCADE,
    UNIQUE KEY unique_favorite (user_id, food_spot_id)
);

-- Insert sample data
INSERT INTO food_spots (name, location, cuisine_type, rating, description) VALUES
('Taj Mahal Restaurant', 'Mumbai, Maharashtra', 'Indian', 4.5, 'Authentic Indian cuisine with royal ambiance'),
('Karim\'s', 'Delhi', 'Mughlai', 4.3, 'Famous for Mughlai delicacies since 1913'),
('Trishna', 'Mumbai, Maharashtra', 'Seafood', 4.7, 'Best seafood restaurant in India'),
('The Bombay Canteen', 'Mumbai, Maharashtra', 'Modern Indian', 4.4, 'Contemporary take on Indian street food'),
('Masque', 'Mumbai, Maharashtra', 'Multi-cuisine', 4.6, 'Fine dining with panoramic views');

-- Create indexes for better performance
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_food_spots_cuisine ON food_spots(cuisine_type);
CREATE INDEX idx_reviews_user ON reviews(user_id);
CREATE INDEX idx_reviews_spot ON reviews(food_spot_id);
CREATE INDEX idx_favorites_user ON favorites(user_id);