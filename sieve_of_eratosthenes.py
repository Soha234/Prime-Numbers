def sieve_of_eratosthenes(n):
    if n < 2:
        return [] #No primes less than 2
    
    isPrime = [True]*(n + 1)
    isPrime [0], isPrime[1] = False, False

    for i in range(2,int(n**0.5)+1):
        if isPrime[i] == True:
            for j in range(i * i, n + 1, i):
                isPrime[j] = False
    
    primes = [i for i, prime in enumerate(isPrime) if prime == True]
    return primes

print(sieve_of_eratosthenes(200))
print(f"Time Complextiy: 0(nlog(n)). Space Complexity: 0(n)")