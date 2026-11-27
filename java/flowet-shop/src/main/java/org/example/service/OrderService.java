package org.example.service;

import org.example.model.Order;
import java.util.List;

public interface OrderService {
    Order createOrder(Long userId, String deliveryType, String address,
                      List<Long> productIds, List<Integer> quantities);
    Order payOrder(Long orderId);
    Order completeOrder(Long orderId);
    Order cancelOrder(Long orderId);
}
