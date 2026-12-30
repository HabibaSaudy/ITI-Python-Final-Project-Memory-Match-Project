class Card:
    def __init__(self, value):
        self.value = value
        self.state = "hidden"

    def reveal(self):
        if self.state == "hidden" :
            self.state = "revealed"
            return True
        return False

    def hide(self):
        if self.state=="revealed":
            self.state = "hidden"
            return True
        return False

    def mark_matched(self):
        if self.state == "revealed":
            self.state = "matched"
            return True
        return False        