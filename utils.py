"""
utils.py — Утилиты для загрузки шаблона изображения.

Читает файл ReadyButton.png и подготавливает его
для дальнейшего использования в template matching.
"""

import cv2
import numpy as np
import os


def load_template(image_path: str) -> np.ndarray:
    """
    Загружает изображение-шаблон с диска.

    Args:
        image_path: путь к файлу изображения (например, "ReadyButton.png")

    Returns:
        Изображение в формате numpy array (BGR)

    Raises:
        FileNotFoundError: если файл не найден
        ValueError: если изображение не удалось прочитать
    """
    # Проверяем существование файла
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Файл шаблона не найден: {image_path}")

    # Загружаем изображение (cv2.imread возвращает BGR формат)
    template = cv2.imread(image_path)

    if template is None:
        raise ValueError(f"Не удалось прочитать изображение: {image_path}")

    return template


def get_template_info(template: np.ndarray) -> dict:
    """
    Возвращает информацию о шаблоне (размеры, каналы).

    Args:
        template: изображение-шаблон в формате numpy array

    Returns:
        Словарь с информацией о шаблоне
    """
    h, w = template.shape[:2]
    channels = template.shape[2] if len(template.shape) == 3 else 1

    return {
        "width": w,
        "height": h,
        "channels": channels,
        "shape": template.shape,
    }


if __name__ == "__main__":
    # Тестовый запуск — проверяем загрузку шаблона
    template = load_template("ReadyButton.png")
    info = get_template_info(template)
    print(f"Шаблон загружен: {info}")
