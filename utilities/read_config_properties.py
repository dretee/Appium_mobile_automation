import configparser
from pathlib import Path


def get_valid_email():
    return ReadProperties.config.get('credentials', 'valid_email')


class ReadProperties:
    BASE_PATH = Path(__file__).parent
    config = configparser.ConfigParser()
    config.read(BASE_PATH.parent/ "configurations/config.ini")

    @staticmethod
    def get_valid_password():
        return ReadProperties.config.get('credentials', 'valid_password')

    @staticmethod
    def get_invalid_email():
        return ReadProperties.config.get('credentials', 'invalid_email')

    @staticmethod
    def get_invalid_password():
        return ReadProperties.config.get('credentials', 'invalid_password')


    @staticmethod
    def get_valid_email():
        return ReadProperties.config.get('credentials', 'valid_email')
