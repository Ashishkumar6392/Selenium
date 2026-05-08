from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

driver.get("https://www.amazon.in/")
driver.maximize_window()

wait = WebDriverWait(driver, 20)

search_box = wait.until(
    EC.visibility_of_element_located((By.ID, "twotabsearchtextbox"))
)

search_box.send_keys("iphones")

search_button = wait.until(
    EC.element_to_be_clickable((By.ID, "nav-search-submit-button"))
)

search_button.click()

products = wait.until(
    EC.presence_of_all_elements_located(
        (By.XPATH, "//span[contains(@class,'a-size-medium')]")
    )
)

print(str(len(products)) + " products found")

for p in products:
    print(p.text)

input("Press Enter to close...")
driver.quit()