"""
Base Page containing common Playwright actions, explicit waits, and helper utilities.
"""
from playwright.sync_api import Page, Locator, expect


class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.toast_container = page.locator(".oxd-toast")
        self.toast_message = page.locator(".oxd-toast-content--success, .oxd-toast-content")
        self.loading_spinner = page.locator(".oxd-loading-spinner")

    def wait_for_spinner_to_disappear(self, timeout: int = 15000):
        """Wait for OrangeHRM loading spinner to disappear."""
        try:
            self.loading_spinner.wait_for(state="detached", timeout=timeout)
        except Exception:
            pass

    def select_dropdown_option(self, container_locator: Locator, option_text: str):
        """Select an option from OrangeHRM custom dropdown (.oxd-select-text)."""
        dropdown_trigger = container_locator.locator(".oxd-select-text")
        dropdown_trigger.wait_for(state="visible", timeout=10000)
        dropdown_trigger.click()
        
        # Select target option from opened listbox
        option = self.page.locator(f".oxd-select-dropdown [role='option']:has-text('{option_text}')").first
        option.wait_for(state="visible", timeout=10000)
        option.click()

    def select_autocomplete_option(self, input_locator: Locator, search_key: str, exact_match: str = None) -> str:
        """
        Type into an OrangeHRM autocomplete input, wait for dropdown to populate,
        and click the matching item. Returns the selected employee name.
        """
        input_locator.wait_for(state="visible", timeout=10000)
        input_locator.fill("")
        input_locator.type(search_key, delay=150)
        
        # Wait for the autocomplete dropdown container
        dropdown = self.page.locator(".oxd-autocomplete-dropdown")
        dropdown.wait_for(state="visible", timeout=12000)
        
        # Wait for loading to clear if 'Searching....' appears
        searching_item = self.page.locator(".oxd-autocomplete-dropdown:has-text('Searching')")
        try:
            searching_item.wait_for(state="detached", timeout=6000)
        except Exception:
            pass

        options = self.page.locator(".oxd-autocomplete-dropdown [role='option']")
        options.first.wait_for(state="visible", timeout=8000)

        if exact_match:
            target_option = self.page.locator(f".oxd-autocomplete-dropdown [role='option']:has-text('{exact_match}')").first
            if target_option.is_visible():
                selected_text = target_option.inner_text().strip()
                target_option.click()
                return selected_text

        # Pick the first available employee from the list
        selected_text = options.first.inner_text().strip()
        options.first.click()
        return selected_text

    def get_toast_message(self, timeout: int = 10000) -> str:
        """Retrieve text from the floating toast notification."""
        try:
            self.toast_container.wait_for(state="visible", timeout=timeout)
            text = self.toast_message.inner_text()
            return text
        except Exception:
            return ""

    def wait_for_url_contains(self, fragment: str, timeout: int = 15000):
        """Wait until page URL contains a specific fragment."""
        self.page.wait_for_url(f"**/*{fragment}*", timeout=timeout)
