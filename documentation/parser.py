import time
from urllib.parse import urljoin

from selenium import webdriver
from selenium.webdriver.common.by import By


def parse_bitrix_docs(limit_pages=50):
    driver = webdriver.Chrome()
    driver.get("https://apidocs.bitrix24.ru/api-reference/")
    time.sleep(3)

    links = []
    elements = driver.find_elements(By.CSS_SELECTOR, "a[href]")

    for el in elements:
        href = el.get_attribute("href")
        if not href:
            continue

        # делаем абсолютную ссылку (важно для относительных href)
        href = urljoin(driver.current_url, href)
        href = href.split("#")[0]

        if href.startswith("https://apidocs.bitrix24.ru/api-reference/"):
            if href not in links:
                links.append(href)

        if len(links) >= limit_pages:
            break

        nado = "https://apidocs.bitrix24.ru/api-reference/crm/deals/crm-deal-add.html"
        if nado not in links:
            links.append(nado)

    pages_text = []

    for url in links:
        driver.get(url)
        time.sleep(2)

        try:
            content = driver.find_element(By.CSS_SELECTOR, "div.documentation-content").text
        except Exception:
            content = driver.find_element(By.TAG_NAME, "body").text

        if content:
            pages_text.append("URL: " + url + "\n\n" + content)

    driver.quit()
    return pages_text
