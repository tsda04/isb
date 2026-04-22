from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives.asymmetric import padding as asym_padding
from cryptography.hazmat.primitives import hashes

from file_manager import CryptoFileManager


class Asymmetric:
    """
    Класс для работы с асимметричным шифрованием RSA.
    """
    def create_keys(self) -> tuple:
        """
        Генерирует пару ключей RSA: публичный и приватный.

        Returns:
        tuple: Кортеж, содержащий объекты RSA-ключа (приватный, публичный).
        """
        private_key_obj = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        rsa_private_key = private_key_obj
        rsa_public_key = private_key_obj.public_key()
        return rsa_private_key, rsa_public_key

    def encrypt_text_asymmetric(self, data: bytes, pub_key: rsa.RSAPublicKey) -> bytes:
        """
        Шифрует данные с использованием публичного RSA-ключа.

        Args:
        data (bytes): Данные для шифрования.
        pub_key (RSAPublicKey): Публичный ключ RSA.

        Returns:
        bytes: Зашифрованные данные.
        """
        try:
            oaep_padding = asym_padding.OAEP(
                mgf=asym_padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
            encrypted_data = pub_key.encrypt(data, oaep_padding)
            return encrypted_data
        except Exception as e:
            print(f"Ошибка шифрования: {e}")
            raise

    def decrypt_text_asymmetric(self, private_key_filepath: str, encrypted_data: bytes) -> bytes:
        """
        Расшифровывает данные с использованием приватного RSA-ключа.

        Args:
        private_key_filepath (str): Путь к файлу с сериализованным приватным ключом.
        encrypted_data (bytes): Зашифрованные данные.

        Returns:
        bytes: Расшифрованные данные.
        """
        try:
            key_path = CryptoFileManager()
            rsa_private_key = key_path.load_private_key(private_key_filepath)
            oaep_padding = asym_padding.OAEP(
                mgf=asym_padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
            decrypted_data = rsa_private_key.decrypt(encrypted_data, oaep_padding)
            return decrypted_data
        except Exception as e:
            print(f"Ошибка расшифровки: {e}")
            raise