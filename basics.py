# Two ways to print something in Python.
# first method
print ("Hello")
# second method
Name = "wajiha"       # After Declaring Variable
print(Name)
# Is se koi farq nai parta k quotes single lagi hain ya double agr quotes hongi to Python given data ko as-it-is display kara dy ga.
# agar quotes nai lgai to python usy variable ya number samjhy ga agr to vo number hoga to operations apply ho jaen gy +- etc lekin agr koi variable ha simple to error aye ga..
# agar hum pehly variable declare kr rhy hn or phr print krayn gy to phir beshuk declare krty time brackets na lgyn but agr simple print k sath ese kren gy to error aye ga.
# chahe hum double quotes me value likhen ya single me vo 'string' hi kehlaye gi.

print(2+2)  # isme simple answer display hoga add ho k.
print("2+2") # isme exact strings k ander wali value aye gi
print("2"+"2") # isy string concatenation kehty hn ; yaani k strings ko apas me jodna. isme answer bnta hai 22
print("Hello" +  "\nworld")

# SINGLE '=' ASSIGNS VALUE & DOUBLE '==' COMPAR
# Indentation refers to the space at the beginning of the code line. 
# variable is created when you assign a value to it.
x = 5
y = "hello world"
# this is a comment by hashtag sign.
'''This is a docstring. work same as a comment'''
# python has no command for declaring a variable. A variable is created the moment you first assign a value to it.

# if you want to specify the data type,this can be done through casting.

x = str(3)
x = int(3)
x = float(3) #  it will be 3.0

# GET THE TYPE
# you can get the type of var with type( function)
x = 5
y = "wajiha"
print(type(x))
print(type(y))
# variable names are case-sensitive.
# iska mtlb hai k vo check krty hn vo small a ko capital A k data se mixup ni krty
# Python can differentiate between uppercase & lowercase alphabet letters ( thats case sensitive)
a = 5 
A = "strings"
print(a)
print(A)
# so var names are case sensitive i.r (age and AGE are different)
# var name can't be any python keyword.
# var name can't start with a number.

# MULTI WORDS VARIABLE NAME ( var name with more than one word can be difficult to read)
# three cases for this ( camel, pascal, snake case)
# myVariableName = "john" #camel case , each word except the first starts with a capital letter.
# MyVariableName = "john" # pascal case , each word starts with a capital letter.
# my_variable_name = "john" # snake case , each word is separated by an underscore character.

#  MANY VALUES TO MULTIPLE VARIABLES .
# python allows you to assign multiple values to multiple variables in one line.
x, y, z = "orange", "peach", "strawbbery"
print(x)
print(y)
print(z)

#  ONE VALUE TO MULTIPLE VARIABLES 
# and you can assign same value to multiple variables
x = y = z = "orange"
print(x)
print(y)
print(z)

# UNPACK A COLLECTION
# collection of values in a list can be extract into vari
fruits = ["apple", "banana", "cherry"]
x ,x ,z =  fruits
print(x)
print(y)
print(z)
x = 5
y = "jia"
print(x,y)

# variables that are created outside any function, are called GLOBAL VARIABLES.
x = "awesome"
def myfunc():
    print("python is " + x)

myfunc() 

x = "awesome"
def myfunc():
    x = "fantastic"
    print("python is" + x)
myfunc()

print("python is" + x)

#DATA TYPES
# Python has following data types built in by default in these categories.

# TEXT TYPE  : str
str("hello")

# NUMERIC TYPES  : int,float,complex
int(42)
float(2.3)
complex(2+3)

# SEQUENCE TYPES  : list,tuple,range  
my_list = ["apple", "banana", "apple"]   # Uses square brackets []
my_tuple = ("apple", "banana", "apple")  # Uses parentheses ()
# range(start,stop, step (optional))

# MAPPING TYPES : dict
#dict {"key" : "value"}  
{"NAME" : "wajiha"}
# SET TYPES :  set,frozenset(unordered collection of unique items)
frozenset({1,2})
my_set = {"apple", "banana"}             # Uses curly braces {} (automatically removes duplicates)

# BOOLEAN TYPE  : bool
# true/false

# BINARY TYPES : bytes(immutable sequence of single bytes), bytearray(mutable sequence of single bytes), memoryview(accesses internal buffer memory without copying)
b"hello"
memoryview(b"hello")
bytearray(b"hello")

# NONE TYPE : NoneType(represents the absence of a value)
None

# three numeric data types in python i.e   int, float, complex
# int (has all number +ve or -ve)
# float ( decimal value)
# complex (adds a j as an imaginary part)
x = 3 + 5j
y = 5j
z = -5j
print(x)
print(y)
print(z)

# STRINGS AS ARRAYS

a = "hello world"
print(a[1])

# LOOPING IN STRINGS 
for x in "banana" :
  print(x)

  class vehicle:
    def __init__(self, item):
       self.item = item
       self.next = None