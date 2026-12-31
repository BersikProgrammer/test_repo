import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_navigation():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)

    try:
        # Шаг 1: открываем главную страницу
        driver.get("https://httpbin.qa-territory.online")
        initial_url = driver.current_url
        print(f"Исходный URL: {initial_url}")
        time.sleep(3)  # Ждём 3 секунды

        # Шаг 2: ждём и кликаем на ссылку HTML Form
        html_form_link = wait.until(
            EC.element_to_be_clickable((By.LINK_TEXT, "HTML Form"))
        )
        html_form_link.click()
        print("Клик выполнен")
        time.sleep(3)  # Ждём 3 секунды

        # Шаг 3: проверяем URL
        current_url = driver.current_url
        assert "/forms/post" in current_url, f"Ожидался URL с /forms/post, но получен: {current_url}"
        print(f"Текущий URL: {current_url}")

        # Шаг 4: возвращаемся назад
        driver.back()
        print("Возврат выполнен")
        time.sleep(3)  # Ждём 3 секунды

        # Шаг 5: проверяем возврат на исходный URL
        final_url = driver.current_url
        assert final_url == initial_url, f"Ожидался исходный URL {initial_url}, но получен: {final_url}"

    finally:
        driver.quit()
