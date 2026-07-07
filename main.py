from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from dotenv import load_dotenv
import os
import time

load_dotenv()

class WebAutomation:
    def __init__(self):
        chrome_options = Options()
        chrome_options.add_argument("--disable-search-engine-choice-screen")

        download_path = os.getcwd()
        prefs = {'download.default_directory': download_path}
        chrome_options.add_experimental_option('prefs', prefs)

        service = Service('chromedriver-linux64/chromedriver')
        self.driver = webdriver.Chrome(options=chrome_options, service=service)

    def login(self, username, password):
        self.driver.get('https://demoqa.com/login')
        username_field = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(
            (By.ID, 'userName')))
        password_field = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(
            (By.ID, 'password')))
        login_button = self.driver.find_element(By.ID, 'login')

        # Fill in username and password/login
        username_field.send_keys(username)
        password_field.send_keys(password)
        self.driver.execute_script("arguments[0].click();", login_button)
        WebDriverWait(self.driver, 10).until(EC.presence_of_element_located((By.ID, "userName-value")))

    def fill_form(self, fullname, email, current_address, permanent_address):
        elements = (WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(
            (By.XPATH, '//*[@id="root"]/div/div/div/div[1]/div/div/div[1]/span/div'))))
        elements.click()

        text_box = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.ID, 'item-0')))
        text_box.click()

        # Locate the form fields/Submit button
        fullname_field = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(
            (By.ID, 'userName')))
        email_field = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(
            (By.ID, 'userEmail')))
        current_address_field = (WebDriverWait(self.driver, 10).
                                 until(EC.visibility_of_element_located((By.ID, 'currentAddress'))))
        permanent_address_field = (WebDriverWait(self.driver, 10).
                                   until(EC.visibility_of_element_located((By.ID, 'permanentAddress'))))
        submit_button = self.driver.find_element(By.ID, 'submit')

        # Fill in the form fields
        fullname_field.send_keys(fullname)
        email_field.send_keys(email)
        current_address_field.send_keys(current_address)
        permanent_address_field.send_keys(permanent_address)
        self.driver.execute_script("arguments[0].click();", submit_button)

    def download(self):
        # Locate the Upload and Download section and the Download Button
        upload_download = (WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(
            (By.ID, 'item-7'))))
        upload_download.click()
        download_button = self.driver.find_element(By.ID, 'downloadButton')
        self.driver.execute_script("arguments[0].click();", download_button)
        time.sleep(3)


    def close(self):
        self.driver.quit()


if __name__ == "__main__":
    webautomation = WebAutomation()
    webautomation.login(os.getenv("USERNAME"), os.getenv("PASSWORD"))
    webautomation.fill_form("John Smith", "john@gmail.com",
                            "John Ave 66", "John Ave 66")
    webautomation.download()
    webautomation.close()
