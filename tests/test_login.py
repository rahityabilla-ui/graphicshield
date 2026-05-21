from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import time

driver = webdriver.Chrome()
driver.get("http://127.0.0.1:5000")
time.sleep(2)

# Enter username
username_field = driver.find_element(By.ID, "username")
username_field.send_keys("testuser")

# Select first 3 images as pattern
images = driver.find_elements(By.CLASS_NAME, "img-box")
images[0].click()
images[1].click()
images[2].click()
time.sleep(1)

# Click Register
driver.find_element(By.XPATH, "//button[text()='Register']").click()
time.sleep(2)

print("Message:", driver.find_element(By.ID, "message").text)

driver.quit()