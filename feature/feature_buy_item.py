from utils.player_utils import find_player

SHOP_ITEMS = {
    "Potion": 50,
    "Iron Sword": 200,
    "Magic Book": 300,
    "Mana Stone": 150
}


def buy_item(records):
    """
    Allow a player to purchase an item from the shop using gold.

    Validates player existence, item availability in the shop,
    and sufficient gold before completing the transaction.

    Args:
        records (list[dict]): List of player dictionaries.
    """
    print("\n--- CỬA HÀNG VẬT PHẨM ---")

    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return

    print("Danh sách vật phẩm:")
    for item_name, price in SHOP_ITEMS.items():
        print(f"  {item_name}: {price} vàng")

    raw_id = input("Nhập mã người chơi: ")
    index = find_player(records, raw_id)

    if index == -1:
        print("Không tìm thấy người chơi!")
        return

    player = records[index]
    item_name = input("Nhập tên vật phẩm muốn mua: ").strip()

    if item_name not in SHOP_ITEMS:
        print("Vật phẩm không tồn tại trong cửa hàng!")
        return

    price = SHOP_ITEMS[item_name]

    if player["gold"] < price:
        print("Không đủ vàng để mua vật phẩm này!")
        return

    player["gold"] -= price
    player["inventory"].append(item_name)

    print(f">> Mua thành công {item_name}!")
    print(f">> Số vàng còn lại: {player['gold']}")
