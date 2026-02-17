import threading
import json


class ConfigurationManager:
    _instance = None
    _lock = threading.Lock()  # Ағындар қауіпсіздігі үшін

    def __new__(cls):
        """Объект жасау кезінде тек біреуін ғана қайтару"""
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super(ConfigurationManager, cls).__new__(cls)
                    cls._instance._settings = {}
        return cls._instance

    def set_setting(self, key, value):
        self._settings[key] = value

    def get_setting(self, key):
        if key not in self._settings:
            raise KeyError(f"Қате: '{key}' баптауы табылмады.")
        return self._settings[key]

    def save_to_file(self, filename):
        with open(filename, 'w') as f:
            json.dump(self._settings, f)
        print(f"Баптаулар '{filename}' файлына сақталды.")

    def load_from_file(self, filename):
        try:
            with open(filename, 'r') as f:
                self._settings = json.load(f)
            print("Баптаулар файлдан жүктелді.")
        except FileNotFoundError:
            print("Файл табылмады, бос баптаулар қолданылады.")


def test_singleton():
    config1 = ConfigurationManager()
    config2 = ConfigurationManager()

    config1.set_setting("api_key", "12345")

    print(f"Объектілер бірдей ме? {config1 is config2}")
    print(f"config2 арқылы алынған мән: {config2.get_setting('api_key')}")


test_singleton()
#Singleton (Одиночка)