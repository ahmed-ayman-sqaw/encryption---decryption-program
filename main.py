
#Encryption & Decryption Program#



import string
import random

chars = " "+string.ascii_letters+string.digits+string.punctuation
chars = list(chars)

"""
chars = [' ', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n',
 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E',
   'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V',
     'W', 'X', 'Y', 'Z', '0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '!', '"', '#',
       '$', '%', '&', "'", '(', ')', '*', '+', ',', '-', '.', '/', ':', ';', '<', '=', '>',
         '?', '@', '[', '\\', ']', '^', '_', '`', '{', '|', '}', '~']
"""

key = chars.copy()
random.shuffle(key)#shuffle returns None
"""
key = ['&', '1', '$', 'k', 'X', '@', 'w', '=', 'W', "'", 'a', 's', 'p', '[', '_', ')',
 'i', 'h', 'o', 'd', '0', ']', '`', 'N', '{', 'j', '!', 'q', 'M', '2', 'r', '4', 'g', 'l',
   '/', '\\', 't', 'E', 'm', 'y', 'S', 'L', '>', 'b', 'Q', ':', 'P', 'O', 'u', '5', 'D', 'x',
     'T', 'V', ',', '}', '+', '(', ';', 'U', 'G', '"', ' ', 'H', 'K', '%', '^', 'f', '?', '<',
       '-', '7', 'C', 'n', 'F', 'R', '9', 'z', '3', 'c', 'B', 'J', '8', '~', 'I', 'e', '6', '#', 
       'Y', '|', 'Z', 'v', '*', 'A', '.']
"""
 #Encryption#

explain_text = input("enter the text you want to encrypt >> ")# I LOVE YOU
cypher_text = ""
for letter in explain_text :
    index = chars.index(letter)
    cypher_text += key[index]    

print(explain_text)
print(cypher_text)


 #Decryption#

cypher_text = input("enter the text you want to decrypt >> ")# 
explain_text = ""
for letter in cypher_text :
    index = key.index(letter)
    explain_text += chars[index]    

print(explain_text)
print(cypher_text)

