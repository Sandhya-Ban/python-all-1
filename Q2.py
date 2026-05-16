def is_prime(num):
    """Check if a number is prime."""
    if num <= 1:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

def process_line(line):
    """Process a single line to find the count of even, odd, and prime numbers."""
    numbers = line.split()
    even_count = 0
    odd_count = 0
    prime_count = 0
    
    for number in numbers:
        try:
            num = int(number)
        except ValueError:
            continue  # Skip non-integer values
        
        if num % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
        
        if is_prime(num):
            prime_count += 1
    
    return even_count, odd_count, prime_count

def main():
    """Read the input file and output counts for each line."""
    with open('input.txt', 'r') as file:
        lines = file.readlines()

    for line_num, line in enumerate(lines, start=1):
        line = line.strip()
        even_count, odd_count, prime_count = process_line(line)
        
        # Output the result in the required format
        print(f"Line {line_num}: Even count: {even_count}")
        print(f"Line {line_num}: Odd count: {odd_count}")
        print(f"Line {line_num}: Prime count: {prime_count}")

if __name__ == '__main__':
    main()
