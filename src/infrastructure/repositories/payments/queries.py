GET_BY_ID = """
SELECT id, order_id, amount, payment_type, status, bank_payment_id, created_at, updated_at
FROM payments
WHERE id = :payment_id
"""

GET_BY_ORDER_ID = """
SELECT id, order_id, amount, payment_type, status, bank_payment_id, created_at, updated_at
FROM payments
WHERE order_id = :order_id
ORDER BY created_at
"""

UPSERT = """
INSERT INTO payments (id, order_id, amount, payment_type, status, bank_payment_id, created_at, updated_at)
VALUES (
    COALESCE(NULLIF(:id, 0), nextval('payments_id_seq'::regclass)),
    :order_id, :amount, :payment_type, :status, :bank_payment_id, :created_at, :updated_at
)
ON CONFLICT (id) DO UPDATE SET
    amount = EXCLUDED.amount,
    payment_type = EXCLUDED.payment_type,
    status = EXCLUDED.status,
    bank_payment_id = EXCLUDED.bank_payment_id,
    updated_at = EXCLUDED.updated_at
RETURNING id, order_id, amount, payment_type, status, bank_payment_id, created_at, updated_at
"""
