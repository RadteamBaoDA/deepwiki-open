package com.acme.order.service;

import static org.junit.jupiter.api.Assertions.assertThrows;

import org.junit.jupiter.api.Test;

class OrderServiceTest {
    private final OrderService orderService = TestOrders.serviceWithEmptyStock();

    @Test
    void shouldRejectWhenStockEmpty() {
        assertThrows(IllegalStateException.class, () -> orderService.approve(1L));
    }
}
