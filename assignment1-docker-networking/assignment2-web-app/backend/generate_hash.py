"""
Password Hash Generator Script
Run this script to generate bcrypt hashes for new passwords.
Usage: python generate_hash.py <password>
"""
import bcrypt
import sys

def generate_hash(password: str) -> str:
    """Generate a bcrypt hash for the given password"""
    salt = bcrypt.gensalt(rounds=12)
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')

def verify_password(password: str, hashed: str) -> bool:
    """Verify a password against a hash"""
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))

if __name__ == "__main__":
    # Default passwords for testing
    test_passwords = {
        'admin': 'admin123',
        'user1': 'password1',
        'user2': 'password2'
    }
    
    if len(sys.argv) > 1:
        # Generate hash for command line argument
        password = sys.argv[1]
        hash_value = generate_hash(password)
        print(f"Password: {password}")
        print(f"Hash: {hash_value}")
    else:
        # Generate hashes for default test passwords
        print("Generated password hashes for test users:\n")
        for username, password in test_passwords.items():
            hash_value = generate_hash(password)
            print(f"Username: {username}")
            print(f"Password: {password}")
            print(f"Hash: {hash_value}")
            print(f"Verification: {verify_password(password, hash_value)}")
            print("-" * 50)
