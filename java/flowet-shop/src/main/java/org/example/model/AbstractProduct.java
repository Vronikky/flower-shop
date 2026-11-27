package org.example.model;

import jakarta.persistence.*;
import java.math.BigDecimal;

@Entity
@Inheritance(strategy = InheritanceType.JOINED)
@Table(name = "products")
public abstract class AbstractProduct {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false)
    private String name;

    @Column(nullable = false, precision = 10, scale = 2)
    private BigDecimal price;

    @Column(name = "category_id")
    private Long categoryId;                    // ← было String category

    @Column(name = "vat_rate", precision = 5, scale = 2)
    private BigDecimal vatRate = new BigDecimal("20.00");

    private String unit = "шт";

    @Column(name = "shelf_life_days")
    private Integer shelfLifeDays;              // ← общее для всех, включая цветы

    @Column(name = "is_active")
    private Boolean isActive = true;

    public AbstractProduct() {}

    public AbstractProduct(String name, BigDecimal price, Long categoryId) {
        this.name = name;
        this.price = price;
        this.categoryId = categoryId;
    }

    public Long getId() { return id; }
    public String getName() { return name; }
    public BigDecimal getPrice() { return price; }
    public Long getCategoryId() { return categoryId; }
    public BigDecimal getVatRate() { return vatRate; }
    public String getUnit() { return unit; }
    public Integer getShelfLifeDays() { return shelfLifeDays; }
    public Boolean getIsActive() { return isActive; }
    public void setId(Long id) { this.id = id; }
    public void setName(String name) { this.name = name; }
    public void setPrice(BigDecimal price) { this.price = price; }
    public void setCategoryId(Long categoryId) { this.categoryId = categoryId; }
    public void setVatRate(BigDecimal vatRate) { this.vatRate = vatRate; }
    public void setUnit(String unit) { this.unit = unit; }
    public void setShelfLifeDays(Integer shelfLifeDays) { this.shelfLifeDays = shelfLifeDays; }
    public void setIsActive(Boolean isActive) { this.isActive = isActive; }
}