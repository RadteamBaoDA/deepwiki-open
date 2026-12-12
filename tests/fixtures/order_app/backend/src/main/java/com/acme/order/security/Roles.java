package com.acme.order.security;

/**
 * Role names used in @PreAuthorize expressions.
 */
public final class Roles {
    public static final String SALES = "SALES";
    public static final String MANAGER = "MANAGER";

    private Roles() {
    }
}
