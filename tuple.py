Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #tuple
>>> ():immutable
SyntaxError: only single target (not tuple) can be annotated
>>> a=(1,1,1,"string","1+2j",True,False)
>>> type(a)
<class 'tuple'>
>>> len(a)
7
>>> a.count(True)
4
>>> a.index("python")
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    a.index("python")
ValueError: tuple.index(x): x not in tuple
>>> a.index("string")
3
