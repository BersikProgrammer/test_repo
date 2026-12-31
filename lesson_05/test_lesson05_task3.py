from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_multiple_elements():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)

    try:
        # Шаг 1: открываем страницу со ссылками
        print("=== Шаг 1: Открываем страницу со ссылками ===")
        driver.get("https://httpbin.qa-territory.online/links/10")
        print(f"Текущий URL: {driver.current_url}")

        # Шаг 2: находим все ссылки на странице (используем find_elements)
        print("=== Шаг 2: Ищем все ссылки на странице ===")
        links = wait.until(
            EC.presence_of_all_elements_located((By.TAG_NAME, "a"))
        )

        # Шаг 3: проверяем количество ссылок (должно быть 9)
        print("=== Шаг 3: Проверяем количество ссылок ===")
        links_count = len(links)  # используем len() для получения количества
        assert links_count == 9, f"Ожидалось 9 ссылок, но найдено: {
            links_count}"
        print(f"Количество ссылок проверено: {links_count} шт.")

        # Шаг 4: проверяем, что все ссылки отображаются (используем цикл)
        print("=== Шаг 4: Проверяем видимость всех ссылок ===")
        for i, link in enumerate(links):
            assert link.is_displayed(), f"Ссылка №{i+1} не отображается"
        print("Все ссылки видны на странице.")

        # Шаг 5: проверяем текст первой ссылки (используем индекс [0])
        print("=== Шаг 5: Проверяем текст первой ссылки ===")
        first_link = links[0]  # берём первый элемент по индексу [0]
        link_text = first_link.text
        assert "1" in link_text, f"Текст первой ссылки не содержит '1'. \
            Получено: '{link_text}'"
        print(f"Текст первой ссылки: '{link_text}' — проверка пройдена.")
        print("Тест пройден успешно!")

    finally:
        driver.quit()
        print("Браузер закрыт")
