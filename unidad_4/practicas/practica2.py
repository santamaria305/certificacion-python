import unittest
def sumar(numero1, numero2):
    return numero1 + numero2
class Pruebadesumar(unittest.TestCase):
    def test_sumar(self):
        self.assertAlmostEqual(sumar(7, 4), 11)

def restar(numero1, numero2):
    return numero1 - numero2
class Pruebaderestar(unittest.TestCase):
    def test_restar(self):
        self.assertAlmostEqual(restar(20, 10), 10)


def multiplicar(numero1, numero2):
    return numero1 * numero2
class Pruebademultiplicar(unittest.TestCase):
    def test_multiplicar(self):
        self.assertAlmostEqual(multiplicar(5, 4), 20)


def dividir(numero1, numero2):
    return numero1 / numero2
class Pruebadedividir(unittest.TestCase):
    def test_dividir(self):
        self.assertAlmostEqual(dividir(10, 2), 5)