import unittest
from chatbot import get_reply

class TestChatbot(unittest.TestCase):
    def test_keyword_harga(self):
        self.assertIn("harga", get_reply("harganya berapa kak?").lower())

    def test_huruf_besar(self):
        self.assertIn("halo", get_reply("HALO KAK").lower())

    def test_jambu_bukan_jam(self):
        self.assertNotIn("08.00", get_reply("ada jambu ga kak?").lower())

    def test_none_tidak_error(self):
        hasil = get_reply(None)
        self.assertIsInstance(hasil, str)
        self.assertTrue(len(hasil) > 0)

if __name__ == "__main__":
    unittest.main()