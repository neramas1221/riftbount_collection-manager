CREATE TABLE alert_types (
    id SERIAL PRIMARY key,
    event_type VARCHAR(20) UNIQUE NOT NULL
);

CREATE TABLE tracked_cards (
    id SERIAL PRIMARY KEY,
    all_cards_id INTEGER NOT NUll,
    alert_type_id INTEGER NOT NULL,
    target_price FLOAT NOT NULL,
    CONSTRAINT kf_all_card_id
        foreign key (all_cards_id)
        references all_cards(id),
    CONSTRAINT kf_alert_types
        foreign key (alert_type_id)
        references alert_types(id)
);