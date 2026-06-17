import random

from utils.player_utils import find_player

MONSTERS = [
    {"name": "Bug Python",       "damage": 20, "reward_gold": 100},
    {"name": "Import Error",     "damage": 35, "reward_gold": 150},
    {"name": "Module Not Found", "damage": 50, "reward_gold": 250}
]


def fight_monster(records):
    """
    Simulate a battle between a player and a randomly selected monster.

    The monster deals damage to the player's HP. If the player survives
    (hp > 0), they win and receive gold. If HP drops to 0 or below,
    the player is defeated and receives no reward.

    Args:
        records (list[dict]): List of player dictionaries.
    """
    print("\n--- CHIẾN ĐẤU VỚI QUÁI VẬT ---")

    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return

    raw_id = input("Nhập mã người chơi chiến đấu: ")
    index = find_player(records, raw_id)

    if index == -1:
        print("Không tìm thấy người chơi!")
        return

    player = records[index]

    if player["hp"] <= 0:
        print("Người chơi đã gục ngã, không thể tiếp tục chiến đấu!")
        return

    monster = random.choice(MONSTERS)
    print(f">> Quái vật xuất hiện: {monster['name']}")

    player["hp"] -= monster["damage"]
    print(f">> {player['name']} bị mất {monster['damage']} HP.")

    if player["hp"] > 0:
        player["gold"] += monster["reward_gold"]
        print(f">> Chiến thắng! Bạn nhận được {monster['reward_gold']} vàng.")
        print(f">> HP còn lại: {player['hp']}")
    else:
        player["hp"] = 0
        print(">> Bạn đã bị đánh bại!")
        print(">> HP còn lại: 0")
