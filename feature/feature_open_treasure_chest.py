import random

from utils.player_utils import find_player

REWARDS = ["Potion", "Iron Sword", "Magic Scroll", "100 Gold", "Mana Stone"]


def open_treasure_chest(records):
    """
    Let a player open a treasure chest to receive a random reward.

    If the reward is '100 Gold', the player's gold is increased by 100.
    Otherwise, the item is added to the player's inventory.

    Args:
        records (list[dict]): List of player dictionaries.
    """
    print("\n--- MỞ RƯƠNG BÁU ---")

    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return

    raw_id = input("Nhập mã người chơi mở rương: ")
    index = find_player(records, raw_id)

    if index == -1:
        print("Không tìm thấy người chơi!")
        return

    player = records[index]
    reward = random.choice(REWARDS)

    print(f">> Người chơi {player['name']} đã mở rương!")
    print(f">> Phần thưởng nhận được: {reward}")

    if reward == "100 Gold":
        player["gold"] += 100
        print(f">> Đã cộng 100 vàng. Vàng hiện tại: {player['gold']}")
    else:
        player["inventory"].append(reward)
        print(f">> Đã thêm {reward} vào túi đồ.")
