from portfolio import Portfolio


class User:
    """
    Represents a trader/investor using the platform.
    Manages user information and associated portfolio.
    """

    def __init__(self, name: str, user_id: str = None):
        """
        Initialize a user.

        Args:
            name: User's name
            user_id: Optional unique user ID
        """
        if not name or not isinstance(name, str):
            raise ValueError("Name must be a non-empty string")

        self._name = name
        self._user_id = user_id or name.lower().replace(" ", "_")
        self._portfolio = Portfolio()

    @property
    def name(self) -> str:
        """Get user name."""
        return self._name

    @property
    def user_id(self) -> str:
        """Get user ID."""
        return self._user_id

    @property
    def portfolio(self) -> Portfolio:
        """Get user's portfolio."""
        return self._portfolio

    def __repr__(self) -> str:
        return f"User({self._name}, ID={self._user_id})"

    def __str__(self) -> str:
        return f"User: {self._name} (ID: {self._user_id})"

    def to_dict(self) -> dict:
        """Convert user to dictionary for serialization."""
        return {
            "name": self._name,
            "user_id": self._user_id,
            "portfolio": self._portfolio.to_dict(),
        }

    @staticmethod
    def from_dict(data: dict) -> "User":
        """Create user from dictionary."""
        user = User(data["name"], data.get("user_id"))
        user._portfolio = Portfolio.from_dict(data.get("portfolio", {}))
        return user
