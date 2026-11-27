package org.example.service;

import org.springframework.stereotype.Service;
import java.math.BigDecimal;

@Service
public class CardPaymentProcessor implements PaymentProcessor {
    @Override
    public boolean process(BigDecimal amount) {
        // заглушка: в учебной реализации всегда успех
        System.out.println("[Payment] Оплата картой на сумму " + amount + " руб. — успех");
        return true;
    }

    @Override
    public String getMethod() { return "CARD"; }
}