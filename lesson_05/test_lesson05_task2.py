from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_form_submission():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)

    try:
        # Шаг 1: открываем страницу формы
        print("=== Шаг 1: Открываем страницу формы ===")
        driver.get("https://httpbin.qa-territory.online/forms/post")
        initial_url = driver.current_url
        print(f"Исходный URL: {initial_url}")

        # Шаг 2: находим поле ввода custname
        print("=== Шаг 2: Ищем поле ввода custname ===")
        name_input = wait.until(
            EC.element_to_be_clickable((By.NAME, "custname"))
        )

        # Шаг 3: вводим имя в поле
        print("=== Шаг 3: Вводим имя в поле custname ===")
        name_input.send_keys("Иван Иванов")
        print("Имя введено: Иван Иванов")

        # Шаг 4: находим кнопку Submit и нажимаем
        print("=== Шаг 4: Ищем кнопку Submit ===")
        submit_button = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(text(), 'Submit')]"))
        )
        print("Кнопка найдена, выполняем клик")
        submit_button.click()

        # Шаг 5: ждём изменения URL (основной способ проверки по заданию)
        print("=== Шаг 5: Ждём изменения URL ===")
        wait.until(lambda driver: driver.current_url != initial_url)
        final_url = driver.current_url
        assert final_url != initial_url, f"URL не изменился после отправки \
            формы. Текущий: {final_url}"
        print(f"Финальный URL: {final_url}")
        print("Тест пройден успешно!")

    finally:
        driver.quit()
        print("Браузер закрыт")
