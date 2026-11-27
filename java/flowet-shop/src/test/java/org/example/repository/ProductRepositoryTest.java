package org.example.repository;

import org.example.model.AbstractProduct;
import org.example.model.CutFlower;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.jdbc.AutoConfigureTestDatabase;
import org.springframework.boot.test.autoconfigure.orm.jpa.DataJpaTest;
import org.springframework.boot.test.autoconfigure.orm.jpa.TestEntityManager;

import java.math.BigDecimal;

import static org.assertj.core.api.Assertions.assertThat;

@DataJpaTest
@AutoConfigureTestDatabase(replace = AutoConfigureTestDatabase.Replace.NONE)
class ProductRepositoryTest {

    @Autowired private TestEntityManager entityManager;
    @Autowired private ProductRepository productRepository;

    @Test
    void findById_whenProductSaved_returnsProduct() {
        CutFlower flower = new CutFlower(
                "Роза", new BigDecimal("250.00"),
                1L, 60, 5, "Red"
        );
        AbstractProduct saved = entityManager.persistAndFlush(flower);

        var found = productRepository.findById(saved.getId());

        assertThat(found).isPresent();
        assertThat(found.get().getName()).isEqualTo("Роза");
        assertThat(found.get().getPrice()).isEqualByComparingTo("250.00");
    }
}