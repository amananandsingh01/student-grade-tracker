import json
import os
from pathlib import Path
from user import User


class DataManager:
    """
    Handles file I/O operations for persisting user and portfolio data.
    Manages JSON serialization and deserialization.
    """

    def __init__(self, data_dir: str = "data"):
        """
        Initialize data manager.

        Args:
            data_dir: Directory for storing data files
        """
        self._data_dir = Path(data_dir)
        self._portfolios_dir = self._data_dir / "portfolios"
        self._ensure_directories()

    def _ensure_directories(self) -> None:
        """Create necessary directories if they don't exist."""
        self._data_dir.mkdir(exist_ok=True)
        self._portfolios_dir.mkdir(exist_ok=True)

    def _get_user_file_path(self, user_id: str) -> Path:
        """
        Get file path for a user's data.

        Args:
            user_id: User ID

        Returns:
            Path to user's data file
        """
        return self._portfolios_dir / f"{user_id}.json"

    def save_user(self, user: User) -> bool:
        """
        Save user data to file.

        Args:
            user: User object to save

        Returns:
            True if successful
        """
        try:
            file_path = self._get_user_file_path(user.user_id)
            with open(file_path, "w") as f:
                json.dump(user.to_dict(), f, indent=2)
            return True
        except Exception as e:
            print(f"❌ Error saving user data: {e}")
            return False

    def load_user(self, user_id: str) -> User:
        """
        Load user data from file.

        Args:
            user_id: User ID to load

        Returns:
            User object or None if not found
        """
        try:
            file_path = self._get_user_file_path(user_id)
            if file_path.exists():
                with open(file_path, "r") as f:
                    data = json.load(f)
                return User.from_dict(data)
        except Exception as e:
            print(f"❌ Error loading user data: {e}")
        return None

    def user_exists(self, user_id: str) -> bool:
        """
        Check if user data exists.

        Args:
            user_id: User ID to check

        Returns:
            True if user exists
        """
        return self._get_user_file_path(user_id).exists()

    def list_users(self) -> list:
        """
        List all saved users.

        Returns:
            List of user IDs
        """
        users = []
        if self._portfolios_dir.exists():
            for file in self._portfolios_dir.glob("*.json"):
                users.append(file.stem)
        return sorted(users)

    def delete_user(self, user_id: str) -> bool:
        """
        Delete user data.

        Args:
            user_id: User ID to delete

        Returns:
            True if successful
        """
        try:
            file_path = self._get_user_file_path(user_id)
            if file_path.exists():
                file_path.unlink()
                return True
        except Exception as e:
            print(f"❌ Error deleting user data: {e}")
        return False
