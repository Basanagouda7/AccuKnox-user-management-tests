"""
Test data configuration and helper functions for OrangeHRM User Management tests.
"""
import time
import random
import string


class TestConfig:
    """Base application and environment configuration."""
    BASE_URL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
    ADMIN_USERNAME = "Admin"
    ADMIN_PASSWORD = "admin123"
    DEFAULT_TIMEOUT = 60000  # 60 seconds for slow public demo cloud response


class UserTestData:
    """Dynamic test data generators to avoid collisions on shared demo instances."""

    @staticmethod
    def generate_username(prefix="testuser"):
        timestamp = int(time.time())
        rand_suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=3))
        return f"{prefix}_{timestamp}_{rand_suffix}"

    @staticmethod
    def generate_password():
        return "AccuKnox@Test2026!"

    @staticmethod
    def generate_edited_password():
        return "Updated@AccuKnox2026!"

    # Common active employee search key
    EMPLOYEE_SEARCH_KEY = "a"
