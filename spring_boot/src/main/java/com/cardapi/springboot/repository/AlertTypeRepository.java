package com.cardapi.springboot.repository;

import java.util.Optional;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import com.cardapi.springboot.entity.AlertTypes;

@Repository 
public interface AlertTypeRepository extends JpaRepository<AlertTypes, Integer>{
    Optional<AlertTypes> findByEventType(String event);
    Optional<AlertTypes> findByEventTypeIgnoreCase(String event);
}
