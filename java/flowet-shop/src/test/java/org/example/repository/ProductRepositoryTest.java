package org.example.repository;

import org.example.model.AbstractProduct;
import org.example.model.CutFlower;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.orm.jpa.DataJpaTest;
import org.springframework.boot.test.autoconfigure.orm.jpa.TestEntityManager;

import java.math.BigDecimal;

import static org.assertj.core.api.Assertions.assertThat;

@DataJpaTest
class ProductRepositoryTest {

    @Autowired
    private TestEntityManager entityManager;

    @Autowired
    private ProductRepository productRepository;

    @Test
    void findById_whenProductSaved_returnsProduct() {
        CutFlower flower = new CutFlower(
                "Роза",                       // name
                new BigDecimal("250.00"),     // price
                1L,                           // categoryId (Long!) — id категории "Срезанные цветы"
                60,                           // stemLengthCm
                5,                            // shelfLifeDays (Integer!) — 5 дней
                "Red"                         // variety
        );
        AbstractProduct saved = entityManager.persistAndFlush(flower);

        var found = productRepository.findById(saved.getId());

        assertThat(found).isPresent();
        assertThat(found.get().getName()).isEqualTo("Роза");
        assertThat(found.get().getPrice()).isEqualByComparingTo("250.00");
    }
}