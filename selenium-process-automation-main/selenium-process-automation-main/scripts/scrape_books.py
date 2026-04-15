from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import csv

# Chrome setup
options = Options()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=options)

try:
    # Open website
    driver.get("https://books.toscrape.com")

    # Wait until book elements are loaded
    wait = WebDriverWait(driver, 10)
    books = wait.until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "h3 a"))
    )

    book_titles = []

    for book in books:
        title = book.get_attribute("title")
        book_titles.append(title)

    # Save to CSV
    with open("../book_titles.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Book Title"])
        for title in book_titles:
            writer.writerow([title])

    print("Automation completed successfully. Data saved to book_titles.csv")

except Exception as e:
    print("An error occurred:", e)

finally:
    driver.quit()
