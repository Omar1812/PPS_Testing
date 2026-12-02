
# PPS Testing - Palíndromos

## Descripción

Este proyecto consiste en un programa desarrollado en Python 3 que permite comprobar si una palabra o frase es palíndroma.

El programa ignora las mayúsculas, los espacios, los signos de puntuación y los acentos. Además, permite introducir varias frases hasta que el usuario escriba "salir".

También se han realizado pruebas unitarias utilizando la librería unittest para comprobar el funcionamiento de la función esPalindromo().

## Estructura del proyecto

- `src/charfun.py`: contiene el programa principal y la función esPalindromo().
- `tests/test_charfun.py`: contiene las pruebas unitarias.
- `.gitignore`: indica los archivos que no se deben subir al repositorio.
- `requirements.txt`: recoge las dependencias del proyecto.

## Requisitos

- Python 3.

No es necesario instalar librerías externas, ya que unittest y unicodedata vienen incluidos en Python.

## Ejecución del programa

Desde la carpeta principal del proyecto:

```bash
python3 src/charfun.py
```

## Ejecución de las pruebas

Desde la carpeta principal del proyecto:

```bash
python3 -m unittest discover -s tests -v
```
