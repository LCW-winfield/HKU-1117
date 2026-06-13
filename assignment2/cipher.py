number = int(input())
plain_text = input()
key_word = input()
result = []

if number == 1:
    key = key_word + plain_text
    for j in range(len(plain_text)):
        enc = (ord(plain_text[j]) - ord('A') + ord(key[j]) - ord('A')) % 26
        result.append(chr(enc + ord('A')))

elif number == 2:
    key = key_word
    for j in range(len(plain_text)):
        dec = (ord(plain_text[j]) - ord('A') - ord(key[j]) - ord('A') + 26) % 26
        result.append(chr(dec + ord('A')))
        key += (chr(dec + ord('A')))

print(''.join(result))
