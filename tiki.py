# File: tiki.py
from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time


def get_tiki_data():
    options = webdriver.ChromeOptions()
    # options.add_argument("--headless")  # chạy ẩn nếu cần

    service_obj = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service_obj, options=options)
    driver.maximize_window()

    data = []

    
    url = "https://tiki.vn/search?q=b%C3%A0n%20ph%C3%ADm%20c%C6%A1"
    driver.get(url)
    time.sleep(10)

    products = driver.find_elements(By.CSS_SELECTOR, "a.product-item")

    for product in products[:10]:
            try:
                title = product.find_element(By.TAG_NAME, "h3").text
                
                price = product.find_element(By.CLASS_NAME, "price-discount__price").text

                img = product.find_element(By.TAG_NAME, "img").get_attribute("srcset")                    
                
                link = product.get_attribute("href")

                data.append({
                    "title": title,
                    "price": price,
                    "img": img,
                    "link": link
                })

            except Exception as e:
                print(f"Lỗi khi lấy SP: {e}")
                continue


    driver.quit()
    return data
