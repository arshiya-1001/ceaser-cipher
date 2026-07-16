print("The Ceaser Cipher Algorithm using python:")
word=input("Enter the plain text:").upper()
key=int(input("Enter the key value:"))
alphabets=['A','B','C','D','E','F','G','H','I','J','K','L','M',
           'N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
encrypted=""
decrypted=""
for i in word:
    if i in alphabets:
        index=alphabets.index(i)
        new_index=(index+key)%26
        encrypted+=alphabets[new_index]
        new_index=(index-key)%26
        decrypted+=alphabets[new_index]
print("The encrypted word:", encrypted)
print("The decrypted word:",decrypted)