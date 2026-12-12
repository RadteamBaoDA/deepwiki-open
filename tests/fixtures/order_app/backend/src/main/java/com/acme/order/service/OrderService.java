package com.acme.order.service;

import com.acme.order.api.CreateOrderRequest;
import com.acme.order.domain.Order;
import com.acme.order.domain.OrderRepository;
import com.acme.order.domain.OrderStatus;
import java.util.List;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
public class OrderService {
    private static final long UNIT_PRICE = 1000;

    private final OrderRepository orderRepository;
    private final StockService stockService;
    private final NotificationService notificationService;

    public OrderService(OrderRepository orderRepository, StockService stockService,
                        NotificationService notificationService) {
        this.orderRepository = orderRepository;
        this.stockService = stockService;
        this.notificationService = notificationService;
    }

    @Transactional
    public Order create(CreateOrderRequest request) {
        Order order = new Order(request.getCustomerName(), request.getQuantity());
        order.setTotal(request.getQuantity() * UNIT_PRICE);
        return orderRepository.save(order);
    }

    @Transactional
    public void approve(Long id) {
        Order order = orderRepository.findById(id).orElseThrow();
        if (order.getStatus() != OrderStatus.PENDING) {
            throw new IllegalStateException("Only pending orders can be approved");
        }
        if (!stockService.hasStock(order.getQuantity())) {
            throw new IllegalStateException("Insufficient stock for this order");
        }
        orderRepository.markApproved(id);
        notificationService.notifyApproved(order);
    }

    public List<Order> list(String keyword) {
        return orderRepository.findAll();
    }
}
