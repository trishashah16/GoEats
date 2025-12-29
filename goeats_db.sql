CREATE DATABASE goeats_db;
USE goeats_db;
CREATE TABLE IF NOT EXISTS users (
    username VARCHAR(50) PRIMARY KEY,
    password VARCHAR(100) NOT NULL,
    user_type ENUM('Customer', 'Admin') NOT NULL
);
CREATE TABLE IF NOT EXISTS menu_items (
    item_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    price DECIMAL(10, 2) NOT NULL,
    category VARCHAR(50) NOT NULL,
    image VARCHAR(255),
    is_gluten_free BOOLEAN DEFAULT FALSE,
    is_lactose_free BOOLEAN DEFAULT FALSE,
    is_sugar_free BOOLEAN DEFAULT FALSE,
    is_available BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE orders (
    order_id INT AUTO_INCREMENT PRIMARY KEY,
    item_name VARCHAR(255),
    quantity INT,
    price DECIMAL(10,2),
    allergy_info VARCHAR(255),
    coupon_code VARCHAR(50),
    order_type VARCHAR(50),
    preorder_time VARCHAR(20),
    order_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE bills (
    id INT AUTO_INCREMENT PRIMARY KEY,
    items TEXT,
    subtotal FLOAT,
    discount FLOAT,
    cgst FLOAT,
    sgst FLOAT,
    service_charge FLOAT,
    tip_percentage FLOAT,
    tip_amount FLOAT,
    total_amount FLOAT,
    split_people INT,
    per_person_amount FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
SELECT * FROM menu_items;
INSERT INTO menu_items (name, description, price, category, image, is_gluten_free, is_lactose_free, is_sugar_free) VALUES
("Croissants", "Buttery and flaky croissants perfect for a light snack.", 150, "Snacks", "croissants.png", FALSE, FALSE, FALSE ),
("Garlic Bread", "Golden and crispy bread stuffed with rich garlicky, cheesy filling.", 190, "Snacks", "garlic_bread.png", FALSE, FALSE, FALSE ),
("Tandoori Momos", "Juicy momos tossed in a smoky, spicy tandoori sauce.", 250, "Snacks", "tandoori_momos.png", FALSE, FALSE, FALSE ),
("Jalapeno Cheese Popper", "Crispy popper stuffed with spicy jalapeno and melted cheese.", 200, "Snacks", "jalapeno_cheese_popper.png", FALSE, FALSE, FALSE ),
("Loaded Nachos", "Crispy nacho chips loaded with beans, guac and salsa. Gluten Free", 200, "Healthy Picks", "loaded_nachos.png", TRUE, FALSE, FALSE),
("Avocado Toast", "Gluten Free Sourdough bread topped with rich and creamy guacamole.", 250, "Healthy Picks", "avocado_toast.png", TRUE, FALSE, FALSE),
("Sourdough Sandwich", "Exotic veggies and pesto sauce stuffed between Gluten free sourdough bread.", 300, "Sandwiches", "sourdough_sandwich.png", TRUE, FALSE, FALSE),
("Paneer Sandwich", "Tandoori paneer, veggies and mint sauce stuffed between Bread.", 300, "Sandwiches", "paneer_sandwich.png", FALSE, FALSE, FALSE ),
("Margherita Pizza", "Gluten Free Fresh sourdough base topped with Pomodoro sauce, Mozzarella cheese and basil", 400, "Pizza", "margherita_pizza.png", TRUE, FALSE, FALSE),
("Pesto Pizza", "Fresh base topped with Basil Pesto sauce, Mozzarella cheese and cherry tomato", 400, "Pizza", "pesto_pizza.png", TRUE, FALSE, FALSE),
("Americano", "Sugar free and Lactose Free Strong and smooth classic espresso diluted with hot water.", 180, "Hot Beverages", "americano.png", FALSE, TRUE, TRUE),
("Cappuccino", "A creamy espresso-based coffee topped with steamed milk and milk foam.", 220, "Hot Beverages", "cappuccino.png", FALSE, FALSE, FALSE),
("Iced Americano", "Sugar free and Lactose Free Strong and smooth classic espresso diluted with cold water.", 200, "Cold Beverages", "iced_americano.png", FALSE, TRUE, TRUE),
("Vietnamese Iced Coffee", "Strong brewed coffee meets condensed milk over Ice cubes.", 250, "Cold Beverages", "vietnamese_iced_coffee.png", FALSE, FALSE, FALSE),
("Cold Coffee", "A chilled coffee made with Espresso, Milk, and vanilla cream.", 290, "Cold Beverages", "cold_coffee.png", FALSE, FALSE, FALSE),
("Tiramisu", "Sugar free coffee dessert made with lady fingers dipped in coffee and layers of cream.", 250, "Desserts", "tiramisu.png", FALSE, FALSE, TRUE),
("Nutella Cheesecake Slice", "New York cheesecake slice topped with Nutella and hazelnut.", 300, "Desserts", "nutella_cheesecake_slice.png", FALSE, FALSE, FALSE);

SELECT * FROM menu_items;
SELECT * FROM users;
SELECT * FROM bills ORDER BY created_at DESC LIMIT 5;
SELECT id, items, subtotal, discount, total_amount, created_at
FROM bills
ORDER BY created_at DESC
LIMIT 5;
SELECT order_id, item_name, allergy_info
FROM orders
WHERE allergy_info IS NOT NULL;
SELECT id, tip_percentage, split_people
FROM bills
WHERE tip_percentage IS NOT NULL AND split_people IS NOT NULL;
SELECT * FROM bills;
SELECT * FROM users;
SELECT * FROM menu_items;
SELECT * FROM orders;






