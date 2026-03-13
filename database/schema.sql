
CREATE DATABASE farmer_marketplace;

CREATE TABLE farmers(
id INT AUTO_INCREMENT PRIMARY KEY,
name VARCHAR(100),
phone VARCHAR(20),
email VARCHAR(100),
password VARCHAR(100)
);

CREATE TABLE products(
id INT AUTO_INCREMENT PRIMARY KEY,
name VARCHAR(100),
price FLOAT,
quantity INT
);

CREATE TABLE orders(
id INT AUTO_INCREMENT PRIMARY KEY,
product_id INT,
quantity INT,
status VARCHAR(50)
);
