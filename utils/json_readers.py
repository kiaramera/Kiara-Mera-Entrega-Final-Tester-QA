import json
import os


class JsonReader:
    """
    Clase encargada de leer archivos JSON.
    """

    @staticmethod
    def read_json(file_path):
        """
        Lee un archivo JSON y devuelve su contenido.

        Args:
            file_path (str): Ruta del archivo JSON.

        Returns:
            dict | list
        """

        if not os.path.exists(file_path):
            raise FileNotFoundError(
                f"No existe el archivo: {file_path}"
            )

        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    @staticmethod
    def get_user(index=0):
        """
        Devuelve un usuario del archivo users.json.

        Args:
            index (int): Posición del usuario.

        Returns:
            dict
        """

        users = JsonReader.read_json("tests/data/users.json")

        return users[index]

    @staticmethod
    def get_checkout_data(index=0):
        """
        Devuelve un registro del archivo checkout.json.

        Args:
            index (int): Posición del registro.

        Returns:
            dict
        """

        checkout = JsonReader.read_json(
            "tests/data/checkout.json"
        )

        return checkout[index]