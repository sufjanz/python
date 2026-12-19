import os

file = open ('example.txt', 'r')
file.close

with open('example.txt', 'r') as file:
    content = file.read()

with open('example.txt', 'r') as file:
    content = file.read()
    line = file.readline()
    lines = file.readlines()

with open('example.txt', 'w') as file:
    file.write('Hello World!')
    
lines = ('Hello, World!\n', 'Welcome to Python!\n')
with open('example.txt', 'w') as file:
    file.writelines(lines)

with open('example.txt', 'r') as file:
    file.seel(0)
    data = file.read()
    print(data)

if os.path.exists('example.txt'):
    print('File Exists!')

with open("example.txt", 'a') as file:
    file.write("New data appended.")

data = b'This is some binary data'
with open('example.bin', 'wb') as file:
    file.write(data)

with open('example.bin', 'rb') as binary_file:
    data = binary_file.read()