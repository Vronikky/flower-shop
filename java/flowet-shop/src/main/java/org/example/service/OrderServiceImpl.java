package org.example.service;

import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.example.model.*;
import org.example.repository.OrderRepository;
import org.example.repository.ProductRepository;

import java.math.BigDecimal;
import java.util.List;

@Service
public class OrderServiceImpl implements OrderService {

    private final OrderRepository orderRepository;
    private final ProductRepository productRepository;
    private final PaymentProcessor paymentProcessor;

    public OrderServiceImpl(OrderRepository orderRepository,
                            ProductRepository productRepository,
                            PaymentProcessor paymentProcessor) {
        this.orderRepository = orderRepository;
        this.productRepository = productRepository;
        this.paymentProcessor = paymentProcessor;
    }

    @Override
    @Transactional
    public Order createOrder(Long userId, String deliveryType, String address,
                             List<Long> productIds, List<Integer> quantities) {
        if (productIds.size() != quantities.size()) {
            throw new IllegalArgumentException("Размеры списков не совпадают");
        }

        Order order = new Order();
        order.setUserId(userId);
        order.setDeliveryType(deliveryType);
        order.setDeliveryAddress(address);

        BigDecimal total = BigDecimal.ZERO;

        for (int i = 0; i < productIds.size(); i++) {
            Long productId = productIds.get(i);   // ← эффективно финальна
            int qty = quantities.get(i);

            AbstractProduct p = productRepository.findById(productId)
                    .orElseThrow(() -> new IllegalArgumentException(
                            "Товар не найден: " + productId));

            if (qty <= 0) {
                throw new IllegalArgumentException("Некорректное количество");
            }

            OrderItem item = new OrderItem(p.getId(), qty, p.getPrice());
            order.addItem(item);
            total = total.add(p.getPrice().multiply(BigDecimal.valueOf(qty)));
        }

        order.setTotalAmount(total);
        System.out.println("[Order] Создание заказа для пользователя " + userId
                + ", сумма: " + total);
        return orderRepository.save(order);
    }

    @Override
    @Transactional
    public Order payOrder(Long orderId) {
        Order order = orderRepository.findById(orderId)
                .orElseThrow(() -> new IllegalArgumentException("Заказ не найден"));
        if (order.getStatus() != OrderStatus.CREATED) {
            throw new IllegalStateException("Оплата возможна только из статуса CREATED");
        }
        if (!paymentProcessor.process(order.getTotalAmount())) {
            throw new IllegalStateException("Оплата не прошла");
        }
        order.setStatus(OrderStatus.PAID);
        System.out.println("[Order] Статус заказа " + orderId + ": CREATED → PAID");
        return orderRepository.save(order);
    }

    @Override
    @Transactional
    public Order completeOrder(Long orderId) {
        Order order = orderRepository.findById(orderId)
                .orElseThrow(() -> new IllegalArgumentException("Заказ не найден"));
        if (order.getStatus() != OrderStatus.PAID
                && order.getStatus() != OrderStatus.ASSEMBLED) {
            throw new IllegalStateException("Нельзя завершить заказ в статусе " + order.getStatus());
        }
        order.setStatus(OrderStatus.COMPLETED);
        System.out.println("[Order] Статус заказа " + orderId + ": COMPLETED");
        return orderRepository.save(order);
    }

    @Override
    @Transactional
    public Order cancelOrder(Long orderId) {
        Order order = orderRepository.findById(orderId)
                .orElseThrow(() -> new IllegalArgumentException("Заказ не найден"));
        if (order.getStatus() == OrderStatus.COMPLETED) {
            throw new IllegalStateException("Нельзя отменить выполненный заказ");
        }
        order.setStatus(OrderStatus.CANCELLED);
        return orderRepository.save(order);
    }
}