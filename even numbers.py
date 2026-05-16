'''
n=int(input("enter a num:"))
i=1
while i<=n:
    if i%2==0:
        print(i)
    i=i+1
    
'''
''''
n=int(input("enter a number:"))
if n%3==0 and n%5==0:
    print("yes it is divisible by both 3 and 5")
else:
    print("no it is not divisible by 3 and 5")
'''
'''
import random
fix=random.randint(1,4)
i=1
while i<=3:
    guess=int(input("enter a number:"))
    if guess==fix:
       print("you won the game")
       break
    else:
       print("wrong guess")
    i=i+1
else:
    print("you lost the game")
'''
'''
def sieve_of_eratosthenes(limit):
    """ Returns a list of prime numbers up to the given limit. """
    is_prime = [True] * (limit + 1)
    p = 2
    while (p * p <= limit):
        if (is_prime[p] == True):
            for i in range(p * p, limit + 1, p):
                is_prime[i] = False
        p += 1
    return [p for p in range(2, limit + 1) if is_prime[p]]

def find_prime_pair(N):
    if N < 2:
        return -1
    
    primes = sieve_of_eratosthenes(N)
    prime_set = set(primes)  # For quick lookup

    for p in primes:
        complement = N - p
        if complement in prime_set:
            return (min(p, complement), max(p, complement))

    return -1

# Read input
N = int(input().strip())

# Find the prime pair
result = find_prime_pair(N)

# Output the result
if result != -1:
    print(f"{result[0]} {result[1]}")
else:
    print(-1)
'''


'''
def sieve_of_eratosthenes(limit):
    is_prime = [True] * (limit + 1)
    p = 2
    while (p * p <= limit):
        if (is_prime[p] == True):
            for i in range(p * p, limit + 1, p):
                is_prime[i] = False
        p += 1
    return [p for p in range(2, limit + 1) if is_prime[p]]

def find_prime_pair(N):
    if N < 2:
        return -1
    
    primes = sieve_of_eratosthenes(N)
    print(f"Primes up to {N}: {primes}")
    prime_set = set(primes)  

    for p in primes:
        complement = N - p
        print(f"Checking pair: {p} + {complement}")  
        if complement in prime_set:
            return (min(p, complement), max(p, complement))

    return -1


N = int(input().strip())


result = find_prime_pair(N)


if result != -1:
    print(f"{result[0]} {result[1]}")
else:
    print(-1)

'''
'''
def sieve_of_eratosthenes(limit):
    """ Returns a list of prime numbers up to the given limit. """
    is_prime = [True] * (limit + 1)
    p = 2
    while (p * p <= limit):
        if (is_prime[p] == True):
            for i in range(p * p, limit + 1, p):
                is_prime[i] = False
        p += 1
    return [p for p in range(2, limit + 1) if is_prime[p]]

def find_prime_pair(N):
    if N < 2:
        return -1
    
    primes = sieve_of_eratosthenes(N)
    print(f"Primes up to {N}: {primes}")  # Debug: print primes up to N
    prime_set = set(primes)  # For quick lookup

    for p in primes:
        complement = N - p
        print(f"Checking pair: {p} + {complement}")  # Debug: check each pair
        if complement in prime_set:
            return (min(p, complement), max(p, complement))

    return -1

# Read input
N = int(input().strip())

# Find the prime pair
result = find_prime_pair(N)

# Output the result
if result != -1:
    print(f"{result[0]} {result[1]}")
else:
    print(-1)
'''
'''
def count_similar_pairs(strArr):
    from collections import defaultdict
    char_set_count = defaultdict(int)
    for s in strArr:
        char_set = frozenset(s)  
        char_set_count[char_set] += 1
    similar_pairs = 0
    for count in char_set_count.values():
        if count > 1:
            
            similar_pairs += (count * (count - 1)) // 2
    
    return similar_pairs


M = int(input().strip())  
strArr = input().strip().split() 
result = count_similar_pairs(strArr)
print(result)
'''
'''
def min_squares(value):
    dp = [float('inf')] * (value + 1)
    dp[0] = 0  
    perfect_squares = []
    i = 1
    while i * i <= value:
        perfect_squares.append(i * i)
        i += 1
    for i in range(1, value + 1):
        for square in perfect_squares:
            if square > i:
                break
            dp[i] = min(dp[i], dp[i - square] + 1)
    return dp[value]
value = int(input().strip())
result = min_squares(value)
print(result)
'''
'''
def replace_binary_string(binary_string):
    total_replacements = 0      
    while "10" in binary_string:
        current_replacements = 0 
        new_string = list(binary_string)  
        for i in range(len(new_string) - 1):
            if new_string[i] == '1' and new_string[i + 1] == '0':
                new_string[i], new_string[i + 1] = '0', '1'
                current_replacements += 1 
                total_replacements += 1 

        binary_string = ''.join(new_string)  

    return binary_string, total_replacements

binary_string = input().strip()
final_string, replacement_count = replace_binary_string(binary_string)
print(final_string)
print(replacement_count)
'''
'''
def best_pair(powers):
    # Create a list of tuples (power, ID)
    indexed_powers = [(power, index) for index, power in enumerate(powers)]
    
    # Sort by power descending, and by ID ascending
    indexed_powers.sort(key=lambda x: (-x[0], x[1]))
    
    # Select the best pair (first two in the sorted list)
    best1 = indexed_powers[0]
    best2 = indexed_powers[1]
    
    # Get their IDs and sort them in ascending order
    best_ids = sorted([best1[1], best2[1]])
    
    return best_ids

# Read input
m = int(input().strip())
powers = []

for _ in range(m):
    bill = int(input().strip())
    powers.append(bill)

# Get the best pair
best_ids = best_pair(powers)

# Output the result with zero-padding
print(f"{best_ids[0]:02}{best_ids[1]:02}")
'''

def best_pair(powers):
    indexed_powers = [(power, index) for index, power in enumerate(powers)]
    indexed_powers.sort(key=lambda x: (-x[0], x[1]))
    best1 = indexed_powers[0]
    best2 = indexed_powers[1]
    best_ids = sorted([best1[1], best2[1]])
    return best_ids
m = int(input().strip())
powers = []
for _ in range(m):
    bill = int(input().strip())
    powers.append(bill)
best_ids = best_pair(powers)
print(best_ids[0],best_ids[1])



































    
