-- Схема БД: Розничная торговля цветами и садовыми товарами
-- psql -f schema.sql

-- 1. Роли пользователей
CREATE TABLE roles (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) NOT NULL UNIQUE
);

-- 2. Пользователи (клиенты и сотрудники)
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    phone VARCHAR(20) UNIQUE,
    email VARCHAR(255) UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    bonus_points NUMERIC(10,2) DEFAULT 0,
    role_id INT REFERENCES roles(id)
);

-- 3. Сотрудники
CREATE TABLE employees (
    user_id INT PRIMARY KEY REFERENCES users(id),
    position VARCHAR(100) NOT NULL,
    hire_date DATE NOT NULL,
    salary NUMERIC(12,2)
);

-- 4. Категории (дерево)
CREATE TABLE categories (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    parent_id INT REFERENCES categories(id)
);

-- 5. Товары
CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    category_id INT REFERENCES categories(id),
    name VARCHAR(200) NOT NULL,
    price NUMERIC(10,2) NOT NULL CHECK (price >= 0),
    vat_rate NUMERIC(5,2) DEFAULT 20.00,
    unit VARCHAR(20) DEFAULT 'шт',
    shelf_life_days INT,
    is_active BOOLEAN DEFAULT TRUE
);

-- 6. Поставщики
CREATE TABLE suppliers (
    id SERIAL PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    inn VARCHAR(12) UNIQUE,
    contact_person VARCHAR(150),
    phone VARCHAR(20)
);

-- 7. Заказы клиентов
CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id),
    status VARCHAR(30) NOT NULL DEFAULT 'CREATED',
    delivery_type VARCHAR(20) NOT NULL,
    delivery_address TEXT,
    total_amount NUMERIC(12,2) NOT NULL DEFAULT 0,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- 8. Позиции заказов
CREATE TABLE order_items (
    id SERIAL PRIMARY KEY,
    order_id INT NOT NULL REFERENCES orders(id) ON DELETE CASCADE,
    product_id INT NOT NULL REFERENCES products(id),
    quantity INT NOT NULL CHECK (quantity > 0),
    unit_price NUMERIC(10,2) NOT NULL,
    discount NUMERIC(5,2) DEFAULT 0
);

-- 9. Платежи
CREATE TABLE payments (
    id SERIAL PRIMARY KEY,
    order_id INT NOT NULL REFERENCES orders(id),
    amount NUMERIC(12,2) NOT NULL,
    method VARCHAR(20) NOT NULL,
    status VARCHAR(20) NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- 10. Заказы поставщикам
CREATE TABLE supply_orders (
    id SERIAL PRIMARY KEY,
    supplier_id INT NOT NULL REFERENCES suppliers(id),
    status VARCHAR(30) NOT NULL DEFAULT 'DRAFT',
    order_date DATE NOT NULL,
    total_amount NUMERIC(12,2) DEFAULT 0
);

-- 11. Позиции заказов поставщикам
CREATE TABLE supply_items (
    id SERIAL PRIMARY KEY,
    supply_order_id INT NOT NULL REFERENCES supply_orders(id) ON DELETE CASCADE,
    product_id INT NOT NULL REFERENCES products(id),
    quantity INT NOT NULL,
    purchase_price NUMERIC(10,2) NOT NULL
);

-- 12. Складские остатки
CREATE TABLE inventory (
    id SERIAL PRIMARY KEY,
    product_id INT NOT NULL REFERENCES products(id),
    warehouse_location VARCHAR(100) NOT NULL,
    quantity INT NOT NULL DEFAULT 0 CHECK (quantity >= 0),
    reserved_quantity INT NOT NULL DEFAULT 0,
    expiry_date DATE,
    UNIQUE (product_id, warehouse_location, expiry_date)
);

-- 13. Списания
CREATE TABLE write_offs (
    id SERIAL PRIMARY KEY,
    product_id INT NOT NULL REFERENCES products(id),
    employee_id INT NOT NULL REFERENCES employees(user_id),
    quantity INT NOT NULL CHECK (quantity > 0),
    reason VARCHAR(100) NOT NULL,
    write_off_date DATE NOT NULL DEFAULT CURRENT_DATE
);

-- 14. Отзывы
CREATE TABLE reviews (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id),
    product_id INT REFERENCES products(id),
    rating INT CHECK (rating BETWEEN 1 AND 5),
    comment TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Индексы для алгоритмов
CREATE INDEX idx_inventory_expiry ON inventory(expiry_date);
CREATE INDEX idx_orders_status ON orders(status);
CREATE INDEX idx_order_items_order ON order_items(order_id);

-- Таблицы для JOINED-наследования (AbstractProduct → CutFlower / GardenProduct)
CREATE TABLE cut_flowers (
    id BIGINT PRIMARY KEY REFERENCES products(id) ON DELETE CASCADE,
    stem_length_cm INT,
    variety VARCHAR(100)
);

CREATE TABLE garden_products (
    id BIGINT PRIMARY KEY REFERENCES products(id) ON DELETE CASCADE,
    volume_liters DOUBLE PRECISION,
    usage_purpose VARCHAR(200)
);