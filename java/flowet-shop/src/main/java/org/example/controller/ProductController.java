package org.example.controller;

import org.springframework.web.bind.annotation.*;
import org.example.model.AbstractProduct;
import org.example.repository.ProductRepository;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/products")
public class ProductController {

    private final ProductRepository productRepository;

    public ProductController(ProductRepository productRepository) {
        this.productRepository = productRepository;
    }

    @GetMapping
    public List<Map<String, Object>> list() {
        return productRepository.findAll().stream()
                .map(p -> Map.of(
                        "id", p.getId(),
                        "name", p.getName(),
                        "price", p.getPrice(),
                        "category", p.getCategory() == null ? "" : p.getCategory()
                ))
                .toList();
    }
}