"""Translate supported text to/from International Morse code."""
from __future__ import annotations
import argparse

MORSE={"A":".-","B":"-...","C":"-.-.","D":"-..","E":".","F":"..-.","G":"--.","H":"....","I":"..","J":".---","K":"-.-","L":".-..","M":"--","N":"-.","O":"---","P":".--.","Q":"--.-","R":".-.","S":"...","T":"-","U":"..-","V":"...-","W":".--","X":"-..-","Y":"-.--","Z":"--..",**{str(n):code for n,code in enumerate(("-----",".----","..---","...--","....-",".....","-....","--...","---..","----."))},".":".-.-.-",",":"--..--","?":"..--..","'":".----.","!":"-.-.--","/":"-..-.","(":"-.--.",")":"-.--.-","&":".-...",":":"---...",";":"-.-.-.","=":"-...-","+":".-.-.","-":"-....-","_":"..--.-","\"":".-..-.","$":"...-..-","@":".--.-."}
REVERSE={value:key for key,value in MORSE.items()}

def encode(text:str)->str:
    words=[]
    for word in text.split():
        codes=[]
        for char in word.upper():
            if char not in MORSE: raise ValueError(f"unsupported character: {char}")
            codes.append(MORSE[char])
        words.append(" ".join(codes))
    return " / ".join(words)

def decode(code:str)->str:
    if not code.strip(): return ""
    words=[]
    for part in code.split("/"):
        symbols=part.split(); chars=[]
        for symbol in symbols:
            if symbol not in REVERSE: raise ValueError(f"unknown Morse symbol: {symbol}")
            chars.append(REVERSE[symbol])
        words.append("".join(chars))
    return " ".join(words)

def main():
    parser=argparse.ArgumentParser(description="Translate supported text and International Morse code offline.")
    parser.add_argument("mode",choices=("encode","decode")); parser.add_argument("text")
    args=parser.parse_args()
    try: result=encode(args.text) if args.mode=="encode" else decode(args.text)
    except ValueError as exc: print(f"error: {exc}"); return 2
    print(result); return 0

if __name__=="__main__": raise SystemExit(main())
