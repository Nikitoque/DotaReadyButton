"""
main.py — Точка входа программы.

Запускает детектор кнопки "Ready" на экране Dota 2.
При обнаружении кнопки автоматически нажимает Enter.

Использование:
    python main.py

Настройки (измените константы ниже):
    TEMPLATE_PATH  — путь к файлу шаблона (ReadyButton.png)
    THRESHOLD      — порог совпадения (0.0 — 1.0), по умолчанию 0.85
    COOLDOWN       — задержка между нажатиями Enter в секундах
"""

from utils import load_template, get_template_info
from dx_capture import ScreenCapture
from detector import run_detector


# ============================================================
# Настройки
# ============================================================

TEMPLATE_PATH = "ReadyButton.png"  # Путь к изображению-шаблону
THRESHOLD = 0.70
# Порог совпадения (0.0 — 1.0)
                                    # Понизьте (напр. 0.75), если кнопка не находится
                                    # Повысьте (напр. 0.95), если бывают ложные срабатывания
COOLDOWN = 2.0                      # Пауза между нажатиями Enter (секунды)


# ============================================================
# Запуск
# ============================================================

if __name__ == "__main__":
    # 1. Загружаем шаблон изображения
    print(f"Загрузка шаблона: {TEMPLATE_PATH}")
    template = load_template(TEMPLATE_PATH)
    info = get_template_info(template)
    print(f"Шаблон загружен: {info['width']}x{info['height']} px, "
          f"{info['channels']} канала(ов)")

    # 2. Инициализируем захват экрана
    print("Инициализация захвата экрана (dxcam)...")
    capture = ScreenCapture()
    print("Захват экрана инициализирован.")

    # 3. Запускаем основной цикл детектора
    run_detector(
        template=template,
        capture=capture,
        threshold=THRESHOLD,
        cooldown=COOLDOWN,
    )
