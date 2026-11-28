import unittest
from morse_code_translator import decode, encode

class MorseTests(unittest.TestCase):
    def test_sos(self): self.assertEqual(encode("SOS"),"... --- ...")
    def test_word_separator(self): self.assertEqual(encode("HI THERE"),".... .. / - .... . .-. .")
    def test_digits(self): self.assertEqual(decode(encode("2026")),"2026")
    def test_lowercase(self): self.assertEqual(encode("abc"),".- -... -.-.")
    def test_punctuation(self): self.assertEqual(decode(encode("WAIT!")),"WAIT!")
    def test_empty(self): self.assertEqual(encode("  "),""); self.assertEqual(decode(" "),"")
    def test_unsupported_character(self):
        with self.assertRaisesRegex(ValueError,"unsupported character"): encode("hi🙂")
    def test_unknown_code(self):
        with self.assertRaisesRegex(ValueError,"unknown Morse symbol"): decode("......")
    def test_multiple_whitespace(self): self.assertEqual(decode("...   ---   ..."),"SOS")
    def test_full_roundtrip_subset(self):
        text="Meet at 7:30, OK?"; self.assertEqual(decode(encode(text)),text.upper())

if __name__=="__main__": unittest.main()
