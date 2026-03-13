# Write a Python program that can append the content of one file to another file.

file = open("Codingal.txt", "r")
b = file.read()
file.close()

file = open("demo.txt", "a")
file.write(b)
file.close()