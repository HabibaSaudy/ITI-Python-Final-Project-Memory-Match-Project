"""Define the Card class used in the Memory Match game."""


class Card:
    """Represent an individual card and manage its state."""

    def __init__(self, value):
        """Initialize a card with a value and hidden state.

        Args:
            value: The symbol or value displayed on the card.
        """
        self.value = value
        self.state = "hidden"

    def reveal(self):
        """Reveal the card if it is currently hidden.

        Returns:
            bool: True if the card was revealed, False otherwise.
        """
        if self.state == "hidden":
            self.state = "revealed"
            return True
        return False

    def hide(self):
        """Hide the card if it is currently revealed.

        Returns:
            bool: True if the card was hidden, False otherwise.
        """
        if self.state == "revealed":
            self.state = "hidden"
            return True
        return False

    def mark_matched(self):
        """Mark the card as matched if it is revealed.

        Returns:
            bool: True if the state changed, False otherwise.
        """
        if self.state == "revealed":
            self.state = "matched"
            return True
        return False