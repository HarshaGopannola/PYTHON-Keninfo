import re

class FormValidator:

    @staticmethod
    def validate_email(email):
        pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9]+\.[a-zA-Z]{2,}$"
        return bool(re.match(pattern, email))
    
    @staticmethod
    def validate_phone(phone):
        pattern = r"^[6-9]\d{9}$"
        return bool(re.match(pattern, phone))
    
    @staticmethod
    def validate_password(password):
        has_upper = re.search(r"[A-Z]", password)
        has_lower = re.search(r"[a-z]", password)
        has_digit = re.search(r"\d", password)
        has_special = re.search(r"[!@#$%^&*]", password)
        has_length = len(password) >= 8

        errors = []
        if not has_upper:
            errors.append("needs uppercase letter")
        if not has_lower:
            errors.append("needs lowercase letter")
        if not has_digit:
            errors.append("needs a number")
        if not has_special:
            errors.append("needs a special character")
        if not has_length:
            errors.append("needs minimum 8 charaxters")

        if not errors:
            return "Strong Password"
        return "Weak Password - " + ", ".join(errors)
    
    @staticmethod
    def validate_pincode(pincode):
        pattern = r"^[1-9][0-9]{5}$"
        return bool(re.match(pattern, pincode))
    
validator = FormValidator()

emails = ["harsha@gmail.com", "Reddy@gmail.in", "hr@yahoo.com.in", "email.com"]
phones = ["1234567890", "8989898989", "5123987678", "98743"]
passwords = ["Secure@123", "weakpass123", "Vardhan@9822", "NOWAY!@#"]
pincodes = ["509210", "035678", "500032", "67854"]

print("=== EMAIL VALIDATION ===")
for email in emails:
    status = "Valid" if validator.validate_email(email) else "Invalid" 
    print(f"{email}: {status}")

print("=== PHONE VALIDATION ===")
for phone in phones:
    status = "Valid" if validator.validate_phone(phone) else "Invalid" 
    print(f"{phone}: {status}")
        
print("=== PASSWORD VALIDATION ===")
for password in passwords:
    print(f"{password}: {validator.validate_password(password)}")
        
print("=== PINCODE VALIDATION ===")
for pincode in pincodes:
    status = "Valid" if validator.validate_pincode(pincode) else "Invalid" 
    print(f"{pincode}: {status}")
        
        
        
