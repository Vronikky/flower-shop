-- Тестовые данные

INSERT INTO roles (name) VALUES
    ('CLIENT'), ('FLORIST'), ('CASHIER'), ('ADMIN');

INSERT INTO users (first_name, last_name, phone, email, password_hash, role_id) VALUES
    ('Иван',   'Петров',    '+79001234567', 'ivan@example.com',  'hash1', 1),
    ('Мария',  'Сидорова',  '+79007654321', 'maria@example.com', 'hash2', 1),
    ('Пётр',   'Флористов', '+79001112233', 'petr@shop.ru',      'hash3', 2);

INSERT INTO employees (user_id, position, hire_date, salary) VALUES
    (3, 'Флорист', '2023-03-01', 65000.00);

INSERT INTO categories (name) VALUES
    ('Срезанные цветы'), ('Грунты'), ('Инвентарь');

INSERT INTO products (category_id, name, price, unit, shelf_life_days) VALUES
    (1, 'Роза красная 60 см',   250.00, 'шт', 5),
    (1, 'Тюльпан жёлтый',       150.00, 'шт', 3),
    (1, 'Гортензия белая',      480.00, 'шт', 7),
    (2, 'Грунт универсал 10 л', 350.00, 'шт', NULL),
    (3, 'Лопата штыковая',      690.00, 'шт', NULL);

INSERT INTO cut_flowers (id, stem_length_cm, variety) VALUES
 (1, 60, 'Red Naomi'),
 (2, 40, 'Yellow'),
 (3, 50, 'White');

INSERT INTO garden_products (id, volume_liters, usage_purpose) VALUES
 (4, 10.0, 'Универсальный грунт'),
 (5, NULL, 'Садовый инвентарь');

INSERT INTO suppliers (name, inn, contact_person, phone) VALUES
    ('ООО «ЦветОпт»', '7701234567', 'Сергей Иванов', '+74951234567');

INSERT INTO inventory (product_id, warehouse_location, quantity, expiry_date) VALUES
    (1, 'Торговый зал', 120, CURRENT_DATE + 4),
    (2, 'Торговый зал',  40, CURRENT_DATE + 1),
    (3, 'Теплица',       15, CURRENT_DATE + 6),
    (4, 'Склад',         25, NULL),
    (5, 'Склад',         10, NULL);