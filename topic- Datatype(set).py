Python 3.13.0 (tags/v3.13.0:60403a5, Oct  7 2024, 09:38:07) [MSC v.1941 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> 
>>> bike = {'pulsar', 'radeon', 'xpulse', 'xtreme', 'rc390'}
>>> 
>>> bike
{'xpulse', 'xtreme', 'pulsar', 'rc390', 'radeon'}
>>> 
>>> num = {20,10,40,25,55,15}
>>> 
>>> num
{20, 55, 40, 25, 10, 15}
>>> bike
{'xpulse', 'xtreme', 'pulsar', 'rc390', 'radeon'}
>>> 
>>> {'xpulse', 'xtreme', 'pulsar', 'rc390', 'radeon'}
{'xpulse', 'xtreme', 'pulsar', 'rc390', 'radeon'}
>>> bike
{'xpulse', 'xtreme', 'pulsar', 'rc390', 'radeon'}
>>> 
>>> a= {5,2,1,3,4}
>>> 
>>> a
{1, 2, 3, 4, 5}
>>> 
>>> b = {8,7,6,5,4}
>>> b
{4, 5, 6, 7, 8}
>>> 
>>> a
{1, 2, 3, 4, 5}
>>> b
{4, 5, 6, 7, 8}
>>> 
>>> a.add(4)
>>> a
{1, 2, 3, 4, 5}
>>> 
>>> a.difference(b)
{1, 2, 3}

b.difference(a)
{8, 6, 7}

a.difference_update(b)
a
{1, 2, 3}
b.difference_update (a)
b
{4, 5, 6, 7, 8}

b.difference_update(a)
b
{4, 5, 6, 7, 8}

a
{1, 2, 3}
b
{4, 5, 6, 7, 8}

a.add(4)
a.add(5)

a
{1, 2, 3, 4, 5}

b
{4, 5, 6, 7, 8}

a.intersection(b)
{4, 5}

a.intersection(a)
{1, 2, 3, 4, 5}
b.intersection(a)
{4, 5}

a.isdisjoint(b)
False

a.issubset(b)
False

a.issuperset(b)
False
False
False

a
{1, 2, 3, 4, 5}

a.pop()
1
a.pop()
2
a.pop()
3

a
{4, 5}
b
{4, 5, 6, 7, 8}

a.issubset(b)
True
a.issuperset(b)
False
b.issuperset(a)
True
a.intersection(b)
{4, 5}
b.intersection(b)
{4, 5, 6, 7, 8}
b.intersection(a)
{4, 5}
a.union(b)
{4, 5, 6, 7, 8}
b.union(a)
{4, 5, 6, 7, 8}

a
{4, 5}
b
{4, 5, 6, 7, 8}

a.add(3)
a.add(2)
a.add(1)

a
{1, 2, 3, 4, 5}
b
{4, 5, 6, 7, 8}

a.update(b)

a
{1, 2, 3, 4, 5, 6, 7, 8}
b
{4, 5, 6, 7, 8}

a
{1, 2, 3, 4, 5, 6, 7, 8}
b
{4, 5, 6, 7, 8}

a= {1,2,3,4,5)
SyntaxError: closing parenthesis ')' does not match opening parenthesis '{'
a= {1,2,3,4,5}
b= {4,5,6,7,8}

a.symmetric_difference(b)
{1, 2, 3, 6, 7, 8}
