package org.example.model;

import jakarta.persistence.Entity;
import jakarta.persistence.Table;
import java.math.BigDecimal;

@Entity
@Table(name = "garden_products")
public class GardenProduct extends AbstractProduct {

    private Double volumeLiters;
    private String usage;

    public GardenProduct() {}

    public GardenProduct(String name, BigDecimal price, String category,
                         Double volumeLiters, String usage) {
        super(name, price, category);
        this.volumeLiters = volumeLiters;
        this.usage = usage;
    }

    public Double getVolumeLiters() { return volumeLiters; }
    public String getUsage() { return usage; }
    public void setVolumeLiters(Double volumeLiters) { this.volumeLiters = volumeLiters; }
    public void setUsage(String usage) { this.usage = usage; }
}