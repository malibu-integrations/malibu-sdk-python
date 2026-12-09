import unittest

from malibu_ai import MALIBU_API_BASE, MalibuClient


class TestMalibuClient(unittest.TestCase):
    def test_missing_key_raises(self) -> None:
        c = MalibuClient(api_key="")
        self.assertEqual(c.base_url, MALIBU_API_BASE)
        with self.assertRaises(ValueError):
            c.chat([{"role": "user", "content": "hi"}])


if __name__ == "__main__":
    unittest.main()
