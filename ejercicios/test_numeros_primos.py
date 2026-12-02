import unittest
from numeros_primos import es_primo, primos

class TestNumerosPrimos(unittest.TestCase):

    def test_es_primo(self):
        # Casos que DEBEN ser primos
        self.assertTrue(es_primo(2))
        self.assertTrue(es_primo(3))
        self.assertTrue(es_primo(7))
        self.assertTrue(es_primo(13))
        self.assertTrue(es_primo(17))

        # Casos que NO son primos
        self.assertFalse(es_primo(1))
        self.assertFalse(es_primo(0))
        self.assertFalse(es_primo(-5))
        self.assertFalse(es_primo(4))
        self.assertFalse(es_primo(9))
        self.assertFalse(es_primo(15))

    def test_lista_primos(self):
        # Verificar la lista generada hasta N
        self.assertEqual(primos(10), [2, 3, 5, 7])
        self.assertEqual(primos(1), [])
        self.assertEqual(primos(2), [2])
        self.assertEqual(primos(20), [2, 3, 5, 7, 11, 13, 17, 19])

if __name__ == '__main__':
    unittest.main()