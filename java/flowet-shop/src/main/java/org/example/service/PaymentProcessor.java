package org.example.service;

import java.math.BigDecimal;

public interface PaymentProcessor {
    boolean process(BigDecimal amount);
    String getMethod();
}
