def show_leaderboard(records):
    """
    Display players ranked by level, then gold, then HP (all descending).

    The original records list is not modified.

    Args:
        records (list[dict]): List of player dictionaries.
    """
    print("\n--- BẢNG XẾP HẠNG NGƯỜI CHƠI ---")

    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        print("--------------------------------")
        return

    ranked = sorted(
        records,
        key=lambda p: (p["level"], p["gold"], p["hp"]),
        reverse=True
    )

    for rank, player in enumerate(ranked, start=1):
        print(
            f"{rank}. {player['name']} | "
            f"Level: {player['level']} | "
            f"Gold: {player['gold']} | "
            f"HP: {player['hp']}"
        )

    print("--------------------------------")
