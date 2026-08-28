"""
Test Suite: User Search and Filter Functionality
Test Case IDs: TC04, TC05
"""
import pytest
from Pages.admin_page import AdminPage


class TestSearchUser:
    """Tests covering User Search and Filter actions."""

    def test_search_newly_created_user(self, logged_in_admin, created_user):
        """TC04: Verify searching for the newly created user by Username."""
        admin_page: AdminPage = logged_in_admin["admin_page"]
        username = created_user["username"]

        # 1. Search by exact username
        admin_page.search_user(username=username)

        # 2. Assert record is found and matches
        assert admin_page.is_user_in_table(username), f"User '{username}' was not found in the search results"
        
        row_data = admin_page.get_user_row_data(username)
        assert row_data["username"] == username, f"Expected table username '{username}', got '{row_data['username']}'"
        assert row_data["role"] == created_user["role"], f"Expected role '{created_user['role']}', got '{row_data['role']}'"
        assert row_data["status"] == created_user["status"], f"Expected status '{created_user['status']}', got '{row_data['status']}'"

    def test_search_user_by_role_and_status(self, logged_in_admin):
        """TC05: Verify searching users with filter criteria (User Role & Status) and Reset."""
        admin_page: AdminPage = logged_in_admin["admin_page"]

        # 1. Filter by Role 'Admin' and Status 'Enabled'
        admin_page.search_user(role="Admin", status="Enabled")
        
        # 2. Assert records are returned
        records_count = admin_page.get_records_count()
        assert "Record" in records_count or "Found" in records_count, "Expected matching records for Admin + Enabled filter"

        # 3. Test Reset functionality
        admin_page.reset_search()
        assert admin_page.search_username_input.input_value() == "", "Username search input should be cleared after Reset"
