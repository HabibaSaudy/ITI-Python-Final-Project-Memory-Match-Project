"""Provide player input validation."""

def validate_name(name):
    """Validate a player's name.

    Args:
        name (str): Name entered by the player.

    Returns:
        str or None: Validation error message, or None if valid.
    """
    name = name.strip()

    if name == "":
        return "Please enter a name"

    if not name[0].isalpha():
        return "Name must start with letter"

    if not name.replace(" ", "").isalnum():
        return "Only letters, digits and spaces are allowed"

    if len(name) < 2 or len(name) > 15:
        return "Name must be between 2-15 characters"

    return None