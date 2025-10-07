import pytest
from src.pages.android.Signup_page_object import SignupScreen
from utilities.Logger import RecordLogger
from src.pages.android.login_and_forgot_password_page_object import LoginScreen



class TestLogin:

        logger = RecordLogger.log_generator_info()

        @pytest.mark.signup
        @pytest.mark.regression
        def test_signup_elements_are_visible(self, setup):
            """
            Test: Check that all signup screen elements are rendered and visible (i.e. email, Full name, Unique username).
            """

            login = LoginScreen(setup)
            signup = SignupScreen(setup)
            self.logger.info("Application launched and LoginScreen initialized.")

            try:
                self.logger.info("Tapping on 'Continue with Email' button.")
                login.tap_continue_with_email()

                self.logger.info("Tapping on the 'Sign up link text'.")
                signup.tap_signup_link()

                self.logger.info("Navigation after tapping 'Sign up link text' completed. i.e. email, Full name, Unique username")
                signup.assert_navigation_to_first_form()  #  this is to check for the availability of all the elements on the page and if they are active
                signup.assert_text_on_signup_first_form() # this is to check for all the text on the page
                setup.back()
                setup.back()

            except AssertionError as e:
                self.logger.error(f"Assertion Failed: {str(e)}")
                raise


        @pytest.mark.signup
        @pytest.mark.regression
        def test_navigation_to_agreement_form(self, setup):
            """
            Test: Check that all signup screen elements are rendered and visible (i.e. email, Full name, Unique username).
            """

            login = LoginScreen(setup)
            signup = SignupScreen(setup)
            self.logger.info("Application launched and LoginScreen initialized.")

            try:
                self.logger.info("Tapping on 'Continue with Email' button.")
                login.tap_continue_with_email()

                self.logger.info("Tapping on the 'Sign up link text'.")
                signup.tap_signup_link()

                self.logger.info( "Navigation after tapping 'Sign up link text' completed. i.e. email, Full name, Unique username")
                signup.signup_first_page_inputs("testingemail@gmail.com", "Testing Email", "tessing")
                signup.tap_proceed_button()
                signup.assert_navigation_to_agreement_form()

            except AssertionError as ae:
                self.logger.error(f"Assertion Failed: {str(ae)}")
                raise

            except Exception as e:
                self.logger.error(f"Failed to navigate to the 'Agreement form' or navigate: {str(e)}")
                raise


        @pytest.mark.signup
        @pytest.mark.regression
        def test_navigation_to_last_biodata_form(self, setup):
            """
            Test: Check that all signup screen elements are rendered and visible (i.e. email, Full name, Unique username).
            """

            login = LoginScreen(setup)
            signup = SignupScreen(setup)
            self.logger.info("Application launched and LoginScreen initialized.")

            try:
                self.logger.info("Tapping on 'Continue with Email' button.")
                login.tap_continue_with_email()

                self.logger.info("Tapping on the 'Sign up link text'.")
                signup.tap_signup_link()
                signup.signup_first_page_inputs("testingemail@gmail.com", "Testing Email", "tessing")
                signup.tap_proceed_button()
                signup.tap_continue_button()
                self.logger.info("Checking the second page for the bio data entry for the birthday, gender and password.")
                signup.signup_element_exists_on_second_page()

            except AssertionError as ae:
                self.logger.error(f"Assertion Failed: {str(ae)}")
                raise

            except Exception as e:
                self.logger.error(f"Failed to navigate to the 'Second Bio data page' or : {str(e)}")
                raise

        @pytest.mark.signup
        @pytest.mark.regression
        def test_signup_without_email(self, setup):
            """
            Test: Check that all signup screen elements are rendered and visible (i.e. email, Full name, Unique username).
            """

            login = LoginScreen(setup)
            signup = SignupScreen(setup)
            self.logger.info("Application launched and LoginScreen initialized.")

            try:
                self.logger.info("Tapping on 'Continue with Email' button.")
                login.tap_continue_with_email()

                self.logger.info("Tapping on the 'Sign up link text'.")
                signup.tap_signup_link()
                self.logger.info("Input all fields apart from the email.")
                signup.signup_first_page_inputs("", "testing name", "tessing")
                self.logger.info("Input all fields apart from the email.")
                signup.is_the_proceed_button_active()

            except AssertionError as ae:
                self.logger.error(f"Assertion Failed: {str(ae)}")
                raise

            except Exception as e:
                self.logger.error(f"Failed to navigate to the 'Second Bio data page' or : {str(e)}")
                raise


        @pytest.mark.signup
        @pytest.mark.regression
        def test_signup_without_full_name(self, setup):
            """
            Test: Check that all signup screen elements are rendered and visible (i.e. email, Full name, Unique username).
            """

            login = LoginScreen(setup)
            signup = SignupScreen(setup)
            self.logger.info("Application launched and LoginScreen initialized.")

            try:
                self.logger.info("Tapping on 'Continue with Email' button.")
                login.tap_continue_with_email()

                self.logger.info("Tapping on the 'Sign up link text'.")
                signup.tap_signup_link()
                self.logger.info("Input all fields apart from the email.")
                signup.signup_first_page_inputs("testingemail@gmail.com", "", "Tessing")
                self.logger.info("Input all fields apart from the full name.")
                signup.is_the_proceed_button_active()

            except AssertionError as ae:
                self.logger.error(f"Assertion Failed: {str(ae)}")
                raise

            except Exception as e:
                self.logger.error(f"Failed to navigate to the 'Second Bio data page' or : {str(e)}")
                raise

        @pytest.mark.signup
        @pytest.mark.regression
        def test_signup_without_username(self, setup):
            """
            Test: Check that all signup screen elements are rendered and visible (i.e. email, Full name, Unique username).
            """

            login = LoginScreen(setup)
            signup = SignupScreen(setup)
            self.logger.info("Application launched and LoginScreen initialized.")

            try:
                self.logger.info("Tapping on 'Continue with Email' button.")
                login.tap_continue_with_email()

                self.logger.info("Tapping on the 'Sign up link text'.")
                signup.tap_signup_link()
                self.logger.info("Input all fields apart from the email.")
                signup.signup_first_page_inputs("testingemail@gmail.com", "Testing name", "")
                self.logger.info("Input all fields apart from the full name.")
                signup.is_the_proceed_button_active()

            except AssertionError as ae:
                self.logger.error(f"Assertion Failed: {str(ae)}")
                raise

            except Exception as e:
                self.logger.error(f"Failed to navigate to the 'Second Bio data page' or : {str(e)}")
                raise

        @pytest.mark.signup
        @pytest.mark.regression
        def test_signup_with_invalid_length_for_username(self, setup):
            """
            Test: Check that all signup screen elements are rendered and visible (i.e. email, Full name, Unique username).
            """

            login = LoginScreen(setup)
            signup = SignupScreen(setup)
            self.logger.info("Application launched and LoginScreen initialized.")

            try:
                self.logger.info("Tapping on 'Continue with Email' button.")
                login.tap_continue_with_email()

                self.logger.info("Tapping on the 'Sign up link text'.")
                signup.tap_signup_link()
                self.logger.info("Input all fields apart from the email.")
                signup.signup_first_page_inputs("Testingemail@gmail.com", "t", "usre") # a verify short name
                self.logger.info("Input all fields apart from the full name.")
                signup.is_the_proceed_button_active()

            except AssertionError as ae:
                self.logger.error(f"Assertion Failed: {str(ae)}")
                raise

            except Exception as e:
                self.logger.error(f"Failed to navigate to the 'Second Bio data page' or : {str(e)}")
                raise

        @pytest.mark.signup
        @pytest.mark.regression
        def test_checking_elements_on_second_bio_data_page(self, setup):
            """
            Test: Check that all signup screen elements are rendered and visible (i.e. email, Full name, Unique username).
            """

            login = LoginScreen(setup)
            signup = SignupScreen(setup)
            self.logger.info("Application launched and LoginScreen initialized.")

            try:
                self.logger.info("Tapping on 'Continue with Email' button.")
                login.tap_continue_with_email()

                self.logger.info("Tapping on the 'Sign up link text'.")
                signup.tap_signup_link()
                signup.signup_first_page_inputs('email', 'full_name', 'username')
                signup.tap_proceed_button()
                signup.tap_continue_button()
                self.logger.info(
                    "Checking the second page for the bio data entry for the birthday, gender and password.")
                signup.signup_element_exists_on_second_page()

            except AssertionError as ae:
                self.logger.error(f"Assertion Failed: {str(ae)}")
                raise

            except Exception as e:
                self.logger.error(f"Failed to navigate to the 'Second Bio data page' or : {str(e)}")
                raise

        @pytest.mark.signup
        @pytest.mark.regression
        def test_signup_with_no_gender(self, setup):
            """
            Test: Check that all signup screen elements are rendered and visible (i.e. email, Full name, Unique username).
            """

            login = LoginScreen(setup)
            signup = SignupScreen(setup)
            self.logger.info("Application launched and LoginScreen initialized.")

            try:
                self.logger.info("Tapping on 'Continue with Email' button.")
                login.tap_continue_with_email()

                self.logger.info("Tapping on the 'Sign up link text'.")
                signup.tap_signup_link()
                signup.signup_first_page_inputs("email@gmail.com", 'full_name', 'username')
                signup.tap_proceed_button()
                signup.tap_continue_button()
                self.logger.info(
                    "Checking the second page for the bio data entry for the birthday, gender and password.")

                signup.input_gender("Male")
                signup.input_valid_password("pASSWORD1?")
                signup.input_dob()

            except AssertionError as ae:
                self.logger.error(f"Assertion Failed: {str(ae)}")
                raise

            except Exception as e:
                self.logger.error(f"Failed to navigate to the 'Second Bio data page' or : {str(e)}")
                raise

        @pytest.mark.signup
        @pytest.mark.regression
        def test_signup_with_no_date_of_birth(self, setup):
            """
            Test: Check that all signup screen elements are rendered and visible (i.e. email, Full name, Unique username).
            """

            login = LoginScreen(setup)
            signup = SignupScreen(setup)
            self.logger.info("Application launched and LoginScreen initialized.")

            try:
                self.logger.info("Tapping on 'Continue with Email' button.")
                login.tap_continue_with_email()

                self.logger.info("Tapping on the 'Sign up link text'.")
                signup.tap_signup_link()
                signup.signup_first_page_inputs('email', 'full_name', 'username')
                signup.tap_proceed_button()
                signup.tap_continue_button()
                self.logger.info(
                    "Checking the second page for the bio data entry for the birthday, gender and password.")

                signup.input_gender()
                signup.input_valid_password()
                signup.input_dob()

            except AssertionError as ae:
                self.logger.error(f"Assertion Failed: {str(ae)}")
                raise

            except Exception as e:
                self.logger.error(f"Failed to navigate to the 'Second Bio data page' or : {str(e)}")
                raise

        @pytest.mark.signup
        @pytest.mark.regression
        def test_signup_with_no_password(self, setup):
            """
            Test: Check that all signup screen elements are rendered and visible (i.e. email, Full name, Unique username).
            """

            login = LoginScreen(setup)
            signup = SignupScreen(setup)
            self.logger.info("Application launched and LoginScreen initialized.")

            try:
                self.logger.info("Tapping on 'Continue with Email' button.")
                login.tap_continue_with_email()

                self.logger.info("Tapping on the 'Sign up link text'.")
                signup.tap_signup_link()
                signup.signup_first_page_inputs('email', 'full_name', 'username')
                signup.tap_proceed_button()
                signup.tap_continue_button()
                self.logger.info(
                    "Checking the second page for the bio data entry for the birthday, gender and password.")

                signup.input_gender()
                signup.input_valid_password()
                signup.input_dob()

            except AssertionError as ae:
                self.logger.error(f"Assertion Failed: {str(ae)}")
                raise

            except Exception as e:
                self.logger.error(f"Failed to navigate to the 'Second Bio data page' or : {str(e)}")
                raise

        @pytest.mark.signup
        @pytest.mark.regression
        def test_signup_with_invalid_password(self, setup):
            """
            Test: Check that all signup screen elements are rendered and visible (i.e. email, Full name, Unique username).
            """

            login = LoginScreen(setup)
            signup = SignupScreen(setup)
            self.logger.info("Application launched and LoginScreen initialized.")

            try:
                self.logger.info("Tapping on 'Continue with Email' button.")
                login.tap_continue_with_email()

                self.logger.info("Tapping on the 'Sign up link text'.")
                signup.tap_signup_link()
                signup.signup_first_page_inputs('email', 'full_name', 'username')
                signup.tap_proceed_button()
                signup.tap_continue_button()
                self.logger.info(
                    "Checking the second page for the bio data entry for the birthday, gender and password.")

                signup.input_gender()
                signup.input_invalid_password()
                signup.input_dob()

            except AssertionError as ae:
                self.logger.error(f"Assertion Failed: {str(ae)}")
                raise

            except Exception as e:
                self.logger.error(f"Failed to navigate to the 'Second Bio data page' or : {str(e)}")
                raise