# Import Selenium
from selenium import webdriver

# Import By class
from selenium.webdriver.common.by import By

# Import time
import time

# Open Chrome browser
driver = webdriver.Chrome()

# Open your registration page
driver.get("http://127.0.0.1:5500/registration.html")

# Wait for page to load
time.sleep(2)

# Enter Name
driver.find_element(By.ID, "name").send_keys("Nitin Kumar")

# Enter Email
driver.find_element(By.ID, "email").send_keys("nitin@gmail.com")

# Enter Mobile
driver.find_element(By.ID, "mobile").send_keys("9876543210")

# Click Register button
driver.find_element(By.TAG_NAME, "button").click()

# Wait for result
time.sleep(2)

# Read success message
message = driver.find_element(By.ID, "message").text

# Display message
print("Result:", message)

# Verify output
if message == "Registration Successful!":
    print("Test Passed")
else:
    print("Test Failed")

# Close browser
driver.quit()