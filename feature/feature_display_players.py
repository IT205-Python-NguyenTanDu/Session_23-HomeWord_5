from utils.player_utils import get_player_status


def display_players(records):
    """
    Print all players with their full stats and current status.

    Args:
        records (list[dict]): List of player dictionaries.
    """
    print("\n--- DANH SÁCH NGƯỜI CHƠI ---")

    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        print("------------------------------")
        return

    for idx, player in enumerate(records, start=1):
        status = get_player_status(player["hp"])
        print(
            f"{idx}. Mã: {player['player_id']} | "
            f"Tên: {player['name']} | "
            f"HP: {player['hp']} | "
            f"Mana: {player['mana']} | "
            f"Gold: {player['gold']} | "
            f"Level: {player['level']} | "
            f"Trạng thái: {status}"
        )

    print("------------------------------")
