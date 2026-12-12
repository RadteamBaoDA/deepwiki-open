package com.acme.order.domain;

import jakarta.persistence.*;

@Entity
@Table(name = "orders")
public class Order {
    @Id
    @GeneratedValue
    private Long id;

    @Column(name = "customer_name")
    private String customerName;

    private int quantity;

    private long total;

    @Enumerated(EnumType.STRING)
    private OrderStatus status = OrderStatus.PENDING;

    protected Order() {
    }

    public Order(String customerName, int quantity) {
        this.customerName = customerName;
        this.quantity = quantity;
    }

    public Long getId() { return id; }
    public int getQuantity() { return quantity; }
    public OrderStatus getStatus() { return status; }

    public void setTotal(long total) {
        this.total = total;
    }
}
