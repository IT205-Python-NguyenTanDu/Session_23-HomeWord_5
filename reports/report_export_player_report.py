import datetime

from colorama import init, Fore
from utils.player_utils import get_player_status

init(autoreset=True)


def export_player_report(records):
    """
    Export a full player summary to dungeon_report.txt.

    Uses datetime to timestamp the file and colorama to print
    a green success message on the terminal.

    Args:
        records (list[dict]): List of player dictionaries.
    """
    print("\n--- XUẤT BÁO CÁO NGƯỜI CHƠI ---")

    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return

    timestamp = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    filename = "dungeon_report.txt"

    with open(filename, "w", encoding="utf-8") as f:
        f.write("===== RIKKEI DUNGEON - PLAYER REPORT =====\n")
        f.write(f"Generated at: {timestamp}\n")
        f.write(f"Total players: {len(records)}\n")
        f.write("------------------------------------------\n")

        for player in records:
            status = get_player_status(player["hp"])
            inventory = ", ".join(player["inventory"]) if player["inventory"] else "empty"
            f.write(f"[{player['player_id']}] {player['name']}\n")
            f.write(f"  HP: {player['hp']} | Mana: {player['mana']} | Gold: {player['gold']} | Level: {player['level']}\n")
            f.write(f"  Status: {status}\n")
            f.write(f"  Inventory: {inventory}\n\n")

        f.write("==========================================\n")

    print(Fore.GREEN + f">> Đã xuất báo cáo ra file {filename}")
