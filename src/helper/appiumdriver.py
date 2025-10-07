import os
from datetime import datetime

import pytest
from appium import webdriver
from appium.options.common.base import AppiumOptions
import allure  # Required for attaching screenshots

class Driver:
    """
    Handles starting and stopping the Appium driver with screenshot on failure.
    """

    def __init__(self):
        self.driver = None

    def start(self):
        options = AppiumOptions()
        options.load_capabilities({
            "platformName": "Android",
            "automationName": "UiAutomator2",
            "platformVersion": "12",
            "app": "C:/Users/BAB AL SAFA/Downloads/Tramatch[Staging]-Aug25.apk",
            "deviceName": "emulator-5554",
            "ensureWebviewsHavePages": True,
            "noReset": True,
            "nativeWebScreenshot": True,
            "appium:ignoreHiddenApiPolicyError": True,
            "appium:adbExecTimeout": 60000,
            "connectHardwareKeyboard": True
        })

        self.driver = webdriver.Remote("http://127.0.0.1:4724", options=options)
        return self.driver

    def stop(self):
        if self.driver:
            self.driver.quit()

    def take_screenshot_on_failure(self, request):
        test_name = request.node.name
        file_path = f"screenshots/{test_name}.png"
        self.driver.save_screenshot(file_path)


