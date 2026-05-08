# Selenium Automation with Python

1. Installation  
2. Opening a URL  
3. Automating Google Search  
4. Browser Navigation  
5. Finding Elements  
6. Selecting Links  
7. Refreshing Page  
8. Finding Elements by XPath  
9. Getting Data  

## Install Selenium

bash
pip install selenium

## Example Code

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

driver = webdriver.Chrome()

# Open URL
driver.get("https://www.google.com")

# Search on Google
search = driver.find_element(By.NAME, "q")
search.send_keys("Selenium Python")
search.send_keys(Keys.ENTER)

# Refresh Page
driver.refresh()

# Close Browser
driver.quit()

## Requirements

- Python 3
- Selenium
- ChromeDriver

## Run Project

```bash
python main.py
```
