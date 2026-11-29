package com.cardapi.springboot.service;

import java.util.List;
import java.util.Optional;
import java.util.stream.Collectors;

import org.springframework.stereotype.Service;

import com.cardapi.springboot.dto.TrackedCardRequest;
import com.cardapi.springboot.dto.TrackedCardResponse;
import com.cardapi.springboot.entity.AlertTypes;
import com.cardapi.springboot.entity.AllCard;
import com.cardapi.springboot.entity.TrackedCards;
import com.cardapi.springboot.repository.AlertTypeRepository;
import com.cardapi.springboot.repository.AllCardRepository;
import com.cardapi.springboot.repository.TrackedCardRepository;

import lombok.RequiredArgsConstructor;

@Service 
@RequiredArgsConstructor 
public class TrackedCardService {
    private final TrackedCardRepository repository;
    private final AllCardRepository allCardRepository;
    private final AlertTypeRepository alertTypeRepository;

    public List<TrackedCardResponse> getAllTrackedCards(){
        return repository.findAll().stream()
                .map(this::mapToResponse)
                .collect(Collectors.toList());
    }

    public TrackedCardResponse createTrackedCard(TrackedCardRequest request){
        Optional<TrackedCards> exists = repository.findByAllCard_Id(request.getCardId());

        if (exists.isPresent()){
            return mapToResponse(exists.get());
        }

        AllCard card = allCardRepository.findById(request.getCardId()).orElseThrow();
        AlertTypes alertType = alertTypeRepository.findById(request.getAlertType()).orElseThrow();
        TrackedCards newTrackedCard = TrackedCards.builder()
                                        .allCard(card)
                                        .alertTypes(alertType)
                                        .targetPrice(request.getTargetPrice())
                                        .build();

        TrackedCards savedCard = repository.save(newTrackedCard);

        return mapToResponse(savedCard);
    } 

    public void deleteTrackedCard(int id){
        repository.deleteById(id);
    }

    private TrackedCardResponse mapToResponse(TrackedCards card){
        return new TrackedCardResponse(
            card.getId(),
            card.getAllCard().getId(),
            card.getAlertTypes().getId(),
            card.getTargetPrice()
        );
    }
}
