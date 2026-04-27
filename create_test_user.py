# create_test_user.py
from db import register_user, create_tables

# Create tables first
create_tables()

# Create test user
result = register_user("Test User", "test@example.com", "9876543210", "123456")

if result['success']:
    print("✅ Test user created successfully!")
    print("\nLogin credentials:")
    print("Phone: 9876543210")
    print("Password: 123456")
else:
    print(f"❌ Error: {result['message']}")