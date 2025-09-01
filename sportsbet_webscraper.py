# To use need to install selenium and beautiful soup in terminal

# pip install selenium
# pip install beautifulsoup4 lxml
# pip install pandas



from selenium import webdriver
from bs4 import BeautifulSoup
import re
import time
import pandas as pd

driver = webdriver.Chrome()
driver.get('https://cbet.gg/en-US/sports-betting/top/basketball')

time.sleep(5)

html = driver.page_source
soup = BeautifulSoup(html, 'lxml')



# Stores all instances of button with the bet class
buttons = soup.findAll("button", {"class": "bet b3"})

# Finds the instances of spans and records the second instance 
for button in buttons:
    spans = button.find_all("span")
    if len(spans) > 1:  # make sure there's at least 2 spans, first one is first odd
        odds_value = spans[1].get_text(strip=True)  # the second span
        print("Odds:", odds_value)


