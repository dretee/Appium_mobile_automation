from appium.webdriver.common.appiumby import AppiumBy
from src.helper.appiumdriver import Driver
from src.helper.app import App


class HomeScreen(Driver):
    """
    Page Object representing the Home screen elements and interactions.
    """

    # Locators
    CONTINUE_WITH_EMAIL_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Continue with Email")
    CONTINUE_WITH_GOOGLE_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Continue with Google")
    TERMS_AND_CONDITIONS_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Terms & Conditions")
    PRIVACY_POLICY_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Privacy Policy")

    def __init__(self, driver):
        super().__init__()
        self.app = App(driver)


    def is_button_visible(self, locator):
        """
        Check if a given button is visible on the screen.

        :param locator: Tuple containing (By strategy, locator value)
        :return: True if visible, False otherwise
        """
        return self.app.is_exist(locator)

    def tap_continue_with_email(self):
        """Tap the 'Continue with Email' button."""
        self.app.tap(self.CONTINUE_WITH_EMAIL_BUTTON)

    def tap_continue_with_google(self):
        """Tap the 'Continue with Google' button."""
        self.app.tap(self.CONTINUE_WITH_GOOGLE_BUTTON)

    def tap_terms_and_conditions(self):
        """Tap the 'Terms and Conditions' button."""
        self.app.tap(self.TERMS_AND_CONDITIONS_BUTTON)

    def tap_privacy_policy(self):
        """Tap the 'Privacy Policy' button."""
        self.app.tap(self.PRIVACY_POLICY_BUTTON)

    def verify_welcome_message(self) -> bool:
        return self.app.is_text_visible("Welcome back")


    def verify_terms_and_conditions_text(self) -> bool:
        return self.app.is_text_visible("Terms and Conditions")

    def verify_privacy_policy_text(self) -> bool:
        return self.app.is_text_visible("Privacy Policy")
