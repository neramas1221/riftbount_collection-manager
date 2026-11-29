package com.cardapi.springboot.service;

import java.util.List;
import java.util.stream.Collectors;

import org.springframework.stereotype.Service;

import com.cardapi.springboot.dto.AlertTypesRequest;
import com.cardapi.springboot.dto.AlertTypesResponse;
import com.cardapi.springboot.entity.AlertTypes;
import com.cardapi.springboot.repository.AlertTypeRepository;

import lombok.RequiredArgsConstructor;

@Service
@RequiredArgsConstructor
public class AlertTypeService {
    private final AlertTypeRepository repository;

    public List<AlertTypesResponse> getAllAlertTypes() {
        return  repository.findAll().stream()
                .map(type -> new AlertTypesResponse(type.getId(), type.getEventType()))
                .collect(Collectors.toList());
            }
    
    public AlertTypesResponse createAlertType(AlertTypesRequest request) {
        AlertTypes existingType = repository.findByEventTypeIgnoreCase(request.getEventType()).orElse(null);
    
        if (existingType != null){
            return mapToResponse(existingType);
        }
        AlertTypes newAlertTypes = AlertTypes.builder()
                                    .eventType(request.getEventType())
                                    .build();
        AlertTypes savedAlertTypes = repository.save(newAlertTypes);

        return mapToResponse(savedAlertTypes);
    }

    private AlertTypesResponse mapToResponse(AlertTypes entity){
        return AlertTypesResponse.builder()
                .id(entity.getId())
                .type(entity.getEventType())
                .build();
    }
}
