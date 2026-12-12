package com.acme.order.api;

import com.acme.order.domain.Order;
import com.acme.order.service.OrderService;
import jakarta.validation.Valid;
import java.util.List;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/orders")
public class OrderController {
    private final OrderService orderService;

    public OrderController(OrderService orderService) {
        this.orderService = orderService;
    }

    @GetMapping
    public List<Order> list(@RequestParam(defaultValue = "") String keyword) {
        return orderService.list(keyword);
    }

    @PostMapping
    @PreAuthorize("hasRole('SALES')")
    public Order create(@Valid @RequestBody CreateOrderRequest request) {
        return orderService.create(request);
    }

    @PostMapping("/{id}/approve")
    @PreAuthorize("hasRole('MANAGER')")
    public void approve(@PathVariable Long id) {
        orderService.approve(id);
    }
}
