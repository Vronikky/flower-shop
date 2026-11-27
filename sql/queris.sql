-- Проверочные запросы для отчёта

-- 1. Все таблицы созданы?
SELECT table_name FROM information_schema.tables
WHERE table_schema = 'public' ORDER BY table_name;

-- 2. Товары с остатками
SELECT p.id, p.name, p.price, p.shelf_life_days,
       COALESCE(SUM(i.quantity), 0) AS stock
FROM products p
LEFT JOIN inventory i ON i.product_id = p.id
GROUP BY p.id, p.name, p.price, p.shelf_life_days
ORDER BY p.id;

-- 3. Позиции к списанию (ближайшие 2 дня)
SELECT p.name, i.quantity, i.expiry_date,
       (i.expiry_date - CURRENT_DATE) AS days_left
FROM inventory i
JOIN products p ON p.id = i.product_id
WHERE i.expiry_date IS NOT NULL
  AND i.expiry_date <= CURRENT_DATE + INTERVAL '2 days';

-- 4. Все заказы
SELECT id, user_id, status, total_amount, created_at
FROM orders ORDER BY id;

-- 5. Детали последнего заказа
SELECT o.id, o.status, p.name, oi.quantity, oi.unit_price
FROM orders o
JOIN order_items oi ON oi.order_id = o.id
JOIN products p ON p.id = oi.product_id
WHERE o.id = (SELECT MAX(id) FROM orders);

-- 6. Платежи
SELECT * FROM payments ORDER BY id;

-- 7. Проверка индекса (доказательство O(log n))
EXPLAIN ANALYZE
SELECT * FROM inventory
WHERE expiry_date <= CURRENT_DATE + INTERVAL '2 days';
-- Ожидаемо: Index Scan using idx_inventory_expiry