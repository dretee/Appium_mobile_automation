from _pytest import logging
from selenium.webdriver.support.wait import WebDriverWait
from ui_mobile_testings.src.helper.appiumdriver import Driver
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.pointer_input import PointerInput
#from appium.webdriver.common.touch_action import TouchAction
from ui_mobile_testings.utilities.Logger import RecordLogger


import time

def keyword_check(kwargs):
    kc = {}
    if 'index' in kwargs: kc['index'] = 'elements'
    if 'index' not in kwargs: kc['index'] = 'element'
    return ''.join(kc.values())


class App(Driver):


    logger = RecordLogger.log_generator_info()  # Initialize logger instance
    def __init__(self, driver):
        self.driver = driver


    def _wait_until_displayed(self, locator, timeout):
        """
        Wait until the element is visible on the screen.
        """
        # Assume App.is_displayed is polling internally
        App.is_displayed(self, locator, True, n=timeout * 2)

    def _get_element(self, locator, index=None):
        """
        Get single element or indexed one from list
        """
        return App.element(self, locator) if index is None else App.elements(self, locator)[index]

    def element(self, locator, n=3):
        """
        locate an element by polling if element not found
        maximum poll #2 with approx. ~10 secs
        """
        wait = WebDriverWait(self.driver, 20)

        x = iter(CustomCall())
        while n > 1:
            try:
                wait.until(EC.visibility_of_element_located(locator))
                return self.driver.find_element(*locator)
            except Exception as e:
                self.logger.error(f"element failed attempt {next(x)} - {locator}")
                n -= 1
                if n == 1: raise NoSuchElementException("Could not locate element with value: %s" % str(locator))

    def elements(self, locator, n=3):
        """
        locate element list by polling if the element list is not found
        maximum poll #2 with approx. ~10 secs
        """
        wait = WebDriverWait(self.driver, 20)

        x = iter(CustomCall())
        while n > 1:
            try:
                wait.until(EC.visibility_of_any_elements_located(locator))
                return self.driver.find_elements(*locator)
            except Exception as e:
                self.logger.error(f"element list failed attempt {next(x)} - {locator}")
                n -= 1
                if n == 1: raise NoSuchElementException("Could not locate element list with value: %s" % str(locator))

    def is_displayed(self, locator, expected=True, n=3, **kwargs):
        """
        assert boolean value by polling if match is not found
        maximum poll #3 with approx. ~10 secs
        """
        wait = WebDriverWait(self.driver, 20)

        x = iter(CustomCall())
        while n > 1:
            try:
                if len(kwargs) == 0:
                    wait.until(EC.visibility_of_element_located(locator))
                    assert self.driver.find_element(*locator).is_displayed() == expected
                else:
                    assert self.driver.find_elements(*locator)[kwargs['index']].is_displayed() == expected
                break
            except Exception as e:
                self.logger.error(f'is_displayed failed attempt {next(x)}- {locator}')
                time.sleep(0.5)
                n -= 1
                if n == 1: assert False == expected

    def is_exist(self, locator, expected=True, n=3, **kwargs):
        """
        returns boolean value by polling if match is not found or not
        maximum poll #3 with approx. ~10 secs
        """
        while n > 1:
            try:
                if len(kwargs) == 0 and self.driver.find_element(*locator).is_displayed() == expected:
                    return True
                elif self.driver.find_elements(*locator)[kwargs['index']].is_displayed() == expected:
                    return True
            except Exception as e:
                n -= 1
                if n == 1: return False

    def is_text_visible(self, text: str) -> bool:
        """
        Check if a specific text is visible anywhere on the current screen.

        Args:
            text (str): The text to search for.

        Returns:
            bool: True if text is found, False otherwise.
        """
        try:
            page_source = self.driver.page_source
            return text in page_source
        except Exception as e:
            self.logger.error(f"Error checking for text visibility: {e}")
            return False

    def is_enabled(self, locator, expected=True, n=3, **kwargs):
        """
        Checks whether the given element (or indexed element) is enabled.
        Polls up to `n` times (~10 secs total by default).

        Args:
            locator (tuple): Locator tuple (strategy, value)
            expected (bool): Expected enabled state (True/False)
            n (int): Number of retries
            **kwargs:
                index (int): If multiple elements are returned, index to use

        Returns:
            bool: True if element state matches expected, else False after retries
        """
        while n > 1:
            try:
                if not kwargs.get("index"):
                    if self.driver.find_element(*locator).is_enabled() == expected:
                        return True
                else:
                    index = kwargs['index']
                    if self.driver.find_elements(*locator)[index].is_enabled() == expected:
                        return True
            except Exception as e:
                pass
            finally:
                n -= 1
                if n == 1:
                    return False

    def tap(self, locator, index=None, timeout=10):
        """
        Perform a tap action on the specified element.

        :param locator: Tuple of (By strategy, locator value)
        :param index: Optional index for a list of matching elements
        :param timeout: Max wait time for element visibility
        """
        self._wait_until_displayed(locator, timeout)

        # Get element (single or by index)
        element = self._get_element(locator, index)

        # Calculate center of the element
        rect = element.rect
        center_x = rect['x'] + rect['width'] // 2
        center_y = rect['y'] + rect['height'] // 2

        # Perform tap using pointer action
        finger = PointerInput("touch", "finger")

        # Build actions
        actions = ActionBuilder(self.driver)
        actions.pointer_action.move_to_location(center_x, center_y)
        actions.pointer_action.pointer_down()
        actions.pointer_action.pointer_up()

        # Perform the action
        actions.perform()

    def double_tap(self, locator, n=3, **kwargs):
        App.is_displayed(self, locator, True, n=n)
        element = App.element(self, locator) if 'index' not in kwargs else App.elements(self, locator)[kwargs['index']]

        rect = element.rect
        x = rect['x'] + rect['width'] // 2
        y = rect['y'] + rect['height'] // 2

        for _ in range(2):
            finger = PointerInput(PointerInput.TOUCH, "finger")
            actions = ActionBuilder(self.driver)
            actions.add_action(finger)

            actions.pointer_action.move_to_location(x, y)
            actions.pointer_action.pointer_down()
            actions.pointer_action.pointer_up()
            actions.perform()
            time.sleep(0.2)  # small delay between taps

    def click(self, locator, n=3, **kwargs):
        """
        custom wrapped click method
        -> wait for element until display
        -> element(s)
        """
        App.sleep(kwargs)
        App.is_displayed(self, locator, True, n=n)

        return {
            'element': lambda x: App.element(self, locator).click(),
            'elements': lambda x: App.elements(self, locator)[kwargs['index']].click()
        }[keyword_check(kwargs)]('x')

    def wait_until_disappear(self, locator, n=3, **kwargs):
        wait = WebDriverWait(self.driver, 25)
        wait.until(EC.invisibility_of_element_located(locator))

    @staticmethod
    def sleep(kwargs):
        try:
            time.sleep(kwargs['sleep'])
        except KeyError:
            pass

    def send_keys(self, locator, text='', **kwargs):
        """
        custom wrapped send_keys method
        -> wait for element until display
        -> element(s)
        """
        App.is_displayed(self, locator, True)

        return {
            'element': lambda text: App.element(self, locator).clear() and App.element(self, locator).send_keys(text),
            'elements': lambda text: App.elements(self, locator)[kwargs['index']].clear() and App.elements(self, locator)[kwargs['index']].send_keys(text)
        }[keyword_check(kwargs)](text)


    def send_text_by_coordinates(self, x, y, text, delay=1):
        """
        Tap on a coordinate and send text to the input field.
        """
        # Create a finger (touch input)
        finger = PointerInput("touch", "finger")
        actions = ActionBuilder(self.driver, mouse=finger)

        # Move finger to the given coordinates
        actions.pointer_action.move_to_location(x, y)
        actions.pointer_action.pointer_down()
        actions.pointer_action.pause(0.2)
        actions.pointer_action.pointer_up()

        # Perform the tap
        actions.perform()

        time.sleep(delay)  # wait for input to focus

        # Now type into the active element
        self.driver.switch_to.active_element.send_keys(text)
        time.sleep(0.5)  # tiny delay for stability


    def get_screen_size(self):
        return self.driver.get_window_size()

    def back(self):
        """
        generally minimize app
        """
        self.driver.back()

    def close(self):
        self.driver.close_app()

    def reset(self):
        self.driver.reset()

    def launch_app(self):
        self.driver.launch_app()

    def tap_by_coordinates(self, x, y):
        finger = PointerInput("touch", "finger")  # <-- use "touch" here
        actions = ActionBuilder(self.driver, mouse=finger)

        # Move finger to the given coordinates
        actions.pointer_action.move_to_location(x, y)
        actions.pointer_action.pointer_down()
        actions.pointer_action.pointer_up()

        # Perform the tap action
        actions.perform()

    def swipe_by_coordinates(self, start_x, start_y, end_x, end_y, duration=800):
        finger = PointerInput("touch", "finger")
        actions = ActionBuilder(self.driver, mouse=finger)

        actions.pointer_action.move_to_location(start_x, start_y)
        actions.pointer_action.pointer_down()
        actions.pointer_action.pause(duration / 1000)  # convert ms to seconds
        actions.pointer_action.move_to_location(end_x, end_y)
        actions.pointer_action.pointer_up()

        actions.perform()

    def scroll_down(self, duration=800):
        """Scrolls down from middle to bottom of screen."""
        size = self.driver.get_window_size()
        start_x = size["width"] // 2
        start_y = size["height"] // 2
        end_y = int(size["height"] * 0.2)  # swipe upwards (scroll down)

        finger = PointerInput("touch", "finger")
        actions = ActionBuilder(self.driver, mouse=finger)

        actions.pointer_action.move_to_location(start_x, start_y)
        actions.pointer_action.pointer_down()
        actions.pointer_action.pause(duration / 1000)
        actions.pointer_action.move_to_location(start_x, end_y)
        actions.pointer_action.pointer_up()
        actions.perform()

    def scroll_up(self, duration=800):
        """Scrolls up from middle to top of screen."""
        size = self.driver.get_window_size()
        start_x = size["width"] // 2
        start_y = size["height"] // 2
        end_y = int(size["height"] * 0.8)  # swipe downwards (scroll up)

        finger = PointerInput("touch", "finger")
        actions = ActionBuilder(self.driver, mouse=finger)

        actions.pointer_action.move_to_location(start_x, start_y)
        actions.pointer_action.pointer_down()
        actions.pointer_action.pause(duration / 1000)
        actions.pointer_action.move_to_location(start_x, end_y)
        actions.pointer_action.pointer_up()
        actions.perform()

    def assert_text(self, locator, text, n=20, **kwargs):
        """
        assert element's text by polling if match is not found
        maximum poll #20 with approx. ~10 secs
        """
        App.is_displayed(self, locator, True)

        x = iter(CustomCall())
        while n > 1:
            try:
                if len(kwargs) == 0:
                    assert App.element(self, locator).text == text
                else:
                    assert App.elements(self, locator)[kwargs['index']].text == text
                break
            except Exception as e:
                self.logger.error(f'assert_text failed attempt {next(x)}- {locator}')
                time.sleep(0.5)
                n -= 1
                if len(kwargs) == 0:
                    if n == 1: assert App.element(self, locator).text == text
                else:
                    if n == 1: assert App.elements(self, locator)[kwargs['index']].text == text

    def assert_contentDescription(self, locator, expected, n=20, **kwargs):
        """
        Assert element's contentDescription by polling if match is not found.
        Maximum poll #20 (~10 secs).
        """
        App.is_displayed(self, locator, True)

        x = iter(CustomCall())
        while n > 1:
            try:
                if len(kwargs) == 0:
                    element = App.element(self, locator)
                else:
                    element = App.elements(self, locator)[kwargs['index']]

                actual = element.get_attribute("contentDescription")
                assert actual == expected, f"Expected '{expected}' but got '{actual}'"
                break
            except Exception as e:
                self.logger.error(
                    f'assert_contentDescription failed attempt {next(x)} - {locator} ({str(e)})'
                )
                time.sleep(0.5)
                n -= 1
                if n == 1:
                    actual = element.get_attribute("contentDescription")
                    assert actual == expected, f"Expected '{expected}' but got '{actual}'"

    def assert_size(self, locator, param):
        """
        assert elements size by polling if match is found
        maximum poll #20 with approx. ~10 secs
        """
        App.is_displayed(self, locator, True, index=0)

        case = param.rsplit(None, 1)[0]
        value = int(param.rsplit(None, 1)[1])

        if case in ['more than', 'greater than', 'above', '>']:
            assert App.elements(self, locator).__len__() > value
        elif case in ['less than', 'below', '<']:
            assert App.elements(self, locator).__len__() < value
        elif case in ['equal to', '==']:
            assert App.elements(self, locator).__len__() == value

    def assert_equal(self, actual, expected, n=5):
        x = iter(CustomCall())
        while n > 1:
            try:
                assert actual == expected
                break
            except Exception as e:
                self.logger.error(f"assert equal attempt {next(x)} - {actual} not matching {expected}")
                time.sleep(2)
                n -= 1
                if n == 1: assert actual == expected

    def assert_equal_ab(self, actual, expected_a, expected_b, n=5):
        x = iter(CustomCall())
        while n > 1:
            try:
                try:
                    assert actual == expected_a
                except Exception as e:
                    assert actual == expected_b
                break
            except Exception as e:
                self.logger.error(f"assert equal attempt {next(x)} - {actual} not matching {expected_a} or {expected_b}")
                time.sleep(2)
                n -= 1
                if n == 1: assert actual == expected_a

    @staticmethod
    def assert_boolean(actual, expected=True):
        assert actual == expected


class CustomCall:

    def __iter__(self):
        self.a = 1
        return self

    def __next__(self):
        k = self.a
        self.a += 1
        return k




#============ Wait functions for waiting for loading =====================

    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC


#   ============================= Screen Waiting Functions ==================================


class ScreenWaiter:
        def __init__(self, driver):
            self.driver = driver

        def wait_until_visible(self, locator, timeout=25):
            """
            Wait until an element is visible.
            locator: tuple (By.XPATH, "//...")
            """
            return WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )

        def wait_until_clickable(self, locator, timeout=25):
            """
            Wait until an element is clickable.
            """
            return WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )

        def wait_until_invisible(self, locator, timeout=25):
            """
            Wait until an element disappears (loading spinners, etc.)
            """
            return WebDriverWait(self.driver, timeout).until(
                EC.invisibility_of_element_located(locator)
            )

        def wait_until_present(self, locator, timeout=25):
            """
            Wait until an element exists in the DOM (may or may not be visible).
            """
            return WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )

