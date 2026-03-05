def case_swap(input_string):
   
    # Convert string to a list
    char_list = list(input_string)
    
    # Iterate through the list by index to access each character directly
    for i in range(len(char_list)):
        char = char_list[i]
        
        # Check current case and transform it to the opposite.
        if char.isupper():
            char_list[i] = char.lower()
        elif char.islower():
            char_list[i] = char.upper()
        # If it's a number, space, or symbol, we don't do anything.
            
    # Join the list of characters back into a single string
    return "".join(char_list)

# Test code only runs when the script is executed directly
if __name__ == "__main__":
    
    test_strings = ["UnC ChaRloTtE", "I LoVe RISC-V", "O_0"]
    
    # Iterate through the test suite to automate verification
    for s in test_strings:
        result = case_swap(s)
        # Display the result to confirm logic matches expectation
        print(f"Original: {s} -> Swapped: {result}")