
import unittest

from src.charfun import esPalindromo

class TestEsPalindromo(unittest.TestCase):

    def test_palindromos_correctos(self):
        self.assertEqual(esPalindromo("ana"), True)
        self.assertEqual(esPalindromo("Dábale arroz a la zorra el abad"), True)
        self.assertEqual(esPalindromo("Anita lava la tina"), True)

    def test_no_palindromos(self):
        self.assertEqual(esPalindromo("Hola mundo"), False)
        self.assertEqual(esPalindromo("Python"), False)

    def test_mayusculas_y_minusculas(self):
        self.assertEqual(esPalindromo("Ana"), True)
        self.assertEqual(esPalindromo("AnA"), True)

    def test_espacios_y_puntuacion(self):
        self.assertEqual(esPalindromo("A man, a plan, a canal: Panama"), True)
        self.assertEqual(esPalindromo("Amo la paloma"), True)

    def test_tildes_y_dieresis(self):
        self.assertEqual(esPalindromo("ÁnA"), True)
        self.assertEqual(esPalindromo("Luz azul"), True)

    def test_cadenas_vacias(self):
        self.assertEqual(esPalindromo(""), True)
        self.assertEqual(esPalindromo("   "), True)

    def test_datos_inesperados(self):
        self.assertEqual(esPalindromo(123), False)
        self.assertEqual(esPalindromo(None), False)
        self.assertEqual(esPalindromo(["ana"]), False)

if __name__ == "__main__":
    unittest.main()
