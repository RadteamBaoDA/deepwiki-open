CREATE TABLE orders (
    id BIGINT PRIMARY KEY,
    customer_name VARCHAR(30) NOT NULL,
    quantity INT,
    total BIGINT,
    status VARCHAR(20) DEFAULT 'PENDING'
);

COMMENT ON TABLE orders IS 'Đơn hàng';
COMMENT ON COLUMN orders.customer_name IS 'Tên khách hàng';
