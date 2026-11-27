package org.example.model;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.Table;
import java.math.BigDecimal;

@Entity
@Table(name = "garden_products")
public class GardenProduct extends AbstractProduct {

    private Double volumeLiters;

    @Column(name = "usage_purpose")
    private String usagePurpose;

    public GardenProduct() {}

    public GardenProduct(String name, BigDecimal price, Long categoryId,
                         Double volumeLiters, String usagePurpose) {
        super(name, price, categoryId);
        this.volumeLiters = volumeLiters;
        this.usagePurpose = usagePurpose;
    }

    public Double getVolumeLiters() { return volumeLiters; }
    public String getUsagePurpose() { return usagePurpose; }
    public void setVolumeLiters(Double volumeLiters) { this.volumeLiters = volumeLiters; }
    public void setUsagePurpose(String usagePurpose) { this.usagePurpose = usagePurpose; }
}