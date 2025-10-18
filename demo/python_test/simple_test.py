from selenium import webdriver

# Create a new Chrome browser instance
driver = webdriver.Chrome()

# Open the Amazon website
driver.get("https://www.amazon.com")

# Optional: maximize the window
driver.maximize_window()

# Print page title to confirm
print("Opened:", driver.title)

# Keep browser open for 5 seconds before closing
import time
time.sleep(5)

# Close the browser
driver.quit()
