import json

from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.serialization import load_pem_public_key, load_pem_private_key


class CryptoFileManager:
    """
    Класс для работы с файлами, содержащими криптографические ключи.
    """
    def load_private_key(self, file_path: str) -> rsa.RSAPrivateKey:
        """
        Загружает приватный RSA-ключ из файла PEM.

        :param file_path: Путь к файлу PEM, содержащему приватный ключ.
        :return: Объект RSAPrivateKey.
        """
        try:
            with open(file_path, 'rb') as file:
                private_key_data = file.read()
            private_key = load_pem_private_key(private_key_data, password=None)
            return private_key
        except FileNotFoundError:
            print(f"Файл {file_path} не найден.")
            raise
        except ValueError:
            print("Не удалось десериализовать приватный ключ.")
            raise

    def load_public_key(self, file_path: str) -> rsa.RSAPublicKey:
        """
        Загружает публичный RSA-ключ из файла PEM.

        :param file_path: Путь к файлу PEM, содержащему публичный ключ.
        :return: Объект RSAPublicKey.
        """
        try:
            with open(file_path, 'rb') as file:
                public_key_data = file.read()
            public_key = load_pem_public_key(public_key_data)
            return public_key
        except FileNotFoundError:
            print(f"Файл {file_path} не найден.")
            raise
        except ValueError:
            print("Не удалось десериализовать публичный ключ.")
            raise

    def load_symmetric_key(self, file_path: str) -> bytes:
        """
        Загружает симметричный ключ из файла.

        :param file_path: Путь к файлу, содержащему симметричный ключ.
        :return: Симметричный ключ.
        """
        try:
            with open(file_path, 'rb') as file:
                key = file.read()
            return key
        except FileNotFoundError:
            print(f"Файл {file_path} не найден.")
            raise
        except IOError as e:
            print(f"Ошибка ввода-вывода при чтении из {file_path}: {e}")
            raise

    def write_private_key(self, file_path: str, key: rsa.RSAPrivateKey) -> None:
        """
        Сохраняет приватный RSA-ключ в файл PEM.

        :param file_path: Путь, где будет сохранен файл PEM.
        :param key: Объект RSAPrivateKey для сериализации.
        """
        try:
            private_key_pem = key.private_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PrivateFormat.TraditionalOpenSSL,
                encryption_algorithm=serialization.NoEncryption()
            )
            with open(file_path, 'wb') as file:
                file.write(private_key_pem)
        except IOError as e:
            print(f"Ошибка ввода-вывода: {e}")
            raise

    def write_public_key(self, file_path: str, key: rsa.RSAPublicKey) -> None:
        """
        Сохраняет публичный RSA-ключ в файл PEM.

        :param file_path: Путь, где будет сохранен файл PEM.
        :param key: Объект RSAPublicKey для сериализации.
        """
        try:
            public_key_pem = key.public_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PublicFormat.SubjectPublicKeyInfo
            )
            with open(file_path, 'wb') as file:
                file.write(public_key_pem)
        except IOError as e:
            print(f"Ошибка ввода-вывода: {e}")
            raise

    def write_asymmetric_keys(self, private_key_path: str, public_key_path: str, private_key: rsa.RSAPrivateKey,
                              public_key: rsa.RSAPublicKey) -> None:
        """
        Write both RSA private and public keys to their respective PEM files.
        :param private_key_path: Path to save the private key PEM file.
        :param public_key_path: Path to save the public key PEM file.
        :param private_key: An RSAPrivateKey object to serialize.
        :param public_key: An RSAPublicKey object to serialize.
        """

        self.write_private_key(private_key_path, private_key)
        self.write_public_key(public_key_path, public_key)

    def write_symmetric_key(self, file_path: str, key: bytes) -> None:
        """
        Write a symmetric key to a file.
        :param file_path: Path where the file will be saved.
        :param key: The symmetric key to write.
        """
        try:
            with open(file_path, 'wb') as file:
                file.write(key)
        except IOError as e:
            print(f"An I/O error occurred while writing to {file_path}: {e}")
            raise

    def write_text(self, file_name: str, text: bytes) -> None:
        """
        Write binary text to a file.
        :param file_name: The name of the file to write to.
        :param text: The binary text to write.
        """
        try:
            with open(file_name, 'wb') as file:
                file.write(text)
        except IOError as e:
            print(f"An I/O error occurred while writing to {file_name}: {e}")
            raise

    def write_text_str(self, file_name: str, text: str) -> None:
        """
        Write string text to a file.
        :param file_name: The name of the file to write to.
        :param text: The string text to write.
        """
        try:
            with open(file_name, 'w') as file:
                file.write(text)
        except IOError as e:
            print(f"An I/O error occurred while writing to {file_name}: {e}")
            raise

    def load_text(self, file_name: str) -> bytes:
        """
        Load binary text from a file.
        :param file_name: The name of the file to read from.
        :return: The binary text.
        """
        try:
            with open(file_name, 'rb') as file:
                content = file.read()
            return content
        except FileNotFoundError:
            print(f"The file {file_name} was not found.")
            raise
        except IOError as e:
            print(f"An I/O error occurred while reading from {file_name}: {e}")
            raise

    def load_json_file(self, file_path: str) -> dict:
        """
        Load a JSON object from a file.
        :param file_path: The path to the file.
        :return: The JSON object.
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                json_data = json.load(file)
            return json_data
        except FileNotFoundError:
            print(f"The file {file_path} was not found.")
            raise
        except json.JSONDecodeError:
            print(f"Error decoding JSON from {file_path}.")
            raise
        except IOError as e:
            print(f"An I/O error occurred while reading from {file_path}: {e}")
            raise

    def write_public_key(self, file_path: str, key: rsa.RSAPublicKey) -> None:
        """
        Сохраняет публичный RSA-ключ в файл PEM.

        :param file_path: Путь, где будет сохранен файл PEM.
        :param key: Объект RSAPublicKey для сериализации.
        """
        try:
            public_key_pem = key.public_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PublicFormat.SubjectPublicKeyInfo
            )
            with open(file_path, 'wb') as file:
                file.write(public_key_pem)
        except IOError as e:
            print(f"Ошибка ввода-вывода: {e}")
            raise

    def write_asymmetric_keys(self, private_key_path: str, public_key_path: str, private_key: rsa.RSAPrivateKey,
                              public_key: rsa.RSAPublicKey) -> None:
        """
        Сохраняет как приватный, так и публичный RSA-ключи в соответствующие файлы PEM.

        :param private_key_path: Путь для сохранения файла PEM с приватным ключом.
        :param public_key_path: Путь для сохранения файла PEM с публичным ключом.
        :param private_key: Объект RSAPrivateKey для сериализации.
        :param public_key: Объект RSAPublicKey для сериализации.
        """
        self.write_private_key(private_key_path, private_key)
        self.write_public_key(public_key_path, public_key)

    def write_symmetric_key(self, file_path: str, key: bytes) -> None:
        """
        Сохраняет симметричный ключ в файл.

        :param file_path: Путь, где будет сохранен файл.
        :param key: Симметричный ключ для записи.
        """
        try:
            with open(file_path, 'wb') as file:
                file.write(key)
        except IOError as e:
            print(f"Ошибка ввода-вывода при записи в {file_path}: {e}")
            raise

    def write_text(self, file_name: str, text: bytes) -> None:
        """
        Записывает двоичный текст в файл.

        :param file_name: Имя файла для записи.
        :param text: Двоичный текст для записи.
        """
        try:
            with open(file_name, 'wb', encoding='utf8') as file:
                file.write(text)
        except IOError as e:
            print(f"Ошибка ввода-вывода при записи в {file_name}: {e}")
            raise

    def write_text_str(self, file_name: str, text: str) -> None:
        """
        Записывает строковый текст в файл.

        :param file_name: Имя файла для записи.
        :param text: Строковый текст для записи.
        """
        try:
            with open(file_name, 'w') as file:
                file.write(text)
        except IOError as e:
            print(f"Ошибка ввода-вывода при записи в {file_name}: {e}")
            raise

    def load_text(self, file_name: str) -> bytes:
        """
        Загружает двоичный текст из файла.

        :param file_name: Имя файла для чтения.
        :return: Двоичный текст.
        """
        try:
            with open(file_name, 'rb') as file:
                content = file.read()
            return content
        except FileNotFoundError:
            print(f"Файл {file_name} не найден.")
            raise
        except IOError as e:
            print(f"Ошибка ввода-вывода при чтении из {file_name}: {e}")
            raise

    def load_json_file(self, file_path: str) -> dict:
        """
        Загружает JSON-объект из файла.

        :param file_path: Путь к файлу.
        :return: JSON-объект.
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                json_data = json.load(file)
            return json_data
        except FileNotFoundError:
            print(f"Файл {file_path} не найден.")
            raise
        except json.JSONDecodeError:
            print(f"Ошибка декодирования JSON из {file_path}.")
            raise
        except IOError as e:
            print(f"Ошибка ввода-вывода при чтении из {file_path}: {e}")
            raise