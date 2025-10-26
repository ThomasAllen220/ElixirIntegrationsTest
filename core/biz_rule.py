import requests
import json
import re
from core.models import Service, Object, Field, CharacterForm, IntegerForm, TextForm, URLForm

FORM_MAP = {
    "CHAR": CharacterForm,
    "TEXT": TextForm,
    "INTEGER": IntegerForm,
    "URL": URLForm
}

parsed_cards = []

url = "https://api.pokemontcg.io/v2/cards?pageSize=5" # test batch
headers = {"X-Api-Key": ""}

def main(cards_payload = None):
    if cards_payload is None:
        response = requests.get(url, headers=headers)
        if not response.ok:
            print(f"--- [MSG-Main] Failed to fetch cards: {response.status_code} ---")
            return
        payload = response.json()
    else:
        payload = cards_payload

    cards = payload.get("data", [])
    parsed_cards.extend(parse_card(card) for card in cards)

    print(f"--- [MSG-Main] Parsed {len(parsed_cards)} cards successfully. ---")

    print("--- [MSG-Main] Printing all cards from API. ---")
    print(json.dumps(parsed_cards, indent=2))

def parse_card(api_card: dict):
    """Parse single card from pokemontcg api endpoint into standardized format"""

    # --- Card Template ---
    card = {
        "ID": api_card.get("id", ""),
        "Name": api_card.get("name", ""),
        "SuperType": api_card.get("supertype", ""),
        "SubType": " ".join(api_card.get("subtypes", [])) if api_card.get("subtypes") else "",
        "HP": 0,
        "Type": api_card.get("type", []),
        "EvolvesFrom": api_card.get("evolvesFrom", ""),
        "Moves": {},
        "Weaknesses": [],
        "Resistances": [],
        "RetreatCost": api_card.get("retreatCost", []),
        "Rarity": api_card.get("rarity", ""),
        "FlavorText": api_card.get("flavorText", ""),
        "Image": api_card.get("images", {}).get("large", "")
    }

    # --- Apply HP value ---
    try:
        card["HP"] = int(api_card.get("hp", 0))
    except (ValueError, TypeError):
        card["HP"] = 0

    # --- Moves & Abilities ---
    abilities = api_card.get("abilities", [])
    for ability in abilities:
        ability_name = f"{ability.get('name', '')}"
        card["Moves"][ability_name] = {
            "Type": ability.get("type", ""),
            "Cost": [],
            "Damage": 0,
            "Text": ability.get("text", "")
        }

    attacks = api_card.get("attacks", [])
    for attack in attacks:
        attack_name = f"{attack.get('name', '')}"
        card["Moves"][attack_name] = {
            "Type":"Attack", #purely to differentiate between different ability types and regular attacks
            "Cost": attack.get("cost", []),
            "Damage": attack.get("damage", ""),
            "Text": attack.get("text", "")
        }

    # --- Weaknesses ---
    for weakness in api_card.get("weaknesses", []):
        element = weakness.get("type", "")
        value = weakness.get("value", "")
        operand, numeric = _split_operand_value(value)
        card["Weaknesses"].append([element, operand, numeric])

    # --- Resistances ---
    for resistance in api_card.get("resistances", []):
        element = resistance.get("type", "")
        value = resistance.get("value", "")
        operand, numeric = _split_operand_value(value)
        card["Resistances"].append([element, operand, numeric])

    return card

def ingest_cards(parsed_cards):
    """Ingest parsed Pokémon cards into Django models."""

    # --- Service Set up ---
    service, _ = Service.objects.get_or_create(
        name="Pokémon",
        defaults={"description": "Pokémon TCG API"}
    )

    # --- Define Field Structure ---
    field_definitions = [
        ("ID", "CHAR"),
        ("Name", "CHAR"),
        ("SuperType", "CHAR"),
        ("SubType", "CHAR"),
        ("HP", "INTEGER"),
        ("Type", "TEXT"),
        ("EvolvesFrom", "CHAR"),
        ("Moves", "TEXT"),  # JSON structure of moves
        ("Weaknesses", "TEXT"),  # JSON structure of weaknesses
        ("Resistances", "TEXT"),  # JSON structure of resistances
        ("RetreatCost", "TEXT"),
        ("Rarity", "CHAR"),
        ("FlavorText", "TEXT"),
        ("Image", "URL"),
    ]

    # --- Create or Get Fields ---
    fields  = {}
    for name, form_type in field_definitions:
        field_obj, _ = Field.objects.get_or_create(
            service=service,
            name=name,
            defaults={
                "description": f"{name} of the Pokémon Card",
                "form_type": form_type
            }
        )
        fields[name] = field_obj

    # --- Create Objects and Attach Data ---
    for card in parsed_cards:
        obj = Object(service=service)
        obj.save()

        for field_name, field_obj in fields.items():
            value = card.get(field_name)
            if value is None:
                continue

            # Serialize complex data structures into JSON strings
            if isinstance(value, (dict, list)):
                value = json.dumps(value)

            #Skip empty strings or zero values
            if value in ("", 0, [], {}):
                continue

            form_type = field_obj.form_type
            FormClass = FORM_MAP.get(form_type)
            if FormClass:
                FormClass.objects.create(object=obj, field=field_obj, value=value)

        print(f"--- [MSG-IngestCards] ✅ Added card {card['Name']}. ---")

def _split_operand_value(value):
    """Split string like '+30' or 'x2' into ('+', 30)."""
    if not value:
        return "", 0
    match = re.match(r"([+×x*/-]?)(\d+)", value)
    if match:
        operand, numeric = match.groups()
        return operand or "", int(numeric)
    return "", 0

if __name__ == "__main__":
    main()