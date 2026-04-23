# Multiple Exception Handling
try:
    my_list = [1, 2]
    print(my_list[5]) # IndexError
except (IndexError, KeyError) as e:
    print(f"Caught a collection error: {e}")
except Exception as e:
    print(f"General error: {e}")
