def xor_decrypt(data, key):
    return ''.join(chr(b ^ key) for b in data)
