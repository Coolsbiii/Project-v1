ASK_FORUM = "Nothing was changed. Post your log in the forum thread."


class UnlockerError(Exception):
    def __init__(self, title: str, message: str, hint: str = ""):
        super().__init__(f"{title}: {message}")
        self.title = title
        self.message = message
        self.hint = hint

    def to_dict(self) -> dict:
        return {"title": self.title, "message": self.message, "hint": self.hint}


class GameNotFound(UnlockerError):
    pass


class SaveError(UnlockerError):
    pass


class CatalogError(UnlockerError):
    pass


class GameRunning(UnlockerError):
    pass
