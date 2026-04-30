from __future__ import annotations

from dataclasses import dataclass

from portal_sync_bot.models import ShiftRecord

try:
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.support.ui import WebDriverWait
except ImportError:  # pragma: no cover - optional dependency for portfolio scaffold
    webdriver = None
    By = None
    EC = None
    WebDriverWait = None


@dataclass(slots=True)
class PortalCredentials:
    username: str
    password: str


@dataclass(slots=True)
class PortalSelectors:
    username_input: str = "input[name='username']"
    password_input: str = "input[name='password']"
    submit_button: str = "button[type='submit']"
    records_table: str = "table[data-test='records']"


class PortalAutomationClient:
    def __init__(self, base_url: str, selectors: PortalSelectors | None = None) -> None:
        self.base_url = base_url
        self.selectors = selectors or PortalSelectors()

    def _require_selenium(self) -> None:
        if webdriver is None:
            raise RuntimeError("selenium is not installed for this environment")

    def login_and_collect_records(
        self,
        credentials: PortalCredentials,
    ) -> list[ShiftRecord]:
        self._require_selenium()

        driver = webdriver.Chrome()
        try:
            driver.get(self.base_url)
            WebDriverWait(driver, 15).until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, self.selectors.username_input))
            )
            driver.find_element(By.CSS_SELECTOR, self.selectors.username_input).send_keys(credentials.username)
            driver.find_element(By.CSS_SELECTOR, self.selectors.password_input).send_keys(credentials.password)
            driver.find_element(By.CSS_SELECTOR, self.selectors.submit_button).click()

            # In a real client implementation, parse the visible table rows into ShiftRecord items.
            return []
        finally:
            driver.quit()
