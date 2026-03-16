Python 3.14.1 (tags/v3.14.1:57e0d17, Dec  2 2025, 14:05:07) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> a={"name":"pooja","city":"vij"}
>>> print(a)
{'name': 'pooja', 'city': 'vij'}
>>> type(a)
<class 'dict'>
>>> a["name"]
'pooja'
>>> a.keys()
dict_keys(['name', 'city'])
>>> a.values()
dict_values(['pooja', 'vij'])
>>> a.update({"date":14},{"time:12"})
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    a.update({"date":14},{"time:12"})
TypeError: update expected at most 1 argument, got 2
>>> #when ever we need any update we need to update in single flower brackets only,we should not give in double flower brackets
>>> a.update({"date":14,"time":12})
>>> a
{'name': 'pooja', 'city': 'vij', 'date': 14, 'time': 12}
>>> 
>>> #set default
>>> a={"colour":"black","'vehicle":"car"}
>>> a.setdefault("year",2026)
2026
>>> a
{'colour': 'black', "'vehicle": 'car', 'year': 2026}
>>> a.setdefault(2026:"year")
SyntaxError: invalid syntax
>>> a.setdefault(2026,"year")
'year'
>>> 
>>> a
{'colour': 'black', "'vehicle": 'car', 'year': 2026, 2026: 'year'}
>>> #pop and popitem
>>> a={"user":"anji","mobileno":8080909000,"mailid":"anji@123"}
a.pop("mailid")
'anji@123'
a
{'user': 'anji', 'mobileno': 8080909000}
a.popitem()
('mobileno', 8080909000)
a
{'user': 'anji'}


#
a={"time":12,"hour":2,"sec":5}
a
{'time': 12, 'hour': 2, 'sec': 5}
a.copy()
{'time': 12, 'hour': 2, 'sec': 5}
a.get()
Traceback (most recent call last):
  File "<pyshell#32>", line 1, in <module>
    a.get()
TypeError: get expected at least 1 argument, got 0
#for get we need to enter the value in the braackets
a.get("time")
12
a.clear()
a
{}
b={}
b
{}
a={"name":"anji","city":"vij"}
len(a)
2
b={"name":"anji","city":"vij"}
b.index
Traceback (most recent call last):
  File "<pyshell#42>", line 1, in <module>
    b.index
AttributeError: 'dict' object has no attribute 'index'
b.count
Traceback (most recent call last):
  File "<pyshell#43>", line 1, in <module>
    b.count
AttributeError: 'dict' object has no attribute 'count'
#for dictionaries count and index will not be there
b={"name":"anji","city":"vij","name":"anji"}
print(b)
{'name': 'anji', 'city': 'vij'}
b={"name":"anji","city":"vij","name1":"anji"}
print(b)
{'name': 'anji', 'city': 'vij', 'name1': 'anji'}
#single key
a={"idnos":[10,20,30,40],"names":["anji","paul","jason"]}
a.keys
<built-in method keys of dict object at 0x000002C027CC3FC0>
a.keys()
dict_keys(['idnos', 'names'])
