package com.cardapi.springboot.dto;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;

@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class TrackedCardResponse {
    private Integer id;
    private Integer cardId;
    private Integer alertType;
    private float targetPrice;
}
