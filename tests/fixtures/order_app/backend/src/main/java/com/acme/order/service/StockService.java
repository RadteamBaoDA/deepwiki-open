package com.acme.order.service;

import java.util.concurrent.atomic.AtomicInteger;
import org.springframework.stereotype.Service;

@Service
public class StockService {
    private final AtomicInteger available = new AtomicInteger(100);

    public boolean hasStock(int quantity) {
        return available.get() >= quantity;
    }
}
