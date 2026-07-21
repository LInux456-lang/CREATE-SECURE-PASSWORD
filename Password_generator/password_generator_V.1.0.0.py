import secrets
import string

print('------CREATING SECURE PASSWORD------')
print('------------------------------------')

# 1. Define the alphabet (uppercase/lowercase letters, digits, and symbols)
alphabet = string.ascii_letters + string.digits + string.punctuation

# 2. Generate 9 random characters and join them into a string
length = 100000000000000000000000000000000000000
password = ''.join(secrets.choice(alphabet) for _ in range(length))

print(f'Your password is: {password}')




