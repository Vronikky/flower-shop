package org.example.controller;

import org.springframework.web.bind.annotation.*;
import org.example.model.AbstractProduct;
import org.example.repository.ProductRepository;

import java.util.LinkedHashMap;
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
                .map(p -> {
                    Map<String, Object> m = new LinkedHashMap<>();
                    m.put("id", p.getId());
                    m.put("name", p.getName());
                    m.put("price", p.getPrice());
                    m.put("category", p.getCategory() == null ? "" : p.getCategory());
                    return m;
                })
                .toList();
    }
}