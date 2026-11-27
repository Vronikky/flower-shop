package org.example.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.example.model.AbstractProduct;

public interface ProductRepository extends JpaRepository<AbstractProduct, Long> {
}