from card_price_collectors.card_market import get_card_market_data, update_card_price, populate_historic_prices
from card_price_collectors.match_prices import match_cards
import card_price_collectors.config as config
import datetime


def populate_prices(card_id: int, price: float):
    update_card_price(card_id, price)


def price_creater():
    get_card_market_data()
    card_data = match_cards(config.base_url, config.card_market_data[0][1], config.card_market_data[1][1])
    historic_card_payload = {}
    for card in card_data:
        card_price = 0.0 if card["avg30"] is None else card["avg30"]
        historic_card_payload["cardId"] = card["all_card_id"]
        historic_card_payload["recordDate"] = datetime.date.today().isoformat()
        historic_card_payload["cardPrice"] = 0.0 if card["avg"] is None else card["avg"]
        historic_card_payload["avg7D"] = 0.0 if card["avg7"] is None else card["avg7"]
        historic_card_payload["avg30"] = 0.0 if card["avg30"] is None else card["avg30"]
        historic_card_payload["trend"] = 0.0 if card["trend"] is None else card["trend"]
        populate_prices(card["all_card_id"], card_price)
        populate_historic_prices(historic_card_payload)


if __name__ == "__main__":
    price_creater()