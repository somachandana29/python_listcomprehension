# 20.	Print "Even" or "Odd" for numbers 1–10 using list comprehension.
l_c=['even' if x%2==0 else 'odd'  for x in range(1,10)]
print(l_c)
# 21.	Find the length of each word in ["Ajay","Python","Django"].
n=["Ajay","Python","Django"]
length=[len(n) for n in n]
print(length)
# 22.	Extract file extensions from ["data.csv","report.pdf","image.png"].
n= ["data.csv", "report.pdf", "image.png"]
extensions = [x.split(".")[1] for x in n]
print(extensions)
# 23.	Create a dictionary where keys are numbers 1–5 and values are their squares.
squares = {x: x**2 for x in range(1, 6)}
print(squares)
# 24.	Map characters of "ABC" to their ASCII values using dictionary comprehension.
d = {ch: ord(ch) for ch in "ABC"}
print(d)
# 25.	Combine ['a','b','c'] and [1,2,3] into a dictionary using comprehension.
keys=['a','b','c']
values=[1,2,3]
res={k:v for k,v in zip(keys,values) }
print(res)
# 26.	Generate all prime numbers between 1 and 100 using list comprehension.
primes = [n for n in range(2, 101)
          if all(n % i != 0 for i in range(2, int(n**0.5) + 1))]
print(primes)
# 27.	Create all possible pairs (x, y) from [1,2,3] and [3,1,4] where x ≠ y.
pairs = [(x, y) for x in [1, 2, 3] for y in [3, 1, 4] if x != y]
print(pairs)

# 28.	Generate palindrome numbers between 1 and 100.
palindromes = [n for n in range(1, 101) if str(n) == str(n)[::-1]]
print(palindromes)
# 29.	Add elements from two lists [1,2,3] and [10,20,30] using list comprehension.
result = [x + y for x, y in zip([1, 2, 3], [10, 20, 30])]
print(result)
# 30.	Extract all student names from [{'name':'Ajay','marks':80},{'name':'Riya','marks':90}].
students = [
    {'name': 'Ajay', 'marks': 80},
    {'name': 'Riya', 'marks': 90}
]

names = [student['name'] for student in students]
print(names)
# 31.	Generate all palindromic numbers between 1 and 1000.
palindromes = [n for n in range(1, 1001)
               if str(n) == str(n)[::-1]]
print(palindromes)
# 32.	Get all words starting with 'a' from ['apple','ant','banana','ball'].
words = ['apple', 'ant', 'banana', 'ball']

result = [word for word in words if word.startswith('a')]
print(result)
# 33.	Generate numbers between 1 and 20 that are divisible by 2 or 3.
nums = [n for n in range(1, 21) if n % 2 == 0 or n % 3 == 0]
print(nums)
# 34.	Generate all coordinate pairs [x, y] where x and y range from 0 to 2.
coordinates = [[x, y] for x in range(3) for y in range(3)]
print(coordinates)
