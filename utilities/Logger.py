import logging
import os

class RecordLogger:
    @staticmethod
    def log_generator_info():
        logger = logging.getLogger(__name__)
        logger.setLevel(logging.DEBUG)
        ch = logging.FileHandler(r'app.log', mode='w')
        ch.setLevel(logging.DEBUG)
        formatter = logging.Formatter('%(asctime)s - %(levelname)s: %(message)s', '%m/%d/%Y %I:%M:%S %p')
        ch.setFormatter(formatter)
        logger.addHandler(ch)
        return logger
