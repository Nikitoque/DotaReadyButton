"""
dx_capture.py — Захват экрана с помощью библиотеки dxcam.

dxcam использует DirectX Desktop Duplication API,
что обеспечивает высокую производительность захвата экрана.
"""

import dxcam
import numpy as np


class ScreenCapture:
    """
    Класс для захвата экрана через dxcam.

    Оборачивает dxcam и предоставляет простой интерфейс
    для получения скриншотов в формате numpy array.
    """

    def __init__(self):
        # Создаём объект камеры (один экземпляр на весь экран)
        self.camera = dxcam.create()

        # Проверяем, что камера создалась
        if self.camera is None:
            raise RuntimeError(
                "Не удалось инициализировать dxcam. "
                "Убедитесь, что у вас Windows 8+ и DirectX 11+."
            )

    def capture_frame(self) -> np.ndarray | None:
        """
        Делает скриншот текущего экрана.

        Returns:
            Изображение экрана в формате BGR numpy array,
            или None если кадр не был получен.
        """
        # grab() — делает один скриншот всего экрана
        # Возвращает numpy array в формате BGR
        frame = self.camera.grab()

        return frame

    def capture_region(self, region: tuple[int, int, int, int]) -> np.ndarray | None:
        """
        Делает скриншот указанной области экрана.

        Args:
            region: кортеж (left, top, right, bottom) — координаты области

        Returns:
            Изображение области в формате BGR numpy array
        """
        frame = self.camera.grab(region=region)
        return frame

    def start(self, region: tuple[int, int, int, int] | None = None):
        """
        Запускает непрерывный захват экрана в фоновом потоке.

        Args:
            region: опциональная область захвата (left, top, right, bottom)
        """
        self.camera.start(region=region)

    def get_latest_frame(self) -> np.ndarray | None:
        """
        Возвращает последний кадр при непрерывном захвате.

        Returns:
            Последний захваченный кадр или None
        """
        return self.camera.get_latest_frame()

    def stop(self):
        """Останавливает непрерывный захват экрана."""
        self.camera.stop()

    def release(self):
        """Освобождает ресурсы камеры."""
        self.camera.stop()


if __name__ == "__main__":
    # Тестовый запуск — делаем один скриншот и выводим информацию
    capture = ScreenCapture()
    frame = capture.capture_frame()

    if frame is not None:
        print(f"Скриншот получен: {frame.shape}")
        print(f"Разрешение: {frame.shape[1]}x{frame.shape[0]}")
    else:
        print("Не удалось получить скриншот")

    capture.release()
