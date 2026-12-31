from selenium import webdriver
from selenium.webdriver.common.by import By


def test_navigation():
    driver = webdriver.Chrome()

    # Шаг 1: Открываем главную страницу
    driver.get("https://httpbin.qa-territory.online")
    initial_url = driver.current_url

    # Шаг 2: Находим и кликаем на ссылку HTML Form
    html_form_link = driver.find_element(By.LINK_TEXT, "HTML Form")
    html_form_link.click()

    # Шаг 3: Проверяем, что URL изменился на /forms/post
    current_url = driver.current_url
    assert "/forms/post" in current_url, f"Ожидался URL с /forms/post, но получен: {current_url}"

    # Шаг 4: Возвращаемся назад на главную страницу
    driver.back()

    # Шаг 5: Проверяем, что вернулись на исходный URL
    final_url = driver.current_url
    assert final_url == initial_url, f"Ожидался исходный URL {initial_url}, но получен: {final_url}"

    driver.quit()
