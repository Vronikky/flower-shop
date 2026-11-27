package org.example.controller;

import org.springframework.web.bind.annotation.*;
import org.example.model.Order;
import org.example.service.OrderService;

import java.util.List;

@RestController
@RequestMapping("/api/orders")
public class OrderController {

    private final OrderService orderService;

    public OrderController(OrderService orderService) {
        this.orderService = orderService;
    }

    public record CreateOrderRequest(
            Long userId,
            String deliveryType,
            String deliveryAddress,
            List<OrderItemRequest> items
    ) {}

    public record OrderItemRequest(Long productId, Integer quantity) {}

    @PostMapping
    public Order create(@RequestBody CreateOrderRequest req) {
        if (req.items() == null || req.items().isEmpty()) {
            throw new IllegalArgumentException("Список товаров пуст");
        }
        List<Long> ids = req.items().stream().map(OrderItemRequest::productId).toList();
        List<Integer> qty = req.items().stream().map(OrderItemRequest::quantity).toList();
        return orderService.createOrder(
                req.userId(), req.deliveryType(), req.deliveryAddress(), ids, qty);
    }

    @PostMapping("/{id}/pay")
    public Order pay(@PathVariable Long id) { return orderService.payOrder(id); }

    @PostMapping("/{id}/complete")
    public Order complete(@PathVariable Long id) { return orderService.completeOrder(id); }

    @PostMapping("/{id}/cancel")
    public Order cancel(@PathVariable Long id) { return orderService.cancelOrder(id); }
}