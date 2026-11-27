package org.example.service;

import org.example.model.AbstractProduct;
import org.example.repository.OrderRepository;
import org.example.repository.ProductRepository;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;

import java.math.BigDecimal;
import java.util.List;
import java.util.Optional;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
class OrderServiceImplTest {

    @Mock private OrderRepository orderRepository;
    @Mock private ProductRepository productRepository;
    @Mock private PaymentProcessor paymentProcessor;

    @InjectMocks private OrderServiceImpl orderService;

    @Test
    void createOrder_whenProductNotFound_throwsException() {
        when(productRepository.findById(99L)).thenReturn(Optional.empty());

        IllegalArgumentException ex = assertThrows(
                IllegalArgumentException.class,
                () -> orderService.createOrder(
                        1L, "COURIER", "адрес", List.of(99L), List.of(1))
        );
        assertTrue(ex.getMessage().contains("99"));
    }

    @Test
    void createOrder_whenQuantityIsZero_throwsException() {
        AbstractProduct p = mock(AbstractProduct.class);
        when(p.getId()).thenReturn(1L);
        when(p.getPrice()).thenReturn(new BigDecimal("250.00"));
        when(productRepository.findById(1L)).thenReturn(Optional.of(p));

        assertThrows(IllegalArgumentException.class,
                () -> orderService.createOrder(
                        1L, "COURIER", "адрес", List.of(1L), List.of(0)));
    }

    @Test
    void createOrder_whenSizesMismatch_throwsException() {
        assertThrows(IllegalArgumentException.class,
                () -> orderService.createOrder(
                        1L, "COURIER", "адрес", List.of(1L, 2L), List.of(1)));
    }
}