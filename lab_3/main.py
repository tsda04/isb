import os
from hybrid import Mixed
from file_manager import CryptoFileManager

class MixedApp:
    def __init__(self):
        self.cryptosystem = None
        self.key_path = CryptoFileManager()

    def create_cryptosystem(self) -> None:
        """
        Создает и инициализирует криптосистему с выбранным количеством бит.
        """
        while True:
            try:
                number_of_bits = int(input("Выберите количество бит для ключей (128, 192, 256): "))
                if number_of_bits in (128, 192, 256):
                    break
                else:
                    print("Некорректное значение. Выберите 128, 192 или 256.")
            except ValueError:
                print("Некорректный ввод. Введите число.")
        self.cryptosystem = Mixed(number_of_bits)
        print("Криптосистема инициализирована.")

    def generate_keys_for_cryptosystem(self) -> None:
        """
        Генерирует ключи для инициализированной криптосистемы.
        """
        if not self.cryptosystem:
            print("Сначала создайте криптосистему!")
            return

        path_to_symmetric_key = self.get_valid_file_path("Путь к файлу с симметричным ключом (.txt): ")
        path_to_public_key = self.get_valid_file_path("Путь к файлу с публичным ключом (.pem): ")
        path_to_private_key = self.get_valid_file_path("Путь к файлу с приватным ключом (.pem): ")

        try:
            self.cryptosystem.generate_keys(path_to_symmetric_key, path_to_public_key, path_to_private_key)
            print("Ключи успешно созданы.")
        except Exception as e:
            print(f"Ошибка при генерации ключей: {e}")

    def encrypt_text(self) -> None:
        """
        Шифрует текст с помощью криптосистемы.
        """
        if not self.cryptosystem:
            print("Сначала создайте криптосистему!")
            return

        path_to_text_for_encryption = self.get_valid_file_path("Путь к файлу с текстом (.txt): ")
        path_to_symmetric_key = self.get_valid_file_path("Путь к файлу с симметричным ключом (.txt): ")
        path_to_private_key = self.get_valid_file_path("Путь к файлу с приватным ключом (.pem): ")
        path_to_save_encrypted_text = self.get_valid_file_path("Путь к файлу для сохранения зашифрованного текста (.txt): ")

        try:
            self.cryptosystem.encrypt(path_to_text_for_encryption, path_to_symmetric_key, path_to_private_key,                                      path_to_save_encrypted_text)
            print("Текст успешно зашифрован.")
        except Exception as e:
            print(f"Ошибка при шифровании: {e}")

    def decrypt_text(self) -> None:
        """
        Дешифрует зашифрованный текст.
        """
        if not self.cryptosystem:
            print("Сначала создайте криптосистему!")
            return

        path_to_encrypted_text = self.get_valid_file_path("Путь к файлу с зашифрованным текстом (.txt): ")
        path_to_symmetric_key = self.get_valid_file_path("Путь к файлу с симметричным ключом (.txt): ")
        path_to_private_key = self.get_valid_file_path("Путь к файлу с приватным ключом (.pem): ")
        path_to_save_decrypted_text = self.get_valid_file_path("Путь к файлу для сохранения расшифрованного текста (.txt): ")

        try:
            self.cryptosystem.decrypt(path_to_encrypted_text, path_to_symmetric_key, path_to_private_key,
                                      path_to_save_decrypted_text)
            print("Текст успешно расшифрован.")
        except Exception as e:
            print(f"Ошибка при дешифровании: {e}")

    def encrypt_with_paths_from_json(self) -> None:
        """
        Шифрует текст с помощью путей из JSON-файла.
        """
        if not self.cryptosystem:
            print("Сначала создайте криптосистему!")
            return

        json_path = self.get_valid_file_path("Путь к JSON-файлу с конфигурацией: ")

        try:
            paths = self.key_path.load_json_file(json_path)
            self.cryptosystem.encrypt(paths['text'], paths['symmetric_key'], paths['private_key'], paths['encrypted_file'])
            print("Текст успешно зашифрован.")
        except Exception as e:
            print(f"Ошибка при шифровании: {e}")

    def decrypt_with_paths_from_json(self) -> None:
        """
        Дешифрует текст с помощью путей из JSON-файла.
        """
        if not self.cryptosystem:
            print("Сначала создайте криптосистему!")
            return

        json_path = self.get_valid_file_path("Путь к JSON-файлу с конфигурацией: ")

        try:
            paths = self.key_path.load_json_file(json_path)
            self.cryptosystem.decrypt(paths['encrypted_file'], paths['symmetric_key'], paths['private_key'], paths['decrypted_file'])
            print("Текст успешно расшифрован.")
        except Exception as e:
            print(f"Ошибка при дешифровании: {e}")

    def generate_keys_from_json(self) -> None:
        """
        Генерирует ключи с помощью путей из JSON-файла.
        """
        if not self.cryptosystem:
            print("Сначала создайте криптосистему!")
            return

        json_path = self.get_valid_file_path("Путь к JSON-файлу с конфигурацией: ")

        try:
            paths = self.key_path.load_json_file(json_path)
            self.cryptosystem.generate_keys(paths['symmetric_key'], paths['public_key'], paths['private_key'])
            print("Ключи успешно сгенерированы.")
        except Exception as e:
            print(f"Ошибка при генерации ключей: {e}")

    def get_valid_file_path(self, prompt: str) -> str:
        """
        Получает и проверяет путь к файлу.
        """
        while True:
            path = input(prompt)
            if path:
                return path
            else:
                print("Путь не может быть пустым.")

if __name__ == "__main__":
    app = MixedApp()

    while True:
        print("\nВыберите действие:")
        print("1. Инициализация криптосистемы")
        print("2. Создание ключей")
        print("3. Зашифровать текст")
        print("4. Дешифровать текст")
        print("5. Зашифровать с путями из JSON")
        print("6. Дешифровать с путями из JSON")
        print("7. Создание ключей с путями из JSON")
        print("8. Выход")

        choice = input("Введите номер действия: ")

        if choice == '1':
            app.create_cryptosystem()
        elif choice == '2':
            app.generate_keys_for_cryptosystem()
        elif choice == '3':
            app.encrypt_text()
        elif choice == '4':
            app.decrypt_text()
        elif choice == '5':
            app.encrypt_with_paths_from_json()
        elif choice == '6':
            app.decrypt_with_paths_from_json()
        elif choice == '7':
            app.generate_keys_from_json()
        elif choice == '8':
            break
        else:
            print("Некорректный ввод.")