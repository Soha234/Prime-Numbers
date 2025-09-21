def isPrime(n):
    if n<= 1:
        return False
    for i in range(2,n):
        if n % i == 0:
            return False
    return True

n = int(input("Enter a number to check if it's prime or not:"))
print(f"The number {n} is a Prime number" if isPrime(n) else f"The number {n} is not a Prime number.")
print(f"Time Complexity: O(n) \n Space Complexity: O(1)")


#Reduced Brute force method to n//2
def isPrime(n):
    if n<= 1:
        return False
    for i in range(2,n//2 + 1):
        if n % i == 0:
            return False
    return True

n = int(input("Enter a number to check if it's prime or not:"))
print(f"The number {n} is a Prime number" if isPrime(n) else f"The number {n} is not a Prime number.")
print(f"Time Complexity: O(n/2) \n Space Complexity: O(1)")


#Reduced Brute force method to √n
def isPrimeBruteForce(n):
    if n <= 1:
        return False
    for i in range(2,int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

n = int(input("Enter a number to check if it's prime or not:"))
print(f"The number {n} is a Prime number" if isPrime(n) else f"The number {n} is not a Prime number.")
print(f"Time Complexity: O(n) \n Space Complexity: O(1)")