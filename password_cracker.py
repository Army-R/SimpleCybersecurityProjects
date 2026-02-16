import hashlib

founded = 0
input_hash = input('Enter the MD5 hash password: ')
pwd_doc = input('Enter the password dictionary: ')

try:
    pwd_file = open(pwd_doc, 'r')
except:
    print(f'Error: {pwd_doc} not found')

for word in pwd_file:
    cypher_word = word.encode('utf-8')
    hash_word = hashlib.md5(cypher_word.strip())
    digest = hash_word.hexdigest()

    if digest == input_hash:
        print(f'Cracked password!\n Password is: {word}')
        founded = 1
        break

if not founded:
    print(f'The password is not present on the provided password dictionary: {pwd_doc}')