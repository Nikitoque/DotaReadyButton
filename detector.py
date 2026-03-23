"""
detector.py — Детектор изображения на экране.

Сравнивает скриншот экрана с шаблоном (ReadyButton.png)
с помощью cv2.matchTemplate. При нахождении совпадения
нажимает клавишу Enter.
"""

import cv2
import numpy as np
import keyboard
import time


def find_template_on_screen(
    screen: np.ndarray,
    template: np.ndarray,
    threshold: float = 0.85,
) -> list[tuple[int, int]]:
    """
    Ищет шаблон на изображении экрана с помощью template matching.

    Args:
        screen: изображение экрана (numpy array, BGR)
        template: шаблон для поиска (numpy array, BGR)
        threshold: порог совпадения (0.0 — 1.0).
                   Чем выше, тем точнее, но могут пропуститься совпадения.

    Returns:
        Список координат (x, y) верхнего левого угла найденных совпадений.
    """
    # cv2.matchTemplate сравнивает шаблон с каждым участком экрана
    # TM_CCOEFF_NORMED — нормализованная кросс-корреляция:
    #   1.0 = идеальное совпадение, -1.0 = полная противоположность
    result = cv2.matchTemplate(screen, template, cv2.TM_CCOEFF_NORMED)

    # Находим все точки, где совпадение выше порога
    # np.where возвращает индексы элементов массива, удовлетворяющих условию
    locations = np.where(result >= threshold)

    # Преобразуем кортеж массивов в список координат (x, y)
    matches = list(zip(locations[1], locations[0]))  # locations = (y_coords, x_coords)

    return matches


def press_enter():
    """Нажимает клавишу Enter."""
    keyboard.press_and_release("enter")


def run_detector(
    template: np.ndarray,
    capture,
    threshold: float = 0.85,
    cooldown: float = 1.0,
):
    """
    Основной цикл детектора.

    Непрерывно сканирует экран и при обнаружении шаблона
    нажимает Enter. Между нажатиями выдерживает cooldown.

    Args:
        template: изображение-шаблон для поиска
        capture: объект ScreenCapture для захвата экрана
        threshold: порог совпадения (0.0 — 1.0)
        cooldown: задержка между нажатиями Enter (в секундах)
    """
    last_press_time = 0  # Время последнего нажатия Enter
    consecutive_finds = 0  # Счётчик подряд найденных совпадений

    print("=" * 50)
    print("Детектор запущен!")
    print(f"Порог совпадения: {threshold}")
    print(f"Cooldown между нажатиями: {cooldown} сек")
    print("Нажмите Ctrl+C для остановки")
    print("=" * 50)

    try:
        while True:
            # Делаем скриншот экрана
            frame = capture.capture_frame()

            if frame is None:
                # Если кадр не получен — пропускаем итерацию
                time.sleep(0.05)
                continue

            # Ищем шаблон на скриншоте
            matches = find_template_on_screen(frame, template, threshold)

            if matches:
                consecutive_finds += 1
                current_time = time.time()

                # Проверяем, прошло ли достаточно времени с последнего нажатия
                if current_time - last_press_time >= cooldown:
                    press_enter()
                    last_press_time = current_time

                    # Берём координаты первого совпадения для вывода
                    x, y = matches[0]
                    print(f"[+] Кнопка найдена! Позиция: ({x}, {y}). "
                          f"Нажат Enter. (подряд: {consecutive_finds})")
            else:
                # Если шаблон не найден — сбрасываем счётчик
                if consecutive_finds > 0:
                    print(f"[-] Кнопка пропала (была найдена {consecutive_finds} раз подряд)")
                consecutive_finds = 0

            # Небольшая пауза между сканированиями, чтобы не нагружать CPU
            time.sleep(0.05)

    except KeyboardInterrupt:
        print("\nДетектор остановлен пользователем (Ctrl+C)")
    finally:
        capture.release()
        print("Ресурсы освобождены.")
