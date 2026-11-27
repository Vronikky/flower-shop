package org.example.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.example.model.Order;

public interface OrderRepository extends JpaRepository<Order, Long> {
}