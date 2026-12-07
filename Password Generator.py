import secrets
import string

total = string.ascii_letters + string.digits + string.punctuation
length = 16
# secrets is designed for passwords and tokens; random is not.
password = "".join(secrets.choice(total) for _ in range(length))
print(password)
