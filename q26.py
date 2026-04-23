# Custom Exception
class InvalidAgeError(Exception):
    pass

def check_age(age):
    if age < 18:
        raise InvalidAgeError("Age must be 18 or above.")
    return "Eligible"

try:
    print(check_age(15))
except InvalidAgeError as e:
    print(f"Custom Error: {e}")
finally:
    print("Execution of age check complete.")
