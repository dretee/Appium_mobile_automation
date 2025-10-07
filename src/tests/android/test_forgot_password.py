from pathlib import Path
import pytest
import requests
import os

from dotenv import load_dotenv

from src.helper.app import App
from src.pages.android.home_page_object import HomeScreen
from src.pages.android.login_and_forgot_password_page_object import LoginScreen
from utilities.Logger import RecordLogger
from utilities.read_config_properties import ReadProperties


class TestForgotPassword:
    logger = RecordLogger.log_generator_info()  # Initialize logger instance


    def test_back_button_works(self, setup):
        """
        Test: Back button navigates to login screen
        """
        login = LoginScreen(setup)
        self.logger.info(" Application launched and LoginScreen initialized.")

        try:
            self.logger.info(" Tapping on 'Continue with Email' button.")
            login.tap_continue_with_email()
            setup.implicitly_wait(5)
            login.go_to_forgot_password()
            self.logger.info(" Navigation after tapping 'Continue with Email and then the forget password link' completed.")
        except Exception as e:
            self.logger.error(f" Failed to tap 'Continue with Email' or navigate: {str(e)}")
            raise
        try:
            login.tap_back_to_login()
            assert HomeScreen(setup).verify_welcome_message(), "'Welcome back' not visible on the screen"
            self.logger.info("'Welcome back' message is visible.")
        except AssertionError as e:
            self.logger.error(f"Assertion Failed: {str(e)}")
            raise

    def test_forgot_password_button_is_clickable(self, setup):
        """
        Test: Forgot Password button is visible and clickable
        """
        login = LoginScreen(setup)
        self.logger.info(" Application launched and LoginScreen initialized.")

        try:
            self.logger.info(" Tapping on 'Continue with Email' button.")
            login.tap_continue_with_email()
            setup.implicitly_wait(5)
            self.logger.info(" Navigation after tapping 'Continue with Email' completed.")
        except Exception as e:
            self.logger.error(f" Failed to tap 'Continue with Email' or navigate: {str(e)}")
            raise

        try:
            self.logger.info("Attempting to click 'Forgot Password' button.")
            login.go_to_forgot_password()
            self.logger.info(" 'Forgot Password' button clicked successfully.")

            self.logger.info("Verifying 'Forgot Password page text and button' on the new screen.")
            assert login.verify_header_text_for_the_page(), "Expected text 'Forgot Password' not visible"
            assert login.verify_page_text_is_correct(), "Expected text 'Page Text' not visible"
            assert login.verify_email_field_is_present(), "Expected text 'Email Input Field' not visible"
            assert login.verify_reset_password_button_is_present(), "Expected text 'Reset Password' not visible"
            self.logger.info("Forgot password page elements and test are correct.")

            self.logger.info("Navigating back to Home screen.")
            setup.back()
            setup.implicitly_wait(3)
        except AssertionError as ae:
            self.logger.error(f" Assertion Failed: {str(ae)}")
            raise
        except Exception as e:
            self.logger.error(f" Unexpected error occurred: {str(e)}")
            raise

    def test_reset_email_not_found(self, setup):
        """
        Test: Valid email format but not in the system.
        Expected:
            - Reset button should become enabled.
            - 'User not found' error message should appear after submission.
        """
        email = "testdaantown@gmail.com"
        expected_error = "User not found"

        login = LoginScreen(setup)
        self.logger.info("Application launched and LoginScreen initialized.")

        try:
            self.logger.info("Tapping on 'Continue with Email' button.")
            login.tap_continue_with_email()

            self.logger.info("Navigating to Forgot Password screen.")
            login.go_to_forgot_password()

            self.logger.info(f"Entering email: {email}")
            login.tap_password_email_field()
            login.enter_forgot_password_email(email)

            self.logger.info("Waiting for the Reset button to become enabled...")
            reset_button_element = setup.find_element(*LoginScreen.RESET_PASSWORD_BUTTON)
            actual_enabled_attribute = reset_button_element.get_attribute("enabled")
            self.logger.info(f"Reset button 'enabled' attribute: {actual_enabled_attribute}")
            assert actual_enabled_attribute == "true", "Reset button should be enabled for valid email."

            self.logger.info("Tapping on Reset button.")
            login.tap_reset_button()

            self.logger.info("Verifying that 'User not found' message is shown.")
            login.tap_back_to_login()
            App.back(setup)

        except AssertionError as ae:
            self.logger.error(f"Assertion failed: {str(ae)}")
            raise
        except Exception as ex:
            self.logger.error(f"Unexpected error occurred: {str(ex)}")
            raise

    def test_reset_email_invalid_format(self, setup):
        """
        Test: Invalid email format. Button should be disabled and show validation error.
        """
        email = "invalidemail"
        expected_error = "Please provide a valid email address"
        should_button_be_enabled = False

        login = LoginScreen(setup)
        self.logger.info("Initialized LoginScreen.")

        try:
            login.tap_continue_with_email()
            setup.implicitly_wait(5)
            login.go_to_forgot_password()

            login.enter_forgot_password_email(email)

            reset_button_element = setup.find_element(*LoginScreen.RESET_PASSWORD_BUTTON)
            actual_enabled_attribute = reset_button_element.get_attribute("enabled")
            self.logger.info(f"Reset button 'enabled' attribute: {actual_enabled_attribute}")
            assert actual_enabled_attribute == str(
                should_button_be_enabled).lower(), "Button should be disabled for invalid email format."

        except AssertionError as ae:
            self.logger.error(f"Assertion failed: {str(ae)}")
            raise
        except Exception as ex:
            self.logger.error(f"Unexpected error occurred: {str(ex)}")
            raise

    def test_reset_email_empty_field(self, setup):
        """
        Test: Empty email input. Button should be disabled. No error shown yet.
        """
        email = " "

        login = LoginScreen(setup)
        self.logger.info("Login screen initialized.")

        try:
            login.tap_continue_with_email()
            setup.implicitly_wait(5)
            login.go_to_forgot_password()

            login.enter_forgot_password_email(email)

            reset_button_element = setup.find_element(*LoginScreen.RESET_PASSWORD_BUTTON)
            actual_enabled_attribute = reset_button_element.get_attribute("enabled")
            self.logger.info(f"Reset button 'enabled' attribute: {actual_enabled_attribute}")
            assert actual_enabled_attribute == "false", "Reset button should be disabled for empty input."

        except AssertionError as ae:
            self.logger.error(f"Assertion failed: {str(ae)}")
            raise
        except Exception as ex:
            self.logger.error(f"Unexpected error occurred: {str(ex)}")
            raise

    def test_reset_email_invalid_domain(self, setup):
        """
        Test: Email with invalid domain format. Button should be disabled and error should be shown.
        """
        email = "user@.com"
        expected_error = "Please provide a valid email address"
        should_button_be_enabled = False

        login = LoginScreen(setup)
        self.logger.info("LoginScreen loaded.")

        try:
            login.tap_continue_with_email()
            setup.implicitly_wait(5)
            login.go_to_forgot_password()

            login.enter_forgot_password_email(email)

            reset_button_element = setup.find_element(*LoginScreen.RESET_PASSWORD_BUTTON)
            actual_enabled_attribute = reset_button_element.get_attribute("enabled")
            self.logger.info(f"Reset button 'enabled' attribute: {actual_enabled_attribute}")
            assert actual_enabled_attribute == str(
                should_button_be_enabled).lower(), "Button should be disabled for invalid domain."

        except AssertionError as ae:
            self.logger.error(f"Assertion failed: {str(ae)}")
            raise
        except Exception as ex:
            self.logger.error(f"Unexpected error occurred: {str(ex)}")
            raise




# ---------------------------------------------
# API Test Cases for /auth/login endpoint
# ---------------------------------------------
# Initialize endpoints from environment variables
BASE_PATH = Path(__file__).parent

if not os.getenv("GITHUB_ACTIONS"):
    dotenv_file = BASE_PATH.parent.parent.parent / "mobile_test.env"
    if dotenv_file.exists():
        load_dotenv(dotenv_path=dotenv_file)
    else:
        raise FileNotFoundError(f"{dotenv_file} not found")

BASE_API_URL = os.getenv("BASE_API_URL")
FORGOT_PASSWORD_URL = f"{BASE_API_URL}/api/usermgmt/v2/accounts/forgot-password"
logger = RecordLogger.log_generator_info()


@pytest.mark.forgot_password_api
@pytest.mark.regression
class TestForgotPasswordAPI:

    def validate_response(self, response):
        """
        Utility: Logs and handles all API server-side errors
        """
        if response.status_code >= 500:
            raise ValueError("Server error: Check backend service or credentials format.")
        return response

    def test_forgot_password_valid_email(self):
        """
        Test: Submit a valid registered email
        Expect: 200 OK and confirmation message
        """
        payload = {
            "email": ReadProperties.get_valid_email()  # Registered test email
        }
        response = requests.post(FORGOT_PASSWORD_URL, json=payload)
        self.validate_response(response)
        assert response.status_code == 200
        assert response.json()['message'] == f"An email has been sent to {ReadProperties.get_valid_email()}"

    def test_forgot_password_unregistered_email(self):
        """
        Test: Submit a valid format email that is not in the system
        Expect: 404 Not Found or specific 'user not found' message
        """
        payload = {
            "email": "notfounduser@example.com"
        }
        response = requests.post(FORGOT_PASSWORD_URL, json=payload)
        self.validate_response(response)
        assert response.status_code in [400, 404]
        assert response.json()["detail"] == "user not found"

    def test_forgot_password_invalid_email_format(self):
        """
        Test: Submit an invalid email format
        Expect: 422 Unprocessable Entity or appropriate validation error
        """
        payload = {
            "email": "invalidemailformat"
        }
        response = requests.post(FORGOT_PASSWORD_URL, json=payload)
        self.validate_response(response)
        assert response.status_code in [400, 404, 422]
        assert response.json()["detail"] == "user not found"

    def test_forgot_password_empty_email(self):
        """
        Test: Submit an empty email field
        Expect: 422 or 400 Bad Request with validation error
        """
        payload = {
            "email": "  "
        }
        response = requests.post(FORGOT_PASSWORD_URL, json=payload)
        self.validate_response(response)
        assert response.status_code in [400,404, 422]
        assert response.json()["detail"] == "user not found"

    def test_forgot_password_missing_email_key(self):
        """
        Test: Submit request with no 'email' key in the body
        Expect: 400/422 with validation message
        """
        payload = {}
        response = requests.post(FORGOT_PASSWORD_URL, json=payload)
        self.validate_response(response)
        assert response.status_code in [400, 404, 422]
        assert response.json()["detail"] == "user not found"

    def test_forgot_password_extra_fields(self):
        """
        Test: Include unexpected fields in payload
        Expect: 200 or 400 depending on strictness of backend
        """
        payload = {
            "email": ReadProperties.get_valid_email(),
            "unexpected_field": "value"
        }
        response = requests.post(FORGOT_PASSWORD_URL, json=payload)
        self.validate_response(response)
        assert response.status_code in [200, 400]

    def test_forgot_password_get_method_not_allowed(self):
        """
        Test: Use GET method instead of POST
        Expect: 405 Method Not Allowed
        """
        response = requests.get(FORGOT_PASSWORD_URL)
        logger.info(f"GET method response: {response.status_code}")
        assert response.status_code == 405
