package com.cardapi.springboot.repository;

import java.util.Optional;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.JpaSpecificationExecutor;
import org.springframework.stereotype.Repository;

import com.cardapi.springboot.entity.TrackedCards;

@Repository
public interface TrackedCardRepository extends JpaRepository<TrackedCards, Integer>, JpaSpecificationExecutor<TrackedCards>{
    Optional<TrackedCards> findByAllCard_Id(Integer allCardId);
}
