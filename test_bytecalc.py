"""Testes da ByteCalc com unittest, sem dependências externas."""

import unittest
from conversor import converter
from download import calcular_tempo, formatar_tempo


class TestConversor(unittest.TestCase):
    def test_byte_para_bits(self):
        self.assertEqual(converter(1, "B", "b"), 8)

    def test_mb_para_bytes(self):
        self.assertEqual(converter(1, "MB", "B"), 1_000_000)

    def test_mib_para_bytes(self):
        self.assertEqual(converter(1, "MiB", "B"), 1_048_576)

    def test_gb_para_gib(self):
        self.assertAlmostEqual(converter(1, "GB", "GiB"), 0.9313225746)

    def test_unidade_invalida(self):
        with self.assertRaises(ValueError):
            converter(1, "XYZ", "B")

    def test_valor_negativo(self):
        with self.assertRaises(ValueError):
            converter(-1, "B", "b")

    def test_infinito(self):
        with self.assertRaises(ValueError):
            converter(float("inf"), "B", "b")


class TestDownload(unittest.TestCase):
    def test_tempo(self):
        self.assertEqual(calcular_tempo(100, "MB", 100), 8)

    def test_velocidade_zero(self):
        with self.assertRaises(ValueError):
            calcular_tempo(1, "GB", 0)

    def test_formatacao(self):
        self.assertEqual(formatar_tempo(120), "2.00 minutos")


if __name__ == "__main__":
    unittest.main()
