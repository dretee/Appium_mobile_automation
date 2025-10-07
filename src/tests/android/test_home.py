from src.pages.android.home_page_object import HomeScreen
from utilities.Logger import RecordLogger



class TestHomeScreen:
    logger = RecordLogger.log_generator_info()  # Initialize logger instance
    """
    Tests related to Home Screen buttons and navigation
    """

    def test_continue_with_email_button_is_visible(self, setup):
        """
        Test: Verify that the 'Continue with Email' button is visible on the Home screen
        """
        home = HomeScreen(setup)
        self.logger.info("Checking visibility of 'Continue with Email' button.")

        try:
            assert home.is_button_visible(home.CONTINUE_WITH_EMAIL_BUTTON), "Continue with Email button not visible"
            self.logger.info("'Continue with Email' button is visible on Home screen.")
        except AssertionError as e:
            self.logger.error(f"Assertion Failed: {str(e)}")
            raise

    def test_continue_with_google_button_is_visible(self, setup):
        """
        Test: Verify that the 'Continue with Google' button is visible on the Home screen
        """
        home = HomeScreen(setup)
        self.logger.info("Checking visibility of 'Continue with Google' button.")

        try:
            assert home.is_button_visible(home.CONTINUE_WITH_GOOGLE_BUTTON), "Continue with Google button not visible"
            self.logger.info("'Continue with Google' button is visible on Home screen.")
        except AssertionError as e:
            self.logger.error(f"Assertion Failed: {str(e)}")
            raise

    def test_terms_and_privacy_policy_buttons_are_visible(self, setup):
        """
        Test: Verify that the 'Terms and Conditions' and 'Privacy Policy' buttons are visible on the Home screen
        """
        home = HomeScreen(setup)
        self.logger.info("Checking visibility of 'Terms and Conditions' and 'Privacy Policy' buttons.")

        try:
            assert home.is_button_visible(home.TERMS_AND_CONDITIONS_BUTTON), "Terms and Conditions button not visible"
            self.logger.info("'Terms and Conditions' button is visible on Home screen.")

            assert home.is_button_visible(home.PRIVACY_POLICY_BUTTON), "Privacy Policy button not visible"
            self.logger.info("'Privacy Policy' button is visible on Home screen.")
        except AssertionError as e:
            self.logger.error(f"Assertion Failed: {str(e)}")
            raise

    def test_continue_with_email_navigation(self, setup):
        home = HomeScreen(setup)

        self.logger.info("Application launched and HomeScreen initialized.")

        try:
            assert home.is_button_visible(home.CONTINUE_WITH_EMAIL_BUTTON), "Continue with Email button not visible on home"
            self.logger.info("'Continue with Email' button is visible.")
        except AssertionError as e:
            self.logger.error(f"Assertion Failed: {str(e)}")
            raise

        try:
            self.logger.info("Tapping on 'Continue with Email' button.")
            home.tap_continue_with_email()
            setup.implicitly_wait(5)
            self.logger.info("Navigation after tapping 'Continue with Email' completed.")
        except Exception as e:
            self.logger.error(f"Failed to tap or navigate: {str(e)}")
            raise

        try:
            assert home.verify_welcome_message(), "'Welcome back' not visible on the screen"
            self.logger.info("'Welcome back' message is visible.")
        except AssertionError as e:
            self.logger.error(f"Assertion Failed: {str(e)}")
            raise

        try:
            self.logger.info("Navigating back to Home screen.")
            setup.back()
            setup.implicitly_wait(3)
            self.logger.info("Navigated back to Home screen.")
        except Exception as e:
            self.logger.error(f"Failed to navigate back: {str(e)}")
            raise

        try:
            assert home.is_button_visible(home.CONTINUE_WITH_EMAIL_BUTTON), "Continue with Email button not visible on home"
            self.logger.info("'Continue with Email' button is visible again.")

            assert home.is_button_visible(home.CONTINUE_WITH_GOOGLE_BUTTON), "Continue with Google button not visible on home"
            self.logger.info("'Continue with Google' button is visible again.")

            assert home.is_button_visible(home.TERMS_AND_CONDITIONS_BUTTON), "Terms and Conditions button not visible on home"
            self.logger.info("'Terms and Conditions' button is visible again.")

            assert home.is_button_visible(home.PRIVACY_POLICY_BUTTON), "Privacy Policy button not visible on home"
            self.logger.info("'Privacy Policy' button is visible again.")
        except AssertionError as e:
            self.logger.error(f"Assertion Failed: {str(e)}")
            raise

    def test_terms_and_conditions_navigation(self, setup):
        """
        Test: Verify that tapping 'Terms and Conditions' navigates to the correct screen and back to home
        """
        home = HomeScreen(setup)
        self.logger.info("Starting test: Terms and Conditions navigation")

        try:
            self.logger.info("Tapping 'Terms and Conditions' button.")
            home.tap_terms_and_conditions()
            setup.implicitly_wait(5)

            self.logger.info("Verifying 'Terms and Conditions' text on the new screen.")
            assert home.verify_terms_and_conditions_text(), "Expected text 'Terms and Conditions' not visible"
            self.logger.info("'Terms and Conditions' text verified.")

            self.logger.info("Navigating back to Home screen.")
            setup.back()
            setup.implicitly_wait(3)

            self.logger.info("Rechecking Home screen buttons.")
            assert home.is_button_visible(
                home.CONTINUE_WITH_EMAIL_BUTTON), "Continue with Email button not visible on home"
            assert home.is_button_visible(
                home.CONTINUE_WITH_GOOGLE_BUTTON), "Continue with Google button not visible on home"
            assert home.is_button_visible(
                home.TERMS_AND_CONDITIONS_BUTTON), "Terms and Conditions button not visible on home"
            assert home.is_button_visible(home.PRIVACY_POLICY_BUTTON), "Privacy Policy button not visible on home"
            self.logger.info("All home screen buttons are visible again.")

        except AssertionError as e:
            self.logger.error(f"Assertion Failed: {str(e)}")
            raise

    def test_privacy_policy_navigation(self, setup):
        """
        Test: Verify that tapping 'Privacy Policy' navigates to the correct screen and back to home
        """
        home = HomeScreen(setup)
        self.logger.info("Starting test: Privacy Policy navigation")

        try:
            self.logger.info("Tapping 'Privacy Policy' button.")
            home.tap_privacy_policy()
            setup.implicitly_wait(5)

            self.logger.info("Verifying 'Privacy Policy' text on the new screen.")
            assert home.verify_privacy_policy_text(), "Expected text 'Privacy Policy' not visible"
            self.logger.info("'Privacy Policy' text verified.")

            self.logger.info("Navigating back to Home screen.")
            setup.back()
            setup.implicitly_wait(3)

            self.logger.info("Rechecking Home screen buttons.")
            assert home.is_button_visible(
                home.CONTINUE_WITH_EMAIL_BUTTON), "Continue with Email button not visible on home"
            assert home.is_button_visible(
                home.CONTINUE_WITH_GOOGLE_BUTTON), "Continue with Google button not visible on home"
            assert home.is_button_visible(
                home.TERMS_AND_CONDITIONS_BUTTON), "Terms and Conditions button not visible on home"
            assert home.is_button_visible(home.PRIVACY_POLICY_BUTTON), "Privacy Policy button not visible on home"
            self.logger.info("All home screen buttons are visible again.")

        except AssertionError as e:
            self.logger.error(f"Assertion Failed: {str(e)}")
            raise
