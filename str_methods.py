# str = "im learning python "
# print(str)
# print(dir(str)) # o/p BELOW VARIOUS STRING METHODS
'''['__add__', '__class__', '__contains__', '__delattr__', '__dir__', '__doc__', '__eq__', '__format__', 
     '__ge__', '__getattribute__', '__getitem__', '__getnewargs__', '__gt__', '__hash__', '__init__',
    '__init_subclass__', '__iter__', '__le__', '__len__', '__lt__', '__mod__', '__mul__', '__ne__',
    '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__rmod__', '__rmul__', '__setattr__', '
     __sizeof__', '__str__', '__subclasshook__', 'capitalize', 'casefold', 'center', 'count', 'encode',
    'endswith', 'expandtabs', 'find', 'format', 'format_map', 'index', 'isalnum', 'isalpha', 'isascii',
    'isdecimal', 'isdigit', 'isidentifier', 'islower', 'isnumeric', 'isprintable', 'isspace', 'istitle',
    'isupper', 'join', 'ljust', 'lower', 'lstrip', 'maketrans', 'partition', 'removeprefix', 'removesuffix', 'replace',
    'rfind', 'rindex', 'rjust', 'rpartition', 'rsplit', 'rstrip', 'split', 'splitlines', 'startswith', 'strip',
    'swapcase', 'title', 'translate', 'upper', 'zfill']'''

str = "im learning python "
# print(str)
# print(str.title())
# print(str.upper())                                   # o/p IM LEARNING PYTHON
# print(str.lower())                                   # o/p im learning python
# print(str.capitalize())                              #o/p Im learning python
# print(str.endswith("on"))                            # o/p True
# print(str.replace("python","java"))                  #  o/p  im learning java
# print(str.casefold())                                # o/p im learning python
# print(str.count("n"))                                # o/p '3' n repeats 3 times
# print(str.count("python"))                           # o/p 1
# print(str.center(20,"-"))
# print(str.find("python"))                            # 12  finding position of substr, like instr in SQL
# print(str.index("g"))                                # 10  str="im learning python " g pos is 10
# print(str.index("python"))                           # 12
# str1="12345"                                         # True   str1="12345"   print(str1.isalnum())
# str2="python"                                        # True   str2="python"  "print(str2.isalnum()) because alpha&numeric
# print(str2.isalnum())
# print(str2.isalpha())                                  # True
# print(str2.isalpha())                                  # True
# print(str2.isnumeric())                                # False
# print(str2.islower())                                  # True
# print(str2.isprintable())                              # True
# print(str2.isidentifier())                             # True
# print(str2.isdecimal()                                 # False
# x="123456789"
# # print(x.isdecimal())                                 # True   "only real numbers like 1234567890 are decimal",
# x="1234567890"
# print(x.isdecimal())                                   # True
# x1="1.1"
# print(x1.isdecimal())                                  # False   x1="1.1"  print(x1.isdecimal()) "because "1.1" is not real number"
# a="  im learning python "
# print(a)
# # print(a.strip())                                     # "'strip' removes the leading&trailing space from str"
#print(a.split())                                        # o/p ['im', 'learning', 'python'] DT IS "list",'split'                                                      # it will split the single str into multiple value, split is by default ",".
#a2="im learning python & it is very easy lan "
# print(a2.split(maxsplit=2))                            # o/p  ['im', 'learning', 'python & it is very easy lan ']

# z="im learning python & its easy language"
# print(z)
# print(z.endswith("language"))                             # True
# print(z.endswith("ge"))                                   # True
# print(z.startswith("i"))                                    # True
# print(z.startswith("m"))                                    # False
# print(len(z))                                               # o/p 38 " 'length' its input fun"
# print(str.title())                                          # False
# print(z.swapcase())                                         # "swapcase" converts low to higher & vice-versa

# z1="im learning python" ,"its easy language"
# z2=" ".join(z1)
# print(z2)                                                   # o/p im learning python its easy language
# name= "My name is Asif","My age is 30"
# name1=",".join(name)
# print(name1)                                                # o/p  My name is Asif,My age is 30

# num1=int(input("enter num1="))
# num2=int(input("enter num2="))
# num3=int(input("enter num3="))
# if num1>num2 and num1>num3:
#     print("num1")
# elif num2>num1 and num2>num3:
#     print("num2")
# else:
#     print("num3")

# light="black"
# if (light=="red"):
#     print("stop")
# elif (light=="green"):
#     print("go")
# elif (light=="yello"):
#     print("look")
# else:
#     print("light is broken")















