
"""
charfun.py
Programa que comprueba si una frase es palíndroma.
El programa continúa preguntando hasta que el usuario escriba "salir".
"""

import unicodedata

def esPalindromo(cadena):
    """
    Comprueba si una cadena es palíndroma.
    Ignora espacios, signos de puntuación, tildes y mayúsculas.
    """

    # Comprobar que el dato recibido es una cadena
    if not isinstance(cadena, str):
        return False

    # Eliminar tildes y diéresis
    cadena = unicodedata.normalize("NFD", cadena)
    cadena = ''.join(
        caracter for caracter in cadena
        if unicodedata.category(caracter) != "Mn"
    )

    # Eliminar espacios y signos de puntuación
    cadena_limpia = ''.join(
        caracter.lower() for caracter in cadena
        if caracter.isalnum()
    )

    # Comparar la cadena con su inversa
    return cadena_limpia == cadena_limpia[::-1]


def main():
    """Solicita frases al usuario hasta que escriba salir."""

    while True:
        frase = input("Introduce una frase (o escribe 'salir' para terminar): ")

        if frase.lower() == "salir":
            print("Programa finalizado.")
            break

        if esPalindromo(frase):
            print("La frase es palíndroma.")
        else:
            print("La frase no es palíndroma.")


if __name__ == "__main__":
    main()
