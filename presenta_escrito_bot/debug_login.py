from steps.driver_setup import setup_driver
from steps.user_login import user_login
from config import users

if __name__ == "__main__":
    driver = setup_driver()
    try:
        user_login(driver, users["GUEVEL"])
        input("Login ejecutado. Mirá qué pasa en el navegador y luego presioná ENTER aquí para cerrar...")
    finally:
        driver.quit()
