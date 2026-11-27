package org.example.model;

import jakarta.persistence.Entity;
import jakarta.persistence.Table;
import java.math.BigDecimal;
import java.time.LocalDate;

@Entity
@Table(name = "cut_flowers")
public class CutFlower extends AbstractProduct {

    private Integer stemLengthCm;
    private LocalDate expiryDate;
    private String variety;

    public CutFlower() {}

    public CutFlower(String name, BigDecimal price, Long categoryId,
                     Integer stemLengthCm, Integer shelfLifeDays, String variety) {
        super(name, price, categoryId);
        this.stemLengthCm = stemLengthCm;
        setShelfLifeDays(shelfLifeDays);
        this.variety = variety;
    }

    public Integer getStemLengthCm() { return stemLengthCm; }
    public LocalDate getExpiryDate() { return expiryDate; }
    public String getVariety() { return variety; }
    public void setStemLengthCm(Integer stemLengthCm) { this.stemLengthCm = stemLengthCm; }
    public void setExpiryDate(LocalDate expiryDate) { this.expiryDate = expiryDate; }
    public void setVariety(String variety) { this.variety = variety; }
}