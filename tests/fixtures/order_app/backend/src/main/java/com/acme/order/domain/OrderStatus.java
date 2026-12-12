package com.acme.order.domain;

public enum OrderStatus {
    /** Waiting for a manager. */
    PENDING,
    /** Approved by a manager. */
    APPROVED,
    /** Cancelled before approval. */
    CANCELLED
}
