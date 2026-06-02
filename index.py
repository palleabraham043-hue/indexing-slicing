Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #indexing
>>> a="i am in class"
>>> a[8]+a[9]+a[10]+a[11]+a[12]
'class'
>>> a[5]+a[6]
'in'
>>> a[2]+a[3]
'am'
>>> #tasks on indexing
>>> a="vijayawada is a royal city"
>>> a[22]+a[23]+a[24]+a[25]
'city'
>>> a[16]+a[17]+a[18]+a[19]+a[20]
'royal'
>>> a[11]+a[12]
'is'
>>> b="vizag is a city of destiny"
>>> b[12]+b[13]+b[14]+b[15]
'ity '
>>> #negative
>>> a="i am in python"
>>> a[-12]+a[-11]+a[-10]
'am '
>>> a[-5]
'y'
>>> a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'ython'
>>> b="simple is better than complex"
>>> b[-7]+b[-6]+b[-5]+b[-4]
'comp'
>>> b[-19]+b[-18]+b[-17]+b[-16]+b[-15]+b[-14]
'better'
>>> #slicing
>>> #positive
>>> a="codegnan"
>>> a[0:3]
'cod'
>>> a[0:4]
'code'
>>> a[4:8]
'gnan'
>>> a[:4]
'code'
>>> a[4:]
'gnan'
b="work until you succed"
b=[0:10]
SyntaxError: invalid syntax
b[4:8]
' unt'
b[0:5]
'work '
b[16:22]
'ucced'
#negative
a="i am learning python"
a[-6:-10]
''
a[-6:-8]
''
