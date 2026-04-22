import os
from asymmetric import Asymmetric  # Импортируем модуль с асимметричным шифрованием
from symmetric import Symmetric  # Импортируем модуль с симметричным шифрованием
from file_manager import CryptoFileManager  # Импортируем модуль для работы с файлами


class Mixed:
    """
    Класс для управления шифрованием и расшифровкой с использованием комбинации
    симметричных и асимметричных алгоритмов.
    """

    def __init__(self, bits: int):
        """
        Инициализирует объект Mixed с компонентами симметричного и асимметричного шифрования.
        Args:
            bits (int): Количество бит, используемых для симметричного ключа.
        """
        self.symmetric = Symmetric()  # Создаем объект для симметричного шифрования
        self.asymmetric = Asymmetric()  # Создаем объект для асимметричного шифрования
        self.file_manager = CryptoFileManager()  # Создаем объект для работы с файлами
        self.bits = bits  # Сохраняем количество бит для ключа

    def generate_keys(self, path_to_symmetric_key: str, path_to_public_key: str, path_to_private_key: str) -> None:
        """
        Генерирует асимметричные ключи и зашифрованный симметричный ключ.
        Args:
            path_to_symmetric_key (str): Путь для сохранения зашифрованного симметричного ключа.
            path_to_public_key (str): Путь для сохранения публичного ключа.
            path_to_private_key (str): Путь для сохранения приватного ключа.
        Raises:
            FileNotFoundError: Если путь к файлу неверен.
            Exception: Если во время генерации ключей или записи в файлы возникла ошибка.
        """
        try:
            # Генерируем симметричный ключ
            symmetric_key = self.symmetric.create_key(self.bits)
            # Генерируем пару асимметричных ключей
            public_key, private_key = self.asymmetric.create_keys()
            # Сохраняем асимметричные ключи в файлы
            self.file_manager.write_asymmetric_keys(
                path_to_private_key, path_to_public_key, private_key, public_key
            )
            # Шифруем симметричный ключ с помощью публичного ключа
            encrypted_symmetric_key = self.asymmetric.encrypt_text_asymmetric(symmetric_key, public_key)
            # Сохраняем зашифрованный симметричный ключ в файл
            self.file_manager.write_symmetric_key(path_to_symmetric_key, encrypted_symmetric_key)
        except FileNotFoundError as e:
            print(f"Ошибка: Файл не найден: {e}")
        except Exception as e:
            print(f"Ошибка во время генерации ключей: {e}")

    def encrypt(self, path_to_text_for_encryption: str, path_to_symmetric_key: str, path_to_private_key: str,
                path_to_save_encrypted_text: str) -> None:
        """
        Шифрует файл с обычным текстом с помощью симметричного ключа, который сам зашифрован
        с помощью асимметричного алгоритма.
        Args:
            path_to_text_for_encryption (str): Путь к файлу с обычным текстом, который нужно зашифровать.
            path_to_symmetric_key (str): Путь к файлу с зашифрованным симметричным ключом.
            path_to_private_key (str): Путь к файлу с приватным ключом, используемым для расшифровки
                                        симметричного ключа.
            path_to_save_encrypted_text (str): Путь к файлу, в котором будет сохранен зашифрованный текст.
        Raises:
            FileNotFoundError: Если путь к файлу неверен.
            Exception: Если во время шифрования возникла ошибка.
        """
        try:
            # Проверяем, существуют ли файлы
            if not os.path.isfile(path_to_text_for_encryption):
                raise FileNotFoundError(f"Файл не найден: {path_to_text_for_encryption}")
            if not os.path.isfile(path_to_symmetric_key):
                raise FileNotFoundError(f"Файл не найден: {path_to_symmetric_key}")
            if not os.path.isfile(path_to_private_key):
                raise FileNotFoundError(f"Файл не найден: {path_to_private_key}")

            # Загружаем зашифрованный симметричный ключ
            encrypted_symmetric_key = self.file_manager.load_symmetric_key(path_to_symmetric_key)
            # Расшифровываем симметричный ключ с помощью приватного ключа
            decrypted_symmetric_key = self.asymmetric.decrypt_text_asymmetric(path_to_private_key,
                                                                              encrypted_symmetric_key)
            # Загружаем текст для шифрования
            text = self.file_manager.load_text(path_to_text_for_encryption)
            # Шифруем текст с помощью расшифрованного симметричного ключа
            encrypted_text = self.symmetric.encrypt_text_symmetric(text, decrypted_symmetric_key, self.bits)
            # Сохраняем зашифрованный текст в файл
            self.file_manager.write_text(path_to_save_encrypted_text, encrypted_text)

        except FileNotFoundError as e:
            print(f"Ошибка: Файл не найден: {e}")
        except Exception as e:
            print(f"Ошибка во время шифрования: {e}")

    def decrypt(self, path_to_encrypted_text: str, path_to_symmetric_key: str, path_to_public_key: str,
                path_to_save_decrypted_text: str) -> None:
        """
        Расшифровывает зашифрованный файл с помощью симметричного ключа, который сам зашифрован
        с помощью асимметричного алгоритма.
        Args:
            path_to_encrypted_text (str): Путь к файлу с зашифрованным текстом, который нужно расшифровать.
            path_to_symmetric_key (str): Путь к файлу с зашифрованным симметричным ключом.
            path_to_public_key (str): Путь к файлу с публичным ключом, используемым для расшифровки
                                        симметричного ключа.
            path_to_save_decrypted_text (str): Путь к файлу, в котором будет сохранен расшифрованный текст.
        Raises:
            FileNotFoundError: Если путь к файлу неверен.
            Exception: Если во время расшифровки возникла ошибка.
        """
        try:
            ...  # Проверяем, существуют ли файлы
            if not os.path.isfile(path_to_encrypted_text):
                raise FileNotFoundError(f"Файл не найден: {path_to_encrypted_text}")
            if not os.path.isfile(path_to_symmetric_key):
                raise FileNotFoundError(f"Файл не найден: {path_to_symmetric_key}")
            if not os.path.isfile(path_to_public_key):
                raise FileNotFoundError(f"Файл не найден: {path_to_public_key}")

            # Загружаем зашифрованный симметричный ключ
            encrypted_symmetric_key = self.file_manager.load_symmetric_key(path_to_symmetric_key)
            # Расшифровываем симметричный ключ с помощью публичного ключа
            decrypted_symmetric_key = self.asymmetric.decrypt_text_asymmetric(path_to_public_key,
                                                                              encrypted_symmetric_key)
            # Загружаем зашифрованный текст
            encrypted_text = self.file_manager.load_text(path_to_encrypted_text)
            # Расшифровываем текст с помощью расшифрованного симметричного ключа
            decrypted_text = self.symmetric.decrypt_text_symmetric(encrypted_text, decrypted_symmetric_key)
            # Сохраняем расшифрованный текст в файл
            self.file_manager.write_text(path_to_save_decrypted_text, decrypted_text)
        except Exception as e:
            print(f"Ошибка во время расшифровки: {e}")