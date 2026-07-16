class CaesarCipher:
    def __init__(self):
        self.alphabets=['A','B','C','D','E','F','G','H','I','J','K','L','M',
           'N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
    def encrypt(self):
        print("The Ceaser Cipher Algorithm using python:")
        en_word=input("Enter the plain text to be encrypted:").upper()
        key=int(input("Enter the key value:"))
        encrypted=""
        for i in en_word:
            if i in self.alphabets:
                index=self.alphabets.index(i)
                new_index=(index+key)%26
                encrypted+=self.alphabets[new_index]
        print("The encrypted text for the given plain text is:",encrypted)
    def decrypt(self):
        decrypted=""
        dec_word=input("Enter the plain text to be decrpyted:").upper()
        key=int(input("Enter the key value:"))
        for i in dec_word:
            if i in self.alphabets:
                index=self.alphabets.index(i)
                new_index=(index-key)%26
                decrypted+=self.alphabets[new_index]
        
        print("The decpryted text for the given plain text is:",decrypted) 
cipher=CaesarCipher()
cipher.encrypt()
cipher.decrypt()
   