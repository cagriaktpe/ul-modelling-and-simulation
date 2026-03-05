import re
from email_validator_dfa import EmailValidatorDFA

def main():
    print("=== Email Validator DFA (Project 5) ===\n")
    print("Email Format: name@string1.string2")
    print("Rules:")
    print("- NAME (Rule 2): Contains at least one digit or underscore, starts with letter")
    print("- STRING1 (Rule 2): Non-empty, letters are placed before digits")
    print("- STRING2 (Value 2): 'rec', 'ec', or 'rem'")
    print()
    
    validator = EmailValidatorDFA()
    
    # Test examples
    test_emails = [
        "abc1@def123.rec",      # Valid
        "a_bc@letters123.ec",   # Valid
        "test2@abc456.rem",     # Valid
        "1abc@def. rec",         # Invalid (name starts with digit)
        "abc@123def.rec",       # Invalid (string1 starts with digit)
        "abc@def.com",          # Invalid (string2 not in allowed values)
        "abcd@def123.rec",      # Invalid (name has no digit/underscore)
    ]
    
    print("\n=== Test Results ===")
    for email in test_emails:
        valid, message = validator.validate_email(email)
        status = "✓ VALID" if valid else "✗ INVALID"
        print(f"{email: <20} {status:<10} {message}")
    
    # Interactive testing
    print("\n=== Interactive Testing ===")
    while True:
        user_input = input("\nEnter an email to test (or 'exit' to exit): ").strip()
        if user_input.lower() == 'exit':
            break
        
        valid, message = validator.validate_email(user_input)
        status = "✓ VALID" if valid else "✗ INVALID"
        print(f"Result: {status} - {message}")

if __name__ == "__main__":
    main()