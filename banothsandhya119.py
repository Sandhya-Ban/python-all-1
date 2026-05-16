#Q1
'''
def is_palindrome(s):
    original_s= ''.join(i.lower() for i in s if i.isalnum())
    reversed_s = original_s[::-1]
    return original_s == reversed_s
s = input()
res=is_palindrome(s)
if res:
    print("Yes,it's palindrome!")
else:
    print("No,its not palindrome!")
'''
import math

# Function to check if a number is prime
def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0:
            return False
    return True

# Read the input file and process each line
def process_file(filename):
    with open(filename, 'r') as file:
        # Read lines from the file
        lines = file.readlines()
        
        for line_num, line in enumerate(lines, 1):
            # Split the line into a list of integers
            numbers = list(map(int, line.split()))
            
            # Initialize counts
            even_count = 0
            odd_count = 0
            prime_count = 0
            
            # Process each number
            for num in numbers:
                if num % 2 == 0:
                    even_count += 1
                else:
                    odd_count += 1
                
                if is_prime(num):
                    prime_count += 1
            
            # Print the results for the current line
            print(f"Line {line_num}: Even count: {even_count}")
            print(f"Line {line_num}: Odd count: {odd_count}")
            print(f"Line {line_num}: Prime count: {prime_count}")

# File path to the input text file
input_file = 'input.txt'

# Call the function to process the file
process_file(input_file)

