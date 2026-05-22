from cryptography.fernet import Fernet


# Generate secret key
key = Fernet.generate_key()

print("Secret Key:", key)


# Create encryption object
cipher = Fernet(key)


# Original message
message = "hello".encode()


# Encrypt message
encrypted_message = cipher.encrypt(message)

print("Encrypted:", encrypted_message)


# Decrypt message
decrypted_message = cipher.decrypt(encrypted_message)

print("Decrypted:", decrypted_message.decode())