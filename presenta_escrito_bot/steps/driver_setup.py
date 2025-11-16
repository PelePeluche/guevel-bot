# File: setup_driver.py

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

def setup_driver():
    service = Service(ChromeDriverManager().install())

    options = Options()
    # Permitir certificados inseguros y evitar bloqueos por HTTPS
    options.accept_insecure_certs = True
    options.add_argument("--ignore-certificate-errors")
    options.add_argument("--allow-insecure-localhost")

    driver = webdriver.Chrome(service=service, options=options)
    driver.maximize_window()
    return driver
