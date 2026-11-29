import requests
import urllib
import re
import populators.config as cfg


def _populate_card(card: dict):
    try:
        res = requests.post(f"{cfg.card_api_url}/all-card", json=card)
        res.raise_for_status()
        return res.json()
    except requests.exceptions.HTTPError as e:
        print(f"Error: {e}")
        raise
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        raise


def _populate_type(card_type: str):
    try:
        payload = {"type": card_type}
        res = requests.post(f"{cfg.card_api_url}/card-types", json=payload)
        res.raise_for_status()
    except requests.exceptions.HTTPError as e:
        print(f"HTTP error occurred: {e}")
        raise
    except requests.exceptions.RequestException as e:
        print(f"Request error occurred: {e}")
        raise


def _populate_sets(set_name: str, card_count: int, card_market_id: list[int]):
    try:
        payload = {"setName": set_name, "totalCollectorNum": card_count, "cardMarketId": card_market_id}
        res = requests.post(f"{cfg.card_api_url}/card-sets", json=payload)
        res.raise_for_status()
    except requests.exceptions.HTTPError as e:
        print(f"HTTP error occurred: {e}")
        raise
    except requests.exceptions.RequestException as e:
        print(f"Request error occurred: {e}")
        raise


def _get_cardset(card_set_name: str):
    try:
        if card_set_name == "Proving Grounds":
            card_set_name = "Origins: Proving Grounds"
        res = requests.get(f"{cfg.card_api_url}/card-sets/{card_set_name}")
        res.raise_for_status()
        return res.json()
    except requests.exceptions.HTTPError as e:
        print(f"Error: {e}")
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")


def _get_cardtype(card_type: str):
    try:
        res = requests.get(f"{cfg.card_api_url}/card-types/{card_type}")
        res.raise_for_status()
        return res.json()
    except requests.exceptions.HTTPError as e:
        print(f"Error: {e}")
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")


def _get_cardcolour(card_colour: list[str]):
    def _combine_domain(domain_list):
        domain = "-".join(domain_list)
        return urllib.parse.quote(domain, safe='')
    if len(card_colour) > 1:
        colour_str = _combine_domain(card_colour)
    else:
        colour_str = card_colour[0]

    try:
        res = requests.get(f"{cfg.card_api_url}/card-colour/{colour_str}/id")
        res.raise_for_status()
        return res.json()
    except requests.exceptions.HTTPError as e:
        print(f"Error: {e}")
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")


def _get_supertype(super_type: str):
    try:
        res = requests.get(f"{cfg.card_api_url}/super-types/name/{super_type}")
        res.raise_for_status()
        return res.json()
    except requests.exceptions.HTTPError as e:
        print(f"Error: {e}")
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")


def _get_rarity(card_rarity: str):
    try:
        res = requests.get(f"{cfg.card_api_url}/card-raritys/{card_rarity}")
        res.raise_for_status()
        return res.json()
    except requests.exceptions.HTTPError as e:
        print(f"Error: {e}")
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")


def _ensure_sets_exist(all_cards: list[dict]):
    """Creates any CardSet this data references but you don't have yet. Safe to call for
    sets you already have too -- createCardSet() matches by name and no-ops if found."""
    known_names = {s["setName"] for s in requests.get(f"{cfg.card_api_url}/card-sets").json()}

    cards_by_set: dict[str, list[dict]] = {}
    for c in all_cards:
        cards_by_set.setdefault(c["set"]["value"]["label"], []).append(c)

    for set_name, cards_in_set in cards_by_set.items():
        if set_name in known_names:
            continue
        _populate_sets(set_name, len(cards_in_set), [])


def _scrape_riot_web(cards: list[dict]):
    for c in cards:
        try:
            match = re.search(r'\d+([a-z*]+)/', c["publicCode"])
            suffix = match.group(1) if match else None
            
            is_showcase = c["rarity"]["value"]["label"] == "Showcase"
            is_alternative = suffix is not None and suffix != '*' and is_showcase
            is_signature = suffix == '*' and is_showcase
            
            superType_label = c.get("superType", [{}])[0].get("label")

            # Tokens (e.g. "UNL-T01") have no "/denominator" at all, so split("/")[-1] would
            # grab the whole string and crash on int(). A tolerant regex just finds nothing
            # and denominator stays None, which naturally makes is_over_numbered False.
            denominator_match = re.search(r'/(\d+)$', c["publicCode"])
            denominator = int(denominator_match.group(1)) if denominator_match else None
            is_over_numbered = denominator is not None and suffix is None and int(c["collectorNumber"]) > denominator

            # Riot's data sometimes omits cardType entirely -- fall back to "Unknown" so the
            # card still has a real cardType id and can be bulk-fixed later, instead of sending
            # null into a primitive int field and getting a 400.
            card_type_label = c["cardType"]["type"][0]["label"] if c["cardType"]["type"] else "Unknown"
            tags_list = c["tags"]["tags"] if c.get("tags") else []

            # Legends: "name" is just the title (e.g. "Agony's Embrace") -- the champion's own
            # name only shows up as the lone entry in tags, and has to be prepended by hand.
            # Everything else: "name" is the short call-name (e.g. "Jayce"), and "subtitle" (when
            # present) is the title to append -- both produce the same "Name, Title" shape.
            if card_type_label == "Legend" and len(tags_list) == 1:
                card_name = f"{tags_list[0]}, {c['name']}"
            elif c.get("subtitle"):
                card_name = f"{c['name']}, {c['subtitle']}"
            else:
                card_name = c["name"]

            payload = {"cardName": card_name,
                    "cardSet": _get_cardset(c["set"]["value"]["label"]),
                    "isOverNumbered": is_over_numbered,
                    "isAlternative": int(is_alternative),
                    "cardType": _get_cardtype(card_type_label),
                    "cardColour": _get_cardcolour([v["label"] for v in c["domain"]["values"]] or ["Colorless"]),
                    "isToken": 0,
                    "collectorNumber": str(c["collectorNumber"]),
                    "cardPrice": 0.0,
                    "energy": int(c["energy"]["value"]["label"]) if c.get("energy") else None,
                    "might": int(c["might"]["value"]["label"]) if c.get("might") else None,
                    "power": int(c["power"]["value"]["label"]) if c.get("power") else None,
                    "subType": c["tags"]["tags"] if c.get("tags") else [],
                    "isSignature": is_signature,
                    "superType": _get_supertype(superType_label)["id"] if superType_label else None,
                    "cardRarity": _get_rarity(c["rarity"]["value"]["label"]),
                    "cardImageUrl": c["cardImage"]["url"],
                    "riftBoundId": c["id"]
            }

            _populate_card(payload)
        except (ValueError, requests.exceptions.RequestException) as e:
            print(f"Error: {e}\n{c['name']}\npayload: {payload}")
            raise


def _fetch_all_cards():
    """Pulls every page from the Riot gallery API into one flat list, so same-set/same-name
    cards from different pages can be compared against each other later."""
    base_url = "https://content.publishing.riotgames.com/publishing-content/v2.0/public/channel/riftbound_website/list/riftbound_gallery_cards?from={}&limit=200"
    first_page = requests.get(base_url.format(0)).json()
    total_items = first_page["metadata"]["totalItems"]

    all_cards = list(first_page["data"])
    for i in range(200, total_items, 200):
        all_cards.extend(requests.get(base_url.format(i)).json()["data"])

    return all_cards


def scrape_riot_web():
    all_cards = _fetch_all_cards()
    _populate_type("Unknown")
    _ensure_sets_exist(all_cards)
    _scrape_riot_web(all_cards)
