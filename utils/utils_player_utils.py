def find_player(records, player_id):
    """
    Search for a player by ID (case-insensitive, whitespace-tolerant).

    Args:
        records (list[dict]): List of player dictionaries.
        player_id (str): Raw player ID input from user.

    Returns:
        int: Index of the matched player, or -1 if not found.
    """
    normalized_id = player_id.strip().upper()
    for index, player in enumerate(records):
        if player["player_id"] == normalized_id:
            return index
    return -1


def get_player_status(hp):
    """
    Return a status label based on the player's current HP.

    Args:
        hp (int): Current HP value.

    Returns:
        str: One of 'Đã gục ngã', 'Nguy hiểm', 'Ổn định', 'Sung sức'.
    """
    if hp <= 0:
        return "Đã gục ngã"
    elif hp < 50:
        return "Nguy hiểm"
    elif hp < 100:
        return "Ổn định"
    else:
        return "Sung sức"
