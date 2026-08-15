# STRING INDEXING AND SLICING
"""1. String Indexing

A string is a sequence of characters.
Each character has a position called index.

Python uses 0-based indexing."""
name="Abhishek"

#accessing characters using positive indexing
print(name[0])  # 'A'
print(name[3])  # 'i'
print(name[7])  # 'k'

# 2. Negative Indexing Python also allows negative indexes, starting from the end.
print(name[-1])  # 'k'
print(name[-2])  # 'e'
print(name[-3])  # 'h

# 3. String Slicing
"""Slicing allows you to extract a substring from a string."""
#slicing syntax: string[start:end]:  
# start index → included
# end index → excluded
print(name[0:5])  # 'Abhis' (index 1,2,3,4 are included, index 5 is excluded)
print(name[2:6])  # 'hishe' (index 2,3,4,5 are included, index 6 is excluded)
print(name[:4])   # 'Abhi' (from start to index 4, index 4 is excluded)
print(name[3:])   # 'ishek' (from index 3 to end
print(name[:])    # 'Abhishek' (entire string)

# Slicing with Negative Indexes
print(name[-5:-1])  # 'ishe' (index -5,-4,-3,-2 are included, index -1 is excluded)
print(name[-7:-3])  # 'bhis' (index -7,-6
print(name[-4:])    # 'hek' (from index -4 to end)
print(name[:-3])    # 'Abhis' (from start to index -3, index -3 is excluded)
print(name[-8:])    # 'Abhishek' (entire string)

# Slicing with Step
"""You can also specify a step value to skip characters."""
# step slicing syntax: string[start:end: step]: 
print(name[0:8:2])  # 'Ahsk' (every 2nd character from index 0 to 7)
print(name[1:8:3])  # 'bhk' (every 3
print(name[::2])    # 'Ahsk' (every 2nd character from entire string)
print(name[::-1])   # 'kehsihbA' (reverses the string) (index -7,-6,-5,-4 are included, index -3 is excluded)


