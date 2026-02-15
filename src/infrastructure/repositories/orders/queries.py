GET_BY_ID = """
SELECT id, total_amount, paid_amount, payment_status, created_at, updated_at
FROM orders
WHERE id = :order_id
"""

GET_ITEMS_BY_ORDER_ID = """
SELECT id, order_id, quantity, price, created_at, updated_at
FROM order_items
WHERE order_id = :order_id
"""

INSERT = """
INSERT INTO orders (total_amount, paid_amount, payment_status, created_at, updated_at)
VALUES (:total_amount, :paid_amount, :payment_status, :created_at, :updated_at)
RETURNING id, total_amount, paid_amount, payment_status, created_at, updated_at
"""

UPDATE = """
UPDATE orders
SET total_amount = :total_amount, paid_amount = :paid_amount, payment_status = :payment_status, updated_at = :updated_at
WHERE id = :id
"""

INSERT_ITEM = """
INSERT INTO order_items (order_id, quantity, price, created_at, updated_at)
VALUES (:order_id, :quantity, :price, :created_at, :updated_at)
RETURNING id, order_id, quantity, price, created_at, updated_at
"""
