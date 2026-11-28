# Morse Code Translator

Translate supported Latin letters, digits, and common punctuation to International Morse and back. Letters are separated by spaces; words use ` / `. No network or audio generation is involved.

```powershell
py -3.12 .\morse_code_translator.py encode "SOS HELP"
py -3.12 .\morse_code_translator.py decode "... --- ... / .... . .-.. .--."
py -3.12 -m unittest discover -s tests -v
```

Input is case-insensitive for encoding; decoded letters are uppercase. Unsupported characters and unknown Morse groups are reported instead of guessed.
