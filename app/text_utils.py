def uppercase_ascii(text):
    return ''.join(chr(ord(c)-32) if 'a' <= c <= 'z' else c for c in text)
