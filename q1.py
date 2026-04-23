# Program to demonstrate numeric data types and type conversion

# Integer data type
num_int = 10
print(f"Integer Value: {num_int}, Type: {type(num_int)}")

# Float data type
num_float = 20.5
print(f"Float Value: {num_float}, Type: {type(num_float)}")

# Type Conversion: Integer to Float
converted_float = float(num_int)
print(f"Converted to Float: {converted_float}, Type: {type(converted_float)}")

# Type Conversion: Float to Integer
converted_int = int(num_float)
print(f"Converted to Integer: {converted_int}, Type: {type(converted_int)}")

# String to Integer conversion
num_str = "100"
converted_str_int = int(num_str)
print(f"String '{num_str}' converted to Integer: {converted_str_int}, Type: {type(converted_str_int)}")
