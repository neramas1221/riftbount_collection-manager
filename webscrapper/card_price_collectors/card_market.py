import requests
import card_price_collectors.config as cfg

def _get_card_market_data(url: str, file_name: str):
    with requests.get(url=url, stream=True) as r:
        r.raise_for_status()
        with open(file_name, "wb") as f:
            for chunk in r.iter_content(8192):
                f.write(chunk)


def get_card_market_data():
    for url, file_name in cfg.card_market_data:
        _get_card_market_data(url, file_name)


def _update_card_price(id: int, price: float):
    try:
        response = requests.patch(f"{cfg.base_url}/api/all-card/{id}/card-price", params={"cardPrice": price})
        response.raise_for_status()
    except (requests.HTTPError, requests.exceptions.RequestException) as e:
        print(f"failed to create price for cardId: {id}")


def update_card_price(id: int, price: float):
    _update_card_price(id, price)


def populate_historic_prices(payload: dict):
    _populate_historic_prices(payload)


def _populate_historic_prices(payload: dict):
    try:
        response = requests.post(f"{cfg.base_url}/api/historic-price", json=payload)
        response.raise_for_status()
    except (requests.HTTPError, requests.exceptions.RequestException) as e:
        print(f"failed to create price for dict: {dict}")


if __name__ == "__main":
    get_card_market_data()