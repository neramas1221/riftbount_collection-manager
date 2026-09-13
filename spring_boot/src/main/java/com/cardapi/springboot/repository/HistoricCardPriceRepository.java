package com.cardapi.springboot.repository;

import java.util.List;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import com.cardapi.springboot.entity.HistoricPrices;

@Repository
public interface HistoricCardPriceRepository extends JpaRepository<HistoricPrices, Integer> {
    List<HistoricPrices> findByCardId_Id(int cardId);
}
