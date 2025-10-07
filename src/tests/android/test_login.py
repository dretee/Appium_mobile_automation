import os
import pytest
import requests
from pathlib import Path


from dotenv import load_dotenv


from utilities.read_config_properties import ReadProperties
from utilities.Logger import RecordLogger
from src.pages.android.login_and_forgot_password_page_object import LoginScreen



class TestLogin:

        logger = RecordLogger.log_generator_info()

        @pytest.mark.login
        @pytest.mark.regression
        def test_login_elements_are_visible(self, setup):
            """
            Test: Check that all login screen elements are rendered and visible.
            """

            login = LoginScreen(setup)
            self.logger.info("Application launched and LoginScreen initialized.")

            try:
                self.logger.info("Tapping on 'Continue with Email' button.")
                login.tap_continue_with_email()

                self.logger.info("Checking if login screen elements exist.")
                login.login_elements_exist()

                self.logger.info("Navigation after tapping 'Continue with Email' completed.")

                self.logger.info("Navigating back to Home screen.")
                setup.back()

            except AssertionError as ae:
                self.logger.error(f"Assertion Failed: {str(ae)}")
                raise

            except Exception as e:
                self.logger.error(f"Failed to tap 'Continue with Email' or navigate: {str(e)}")
                raise

        @pytest.mark.login
        @pytest.mark.regression
        def test_user_can_login_with_valid_credentials(self, setup):
            """
            Test: User can successfully log in with valid credentials.
            """

            login = LoginScreen(setup)

            try:
                self.logger.info("Attempting login with valid credentials.")
                login.tap_continue_with_email()
                email = os.getenv("USER_EMAIL")
                password = os.getenv("USER_PASSWORD")
                login.login(email, password)

                #login.click_on_while_using_the_app_button()

                self.logger.info("Login submitted. User is redirected to the home page")

                login.tap_on_profile_icon_and_setting()
                login.scroll_and_tap_on_log_out()
                self.logger.info("User is logged out of their accounts")

            except Exception as e:
                self.logger.error(f"Login with valid credentials failed: {str(e)}")
                raise

        @pytest.mark.login
        @pytest.mark.regression
        def test_login_with_empty_email_and_password(self, setup):
            """
            Test: Login attempt with both email and password fields empty.
            """

            login = LoginScreen(setup)

            try:
                self.logger.info("Testing login with empty email and password.")
                login.tap_continue_with_email()
                login.negative_login("empty inputs", "", "")

                self.logger.info("Checking if  user is still on the login screen.")
                login.login_elements_exist()
                setup.back()
                setup.back()

            except AssertionError as ae:
                self.logger.error(f"Assertion Failed: {str(ae)}")
                raise
            except Exception as e:
                self.logger.error(f"Exception occurred: {str(e)}")
                raise

        @pytest.mark.login
        @pytest.mark.regression
        def test_login_with_invalid_email_format(self, setup):
            """
            Test: Login attempt with improperly formatted email.
            """

            login = LoginScreen(setup)

            try:
                self.logger.info("Testing login with invalid email format.")
                login.tap_continue_with_email()
                login.negative_login("invalid_email", "112mudhn", "Password!7")
                self.logger.info("Checking if login screen elements exist.")
                login.login_elements_exist()
                setup.back()
                setup.back()

            except AssertionError as ae:
                self.logger.error(f"Assertion Failed: {str(ae)}")
                raise
            except Exception as e:
                self.logger.error(f"Exception occurred: {str(e)}")
                raise

        @pytest.mark.login
        @pytest.mark.regression
        def est_login_with_invalid_email_domain(self, setup):
            """
            Test: Login attempt with improperly formatted email.
            """

            login = LoginScreen(setup)

            try:
                self.logger.info("Testing login with invalid email domain.")
                login.tap_continue_with_email()
                login.negative_login("wrong domain", "112mud@hn", "Password!7")
                self.logger.info("Checking if login screen elements exist.")
                login.login_elements_exist()
                setup.back()
                setup.back()

            except AssertionError as ae:
                self.logger.error(f"Assertion Failed: {str(ae)}")
                raise
            except Exception as e:
                self.logger.error(f"Exception occurred: {str(e)}")
                raise

        @pytest.mark.login
        @pytest.mark.regression
        def test_login_with_valid_email_and_empty_password(self, setup):
            """
            Test: Login attempt with valid email but empty password.
            """

            login = LoginScreen(setup)

            try:
                self.logger.info("Testing login with valid email and empty password.")
                login.tap_continue_with_email()
                login.negative_login("empty password", "testuser@gmial.com", "")
                login.login_elements_exist()
                setup.back()
                setup.back()

            except AssertionError as ae:
                self.logger.error(f"Assertion Failed: {str(ae)}")
                raise
            except Exception as e:
                self.logger.error(f"Exception occurred: {str(e)}")
                raise

        @pytest.mark.login
        @pytest.mark.regression
        def test_login_with_empty_email_and_password_provided(self, setup):
            """
            Test: Login attempt with email field empty and password provided.
            """

            login = LoginScreen(setup)

            try:
                self.logger.info("Testing login with empty email and a password.")
                login.tap_continue_with_email()
                login.negative_login("empty email", "", "somepassword")
                login.login_elements_exist()
                setup.back()
                setup.back()

            except AssertionError as ae:
                self.logger.error(f"Assertion Failed: {str(ae)}")
                raise
            except Exception as e:
                self.logger.error(f"Exception occurred: {str(e)}")
                raise

        @pytest.mark.login
        @pytest.mark.regression
        def test_login_with_wrong_credentials(self, setup):
            """
            Test: Login attempt with incorrect email and password.
            """

            login = LoginScreen(setup)

            try:
                self.logger.info("Testing login with wrong email and password.")
                login.tap_continue_with_email()
                login.negative_login("wrong credentials", "wronguser@gmail.com", "wrongpass")
                setup.back()
                setup.back()

            except AssertionError as ae:
                self.logger.error(f"Assertion Failed: {str(ae)}")
                raise
            except Exception as e:
                self.logger.error(f"Exception occurred: {str(e)}")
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

LOGIN_URL = f"{BASE_API_URL}/api/usermgmt/v2/account/login"


class TestLoginAPI:

    @pytest.mark.login_api
    @pytest.mark.regression
    def validate_response(self, response):
        """
        Utility: Logs and handles all API server-side errors
        """
        if response.status_code >= 500:
            raise ValueError("Server error: Check backend service or credentials format.")
        return response

    @pytest.mark.login_api
    @pytest.mark.regression
    def test_valid_login(self):
        """
        Test: Login with correct email & password
        """
        payload = {
            "email": os.getenv("USER_EMAIL"),
            "password": os.getenv("USER_PASSWORD"),
        }
        response = requests.post(LOGIN_URL, json=payload)
        self.validate_response(response)
        assert response.status_code == 200
        assert "access_token" in response.json()

    @pytest.mark.login_api
    @pytest.mark.regression
    def test_login_with_empty_body(self):
        """
        Test: Submit an empty JSON object as login payload
        """
        response = requests.post(LOGIN_URL, json={})
        self.validate_response(response)
        assert response.status_code in [400, 422]
        assert "email" in response.text.lower() or "required" in response.text.lower()

    @pytest.mark.login_api
    @pytest.mark.regression
    def test_login_with_email_only(self):
        """
        Test: Submit only the email field in request payload
        """
        payload = {"email": ReadProperties.get_valid_email()
                   }

        response = requests.post(LOGIN_URL, json=payload)
        self.validate_response(response)
        assert response.status_code in [400, 422]


    @pytest.mark.login_api
    @pytest.mark.regression
    def test_login_with_password_only(self):
        """
        Test: Submit only the password field in request payload
        """
        payload = {"password": ReadProperties.get_valid_password()}
        response = requests.post(LOGIN_URL, json=payload)
        self.validate_response(response)
        assert response.status_code in [400, 422]
        assert "email" in response.text.lower()

    @pytest.mark.login_api
    @pytest.mark.regression
    def test_login_with_wrong_credentials(self):
        """
        Test: Submit invalid email/password combination
        """
        payload = {
            "email": ReadProperties.get_invalid_email(),
            "password": ReadProperties.get_invalid_password()
        }
        response = requests.post(LOGIN_URL, json=payload)
        self.validate_response(response)
        assert response.status_code in [404, 403]
        assert response.json()["detail"] == "user not found"

    @pytest.mark.login_api
    @pytest.mark.regression
    def test_login_with_invalid_credentials(self):
        """
        Test: Submit invalid email/password combination
        """
        payload = {
            "email": "invalid_email()",
            "password": "invalid_password()"
        }
        response = requests.post(LOGIN_URL, json=payload)
        self.validate_response(response)
        assert response.status_code in [400]
        assert response.json()["detail"] == "Invalid Email and Password"

    @pytest.mark.login_api
    @pytest.mark.regression
    def test_login_with_malformed_json(self):
        """
        Test: Send malformed JSON string in payload
        """
        headers = {'Content-Type': 'application/json'}
        bad_json = '{"email": "a@b.com", "password": "123"'  # Missing closing brace
        response = requests.post(LOGIN_URL, data=bad_json, headers=headers)
        self.validate_response(response)
        assert response.status_code in [400, 422]
        assert "invalid request body" in response.text.lower()

    @pytest.mark.login_api
    @pytest.mark.regression
    def test_login_with_extra_fields(self):
        """
        Test: Submit payload with extra unexpected fields
        """
        payload = {
            "email": ReadProperties.get_valid_email(),
            "password": ReadProperties.get_valid_password(),
            "role": "admin",  # Unexpected
            "token": "xyz"     # Unexpected
        }
        response = requests.post(LOGIN_URL, json=payload)
        self.validate_response(response)
        assert response.status_code in [401, 400, 422]
        assert "token" in response.text.lower() or "invalid" in response.text.lower()

    @pytest.mark.login_api
    @pytest.mark.regression
    def test_login_with_get_method(self):
        """
        Test: Use incorrect HTTP method (GET instead of POST)
        """
        response = requests.get(LOGIN_URL)
        self.validate_response(response)
        assert response.status_code in [405, 400]
        assert "not allowed" in response.text.lower() or "method" in response.text.lower()



