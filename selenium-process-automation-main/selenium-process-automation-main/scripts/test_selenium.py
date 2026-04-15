from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time

# Set Chrome options
options = Options()
options.add_argument("--start-maximized")

# Launch Chrome browser
driver = webdriver.Chrome(options=options)

# Open a website
driver.get("https://example.com")

# Wait so we can see the browser
time.sleep(5)

# Close the browser
driver.quit()
