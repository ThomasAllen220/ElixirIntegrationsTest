from django.test import TestCase
from unittest.mock import patch
from core.models import Service, Object, Field, CharacterForm, IntegerForm, TextForm, URLForm
from core import biz_rule
import json

MOCK_CARDS = '''{
  "data": [
    {
      "id": "hgss4-1",
      "name": "Aggron",
      "supertype": "Pokémon",
      "subtypes": [
        "Stage 2"
      ],
      "hp": "140",
      "types": [
        "Metal"
      ],
      "evolvesFrom": "Lairon",
      "attacks": [
        {
          "name": "Second Strike",
          "cost": [
            "Metal",
            "Metal",
            "Colorless"
          ],
          "convertedEnergyCost": 3,
          "damage": "40",
          "text": "If the Defending Pokémon already has any damage counters on it, this attack does 40 damage plus 40 more damage."
        },
        {
          "name": "Guard Claw",
          "cost": [
            "Metal",
            "Metal",
            "Colorless",
            "Colorless"
          ],
          "convertedEnergyCost": 4,
          "damage": "60",
          "text": "During your opponent's next turn, any damage done to Aggron by attacks is reduced by 20 (after applying Weakness and Resistance)."
        }
      ],
      "weaknesses": [
        {
          "type": "Fire",
          "value": "\u00d72"
        }
      ],
      "resistances": [
        {
          "type": "Psychic",
          "value": "-20"
        }
      ],
      "retreatCost": [
        "Colorless",
        "Colorless",
        "Colorless",
        "Colorless"
      ],
      "convertedRetreatCost": 4,
      "set": {
        "id": "hgss4",
        "name": "HS\u2014Triumphant",
        "series": "HeartGold & SoulSilver",
        "printedTotal": 102,
        "total": 103,
        "legalities": {
          "unlimited": "Legal"
        },
        "ptcgoCode": "TM",
        "releaseDate": "2010/11/03",
        "updatedAt": "2018/03/04 10:35:00",
        "images": {
          "symbol": "https://images.pokemontcg.io/hgss4/symbol.png",
          "logo": "https://images.pokemontcg.io/hgss4/logo.png"
        }
      },
      "number": "1",
      "artist": "Kagemaru Himeno",
      "rarity": "Rare Holo",
      "flavorText": "You can tell its age by the length of its iron horns. It claims an entire mountain as its territory.",
      "nationalPokedexNumbers": [
        306
      ],
      "legalities": {
        "unlimited": "Legal"
      },
      "images": {
        "small": "https://images.pokemontcg.io/hgss4/1.png",
        "large": "https://images.pokemontcg.io/hgss4/1_hires.png"
      },
      "tcgplayer": {
        "url": "https://prices.pokemontcg.io/tcgplayer/hgss4-1",
        "updatedAt": "2025/10/25",
        "prices": {
          "holofoil": {
            "low": 2.79,
            "mid": 4.95,
            "high": 19.99,
            "market": 3.21,
            "directLow": null
          },
          "reverseHolofoil": {
            "low": 3.41,
            "mid": 4.49,
            "high": 9.99,
            "market": 4.69,
            "directLow": null
          }
        }
      },
      "cardmarket": {
        "url": "https://prices.pokemontcg.io/cardmarket/hgss4-1",
        "updatedAt": "2025/10/25",
        "prices": {
          "averageSellPrice": 2.68,
          "lowPrice": 0.3,
          "trendPrice": 2.07,
          "germanProLow": 0.0,
          "suggestedPrice": 0.0,
          "reverseHoloSell": 5.97,
          "reverseHoloLow": 0.85,
          "reverseHoloTrend": 4.35,
          "lowPriceExPlus": 1.0,
          "avg1": 1.0,
          "avg7": 2.74,
          "avg30": 2.85,
          "reverseHoloAvg1": 7.99,
          "reverseHoloAvg7": 5.2,
          "reverseHoloAvg30": 4.13
        }
      }
    },
    {
      "id": "xy5-1",
      "name": "Weedle",
      "supertype": "Pokémon",
      "subtypes": [
        "Basic"
      ],
      "hp": "50",
      "types": [
        "Grass"
      ],
      "evolvesTo": [
        "Kakuna"
      ],
      "attacks": [
        {
          "name": "Multiply",
          "cost": [
            "Grass"
          ],
          "convertedEnergyCost": 1,
          "damage": "",
          "text": "Search your deck for Weedle and put it onto your Bench. Shuffle your deck afterward."
        }
      ],
      "weaknesses": [
        {
          "type": "Fire",
          "value": "\u00d72"
        }
      ],
      "retreatCost": [
        "Colorless"
      ],
      "convertedRetreatCost": 1,
      "set": {
        "id": "xy5",
        "name": "Primal Clash",
        "series": "XY",
        "printedTotal": 160,
        "total": 164,
        "legalities": {
          "unlimited": "Legal",
          "expanded": "Legal"
        },
        "ptcgoCode": "PRC",
        "releaseDate": "2015/02/04",
        "updatedAt": "2020/05/01 16:06:00",
        "images": {
          "symbol": "https://images.pokemontcg.io/xy5/symbol.png",
          "logo": "https://images.pokemontcg.io/xy5/logo.png"
        }
      },
      "number": "1",
      "artist": "Midori Harada",
      "rarity": "Common",
      "flavorText": "Its poison stinger is very powerful. Its bright-colored body is intended to warn off its enemies.",
      "nationalPokedexNumbers": [
        13
      ],
      "legalities": {
        "unlimited": "Legal",
        "expanded": "Legal"
      },
      "images": {
        "small": "https://images.pokemontcg.io/xy5/1.png",
        "large": "https://images.pokemontcg.io/xy5/1_hires.png"
      },
      "tcgplayer": {
        "url": "https://prices.pokemontcg.io/tcgplayer/xy5-1",
        "updatedAt": "2025/10/25",
        "prices": {
          "normal": {
            "low": 0.01,
            "mid": 0.18,
            "high": 5.03,
            "market": 0.12,
            "directLow": 0.1
          },
          "reverseHolofoil": {
            "low": 0.19,
            "mid": 0.5,
            "high": 1.62,
            "market": 0.6,
            "directLow": null
          }
        }
      },
      "cardmarket": {
        "url": "https://prices.pokemontcg.io/cardmarket/xy5-1",
        "updatedAt": "2025/10/25",
        "prices": {
          "averageSellPrice": 0.14,
          "lowPrice": 0.02,
          "trendPrice": 0.1,
          "germanProLow": 0.0,
          "suggestedPrice": 0.0,
          "reverseHoloSell": 0.27,
          "reverseHoloLow": 0.15,
          "reverseHoloTrend": 0.46,
          "lowPriceExPlus": 0.02,
          "avg1": 0.05,
          "avg7": 0.13,
          "avg30": 0.11,
          "reverseHoloAvg1": 0.5,
          "reverseHoloAvg7": 0.55,
          "reverseHoloAvg30": 0.47
        }
      }
    },
    {
      "id": "pl1-1",
      "name": "Ampharos",
      "supertype": "Pokémon",
      "subtypes": [
        "Stage 2"
      ],
      "level": "57",
      "hp": "130",
      "types": [
        "Lightning"
      ],
      "evolvesFrom": "Flaaffy",
      "abilities": [
        {
          "name": "Damage Bind",
          "text": "Each Pokémon that has any damage counters on it (both yours and your opponent's) can't use any Poké-Powers.",
          "type": "Poké-Body"
        }
      ],
      "attacks": [
        {
          "name": "Gigavolt",
          "cost": [
            "Lightning",
            "Colorless"
          ],
          "convertedEnergyCost": 2,
          "damage": "30+",
          "text": "Flip a coin. If heads, this attack does 30 damage plus 30 more damage. If tails, the Defending Pokémon is now Paralyzed."
        },
        {
          "name": "Reflect Energy",
          "cost": [
            "Lightning",
            "Colorless",
            "Colorless"
          ],
          "convertedEnergyCost": 3,
          "damage": "70",
          "text": "Move an Energy card attached to Ampharos to 1 of your Benched Pokémon."
        }
      ],
      "weaknesses": [
        {
          "type": "Fighting",
          "value": "+30"
        }
      ],
      "resistances": [
        {
          "type": "Metal",
          "value": "-20"
        }
      ],
      "retreatCost": [
        "Colorless",
        "Colorless"
      ],
      "convertedRetreatCost": 2,
      "set": {
        "id": "pl1",
        "name": "Platinum",
        "series": "Platinum",
        "printedTotal": 127,
        "total": 133,
        "legalities": {
          "unlimited": "Legal"
        },
        "ptcgoCode": "PL",
        "releaseDate": "2009/02/11",
        "updatedAt": "2020/08/14 09:35:00",
        "images": {
          "symbol": "https://images.pokemontcg.io/pl1/symbol.png",
          "logo": "https://images.pokemontcg.io/pl1/logo.png"
        }
      },
      "number": "1",
      "artist": "Atsuko Nishida",
      "rarity": "Rare Holo",
      "nationalPokedexNumbers": [
        181
      ],
      "legalities": {
        "unlimited": "Legal"
      },
      "images": {
        "small": "https://images.pokemontcg.io/pl1/1.png",
        "large": "https://images.pokemontcg.io/pl1/1_hires.png"
      },
      "tcgplayer": {
        "url": "https://prices.pokemontcg.io/tcgplayer/pl1-1",
        "updatedAt": "2025/10/25",
        "prices": {
          "holofoil": {
            "low": 12.0,
            "mid": 14.51,
            "high": 40.0,
            "market": 14.34,
            "directLow": null
          },
          "reverseHolofoil": {
            "low": 10.0,
            "mid": 11.7,
            "high": 13.98,
            "market": 9.17,
            "directLow": null
          }
        }
      },
      "cardmarket": {
        "url": "https://prices.pokemontcg.io/cardmarket/pl1-1",
        "updatedAt": "2025/10/25",
        "prices": {
          "averageSellPrice": 6.41,
          "lowPrice": 0.6,
          "trendPrice": 5.64,
          "germanProLow": 0.0,
          "suggestedPrice": 0.0,
          "reverseHoloSell": 7.98,
          "reverseHoloLow": 1.0,
          "reverseHoloTrend": 7.92,
          "lowPriceExPlus": 3.25,
          "avg1": 1.0,
          "avg7": 6.41,
          "avg30": 5.75,
          "reverseHoloAvg1": 17.99,
          "reverseHoloAvg7": 6.42,
          "reverseHoloAvg30": 4.33
        }
      }
    },
    {
      "id": "dp3-1",
      "name": "Ampharos",
      "supertype": "Pokémon",
      "subtypes": [
        "Stage 2"
      ],
      "level": "52",
      "hp": "130",
      "types": [
        "Lightning"
      ],
      "evolvesFrom": "Flaaffy",
      "abilities": [
        {
          "name": "Jamming",
          "text": "After your opponent plays a Supporter card from his or her hand, put 1 damage counter on each of your opponent's Pokémon. You can't use more than 1 Jamming Poké-Body each turn.",
          "type": "Poké-Body"
        }
      ],
      "attacks": [
        {
          "name": "Cluster Bolt",
          "cost": [
            "Lightning",
            "Colorless",
            "Colorless"
          ],
          "convertedEnergyCost": 3,
          "damage": "70",
          "text": "You may discard all Lightning Energy attached to Ampharos. If you do, this attack does 20 damage to each of your opponent's Benched Pokémon that has any Energy cards attached to it. (Don't apply Weakness and Resistance for Benched Pokémon.)"
        }
      ],
      "weaknesses": [
        {
          "type": "Fighting",
          "value": "+30"
        }
      ],
      "resistances": [
        {
          "type": "Metal",
          "value": "-20"
        }
      ],
      "retreatCost": [
        "Colorless",
        "Colorless",
        "Colorless"
      ],
      "convertedRetreatCost": 3,
      "set": {
        "id": "dp3",
        "name": "Secret Wonders",
        "series": "Diamond & Pearl",
        "printedTotal": 132,
        "total": 132,
        "legalities": {
          "unlimited": "Legal"
        },
        "ptcgoCode": "SW",
        "releaseDate": "2007/11/01",
        "updatedAt": "2018/03/04 10:35:00",
        "images": {
          "symbol": "https://images.pokemontcg.io/dp3/symbol.png",
          "logo": "https://images.pokemontcg.io/dp3/logo.png"
        }
      },
      "number": "1",
      "artist": "Kouki Saitou",
      "rarity": "Rare Holo",
      "flavorText": "The tip of its tail shines brightly. In the olden days, people sent signals using the tail's light.",
      "nationalPokedexNumbers": [
        181
      ],
      "legalities": {
        "unlimited": "Legal"
      },
      "images": {
        "small": "https://images.pokemontcg.io/dp3/1.png",
        "large": "https://images.pokemontcg.io/dp3/1_hires.png"
      },
      "tcgplayer": {
        "url": "https://prices.pokemontcg.io/tcgplayer/dp3-1",
        "updatedAt": "2025/10/25",
        "prices": {
          "holofoil": {
            "low": 10.02,
            "mid": 20.28,
            "high": 39.99,
            "market": 19.57,
            "directLow": null
          },
          "reverseHolofoil": {
            "low": 4.99,
            "mid": 17.38,
            "high": 20.07,
            "market": 17.26,
            "directLow": 20.07
          }
        }
      },
      "cardmarket": {
        "url": "https://prices.pokemontcg.io/cardmarket/dp3-1",
        "updatedAt": "2025/10/25",
        "prices": {
          "averageSellPrice": 2.7,
          "lowPrice": 0.2,
          "trendPrice": 1.66,
          "germanProLow": 0.0,
          "suggestedPrice": 0.0,
          "reverseHoloSell": 3.98,
          "reverseHoloLow": 0.29,
          "reverseHoloTrend": 3.15,
          "lowPriceExPlus": 1.0,
          "avg1": 1.54,
          "avg7": 1.79,
          "avg30": 2.76,
          "reverseHoloAvg1": 4.99,
          "reverseHoloAvg7": 3.09,
          "reverseHoloAvg30": 2.8
        }
      }
    },
    {
      "id": "det1-1",
      "name": "Bulbasaur",
      "supertype": "Pokémon",
      "subtypes": [
        "Basic"
      ],
      "hp": "60",
      "types": [
        "Grass"
      ],
      "evolvesTo": [
        "Ivysaur"
      ],
      "attacks": [
        {
          "name": "Find a Friend",
          "cost": [
            "Grass"
          ],
          "convertedEnergyCost": 1,
          "damage": "",
          "text": "Search your deck for a Grass Pokémon, reveal it, and put it into your hand. Then, shuffle your deck."
        }
      ],
      "weaknesses": [
        {
          "type": "Fire",
          "value": "\u00d72"
        }
      ],
      "retreatCost": [
        "Colorless"
      ],
      "convertedRetreatCost": 1,
      "set": {
        "id": "det1",
        "name": "Detective Pikachu",
        "series": "Sun & Moon",
        "printedTotal": 18,
        "total": 18,
        "legalities": {
          "unlimited": "Legal",
          "expanded": "Legal"
        },
        "ptcgoCode": "DET",
        "releaseDate": "2019/04/05",
        "updatedAt": "2021/09/01 05:37:00",
        "images": {
          "symbol": "https://images.pokemontcg.io/det1/symbol.png",
          "logo": "https://images.pokemontcg.io/det1/logo.png"
        }
      },
      "number": "1",
      "artist": "MPC Film",
      "rarity": "Common",
      "flavorText": "A strange seed was planted on its back at birth. The plant sprouts and grows with this Pokémon.",
      "nationalPokedexNumbers": [
        1
      ],
      "legalities": {
        "unlimited": "Legal",
        "expanded": "Legal"
      },
      "images": {
        "small": "https://images.pokemontcg.io/det1/1.png",
        "large": "https://images.pokemontcg.io/det1/1_hires.png"
      },
      "tcgplayer": {
        "url": "https://prices.pokemontcg.io/tcgplayer/det1-1",
        "updatedAt": "2025/10/25",
        "prices": {
          "holofoil": {
            "low": 0.12,
            "mid": 0.62,
            "high": 5.03,
            "market": 0.66,
            "directLow": 0.75
          }
        }
      },
      "cardmarket": {
        "url": "https://prices.pokemontcg.io/cardmarket/det1-1",
        "updatedAt": "2025/10/25",
        "prices": {
          "averageSellPrice": 0.54,
          "lowPrice": 0.02,
          "trendPrice": 0.44,
          "germanProLow": 0.0,
          "suggestedPrice": 0.0,
          "reverseHoloSell": 0.56,
          "reverseHoloLow": 0.07,
          "reverseHoloTrend": 0.7,
          "lowPriceExPlus": 0.05,
          "avg1": 0.1,
          "avg7": 0.38,
          "avg30": 0.59,
          "reverseHoloAvg1": 0.1,
          "reverseHoloAvg7": 0.65,
          "reverseHoloAvg30": 0.51
        }
      }
    }
  ],
  "page": 1,
  "pageSize": 5,
  "count": 5,
  "totalCount": 19688
}'''


class BizRuleTests(TestCase):
    def test_parse_and_ingest_cards(self):
        # --- Clear current cards in biz_rule ---
        biz_rule.parsed_cards.clear()

        # --- Run main to parse cards ---
        biz_rule.main(json.loads(MOCK_CARDS))

        # --- Verify parsed cards ---
        self.assertEqual(len(biz_rule.parsed_cards), 5)
        card = biz_rule.parsed_cards[0]
        self.assertEqual(card["Name"], "Aggron")
        self.assertEqual(int(card["HP"]), 140)
        self.assertEqual(card["SuperType"], "Pokémon")
        self.assertEqual(card["SubType"], "Stage 2")
        self.assertEqual(card["Moves"]["Second Strike"]["Damage"], "40")

        # --- Ingest cards into model ---
        biz_rule.ingest_cards(biz_rule.parsed_cards)

        # --- Check Service ---
        service = Service.objects.get(name = "Pokémon")
        self.assertIsNotNone(service)

        # --- Check Object Created ---
        obj = Object.objects.filter(service = service).first()
        self.assertIsNotNone(obj)

        # --- Check Fields and Forms ---
        expected_fields = ["ID", "Name", "SuperType", "SubType", "HP", "Type",
                           "EvolvesFrom", "Moves", "Weaknesses", "Resistances",
                           "RetreatCost", "Rarity", "FlavorText", "Image"]

        for field_name in expected_fields:
            field = Field.objects.get(service = service, name = field_name)
            self.assertIsNotNone(field)

        # --- Check Forms ---
        name_field = Field.objects.get(service = service, name = "Name")
        name_form = CharacterForm.objects.get(object = obj, field=name_field)
        self.assertEqual(name_form.value, "Aggron")

        hp_field = Field.objects.get(service = service, name = "HP")
        hp_form = IntegerForm.objects.get(object = obj, field = hp_field)
        self.assertEqual(hp_form.value, 140)

        # --- Check JSON forms ---
        moves_field = Field.objects.get(service = service, name = "Moves")
        moves_form = TextForm.objects.get(object = obj, field = moves_field)
        moves_data = json.loads(moves_form.value)
        self.assertIn("Guard Claw", moves_data)
        self.assertEqual(moves_data["Second Strike"]["Damage"], "40")

        weaknesses_field = Field.objects.get(service = service, name = "Weaknesses")
        weaknesses_form = TextForm.objects.get(object = obj, field = weaknesses_field)
        weaknesses_data = json.loads(weaknesses_form.value)
        self.assertEqual(weaknesses_data[0], ["Fire", "×", 2])

        resistances_field = Field.objects.get(service = service, name = "Resistances")
        resistances_form = TextForm.objects.get(object = obj, field = resistances_field)
        resistances_data = json.loads(resistances_form.value)
        self.assertEqual(resistances_data[0], ["Psychic", "-", 20])

class BizRuleLiveTest(TestCase):

    def test_live_pokemon_api_ingestion(self):
        # --- Pull real data ---
        biz_rule.main() # Fetches and parses cards from API
        self.assertGreater(len(biz_rule.parsed_cards), 0)

        # --- Ingest ---
        biz_rule.ingest_cards(biz_rule.parsed_cards)

        service = Service.objects.get(name = "Pokémon")
        obj = Object.objects.filter(service = service).first()
        self.assertIsNotNone(obj)

        # --- Spot-Check card ---
        name_field = Field.objects.get(service = service, name = "Name")
        name_form = CharacterForm.objects.get(object = obj, field = name_field)
        self.assertTrue(len(name_form.value) > 0)

        # --- Check Moves stored as JSON ---
        moves_field = Field.objects.get(service = service, name = "Moves")
        moves_form = TextForm.objects.get(object = obj, field = moves_field)
        moves_data = json.loads(moves_form.value)
        self.assertTrue(isinstance(moves_data, dict))

