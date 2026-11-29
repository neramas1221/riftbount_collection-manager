package com.cardapi.springboot.entity;

import jakarta.persistence.*;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;

@Entity 
@Table(name="alert_types")
@Getter
@Setter 
@NoArgsConstructor 
@AllArgsConstructor 
@Builder
public class AlertTypes {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Integer id;

    @Column(name = "event_type", nullable = false, unique = true, length = 20)
    private String eventType;
}
