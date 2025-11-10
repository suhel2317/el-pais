# scraper.py
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from deep_translator import GoogleTranslator
import os, requests
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from collections import Counter
import re

ELEMENTS_TO_EXTRACT = 5

def get_driver(url):
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")

    service = Service()          # Selenium Manager will auto-manage driver
    driver = webdriver.Chrome(service=service, options=options)
    driver.get(url)
    return driver

def wait_for_notice(driver):
    try:
        wait = WebDriverWait(driver=driver, timeout=10)
        noticeLocator = (By.ID, "didomi-notice")
        wait.until(EC.visibility_of_element_located(noticeLocator))

        noticeElement = driver.find_element(*noticeLocator)
        print("Notice element found!")
        agreeButton = noticeElement.find_element(By.ID, "didomi-notice-agree-button")
        print("Agree button found!")
        wait.until(EC.element_to_be_clickable(agreeButton))
        agreeButton.click()

    except TimeoutException:
        print("Notice element not found!\n")
    except NoSuchElementException:
        print("Notice button or element was not found!\n")

def extract_image(article, index):
    try:
        imgElement = article.find_element(By.CSS_SELECTOR, "img")
        imgUrl = imgElement.get_attribute("src")
        print(imgUrl)

        if imgUrl:
            imgData = requests.get(imgUrl, timeout=10).content
            with open(f"images/image_{index}.jpg", "wb") as f:
                f.write(imgData)

    except NoSuchElementException:
        pass

def process_article(article, index):
    titleElement = article.find_element(By.CSS_SELECTOR, "header h2")
    contentElement = article.find_element(By.CSS_SELECTOR, "p")
    if not titleElement or not contentElement:
        #Title or content element not found, skip
        print("Title or Content element not found!\n")
        return

    title = titleElement.text
    content = contentElement.text
    print("Title: ", title)
    print("Content: ", content)
    print("\n")
        
    if not title or not content:
        #title or content is empty, skip
        print("Title or content not found!\n")
        return

    with open(f"data/articles/article_{index}.txt", "w", encoding="utf-8") as f:
        f.write(f"Title: {title}\n\n{content}")

    try:
        extract_image(article=article, index=index)
    except:
        print("Something went wrong!")
        return
    
    return title

def title_analysis(translatedTitles):
    tokens = []
    for t in translatedTitles:
        tokens += re.findall(r"\b[a-zA-Z']+\b", t.lower())

    stopwords = {"the","and","of","a","to","in","for","on","is","with","by","as","at","from","that","this"}
    tokens = [w for w in tokens if w not in stopwords]
    counts = Counter(tokens)

    print("\nWords repeated more than twice:")
    hasOne = False
    for w,c in counts.items():
        if c > 2:
            hasOne = True
            print(f"{w}: {c}")

    if not hasOne:
        print("No such words!")

def scrape_el_pais_opinion():
    driver = get_driver("https://elpais.com/opinion/")
    
    try:
        wait_for_notice(driver=driver)
    except Exception as e:
        print("Something went wrong! ", e)
        driver.quit()
        return

    articles = driver.find_elements(By.CSS_SELECTOR, "article")[:ELEMENTS_TO_EXTRACT]
    print("Article count: ", len(articles))

    os.makedirs("data/articles", exist_ok=True)
    os.makedirs("images", exist_ok=True)

    titles = []

    for i, article in enumerate(articles, 1):
        title = process_article(article=article, index=i)        
        if not title:
            continue

        titles.append(title)

    driver.quit()
    translatedTitles = GoogleTranslator(source="auto", target="en").translate_batch(titles)

    print("\nTranslated Titles:")
    for t in translatedTitles:
        print("-", t)

    # find repeated words > 2 times
    title_analysis(translatedTitles)

if __name__ == "__main__":
    scrape_el_pais_opinion()



