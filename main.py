import data.players as player_data

from features.display_players import display_players
from features.open_treasure_chest import open_treasure_chest
from features.buy_item import buy_item
from features.fight_monster import fight_monster
from features.show_leaderboard import show_leaderboard
from reports.export_player_report import export_player_report


def show_menu():
    """Print the main navigation menu."""
    print("\n===== RIKKEI DUNGEON - PYTHON MODULE ADVENTURE =====")
    print(" 1. Hiển thị danh sách người chơi")
    print(" 2. Mở rương báu ngẫu nhiên")
    print(" 3. Mua vật phẩm trong cửa hàng")
    print(" 4. Chiến đấu với quái vật")
    print(" 5. Xem bảng xếp hạng người chơi")
    print(" 6. Xuất báo cáo người chơi")
    print(" 7. Thoát chương trình")
    print("====================================================")


def main():
    """
    Run the main menu loop and dispatch user choices to the correct feature.

    Handles invalid input (non-numeric or out-of-range) without crashing.
    """
    records = player_data.player_records

    while True:
        show_menu()
        raw = input(" Chọn chức năng (1-7): ").strip()

        if not raw.isdigit():
            print("Chức năng không hợp lệ. Vui lòng chọn từ 1 đến 7.")
            continue

        choice = int(raw)

        if choice == 1:
            display_players(records)
        elif choice == 2:
            open_treasure_chest(records)
        elif choice == 3:
            buy_item(records)
        elif choice == 4:
            fight_monster(records)
        elif choice == 5:
            show_leaderboard(records)
        elif choice == 6:
            export_player_report(records)
        elif choice == 7:
            print("Cảm ơn bạn đã tham gia Rikkei Dungeon!")
            break
        else:
            print("Chức năng không hợp lệ. Vui lòng chọn từ 1 đến 7.")


if __name__ == "__main__":
    main()
