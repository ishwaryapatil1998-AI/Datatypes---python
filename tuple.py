Python 3.13.0 (tags/v3.13.0:60403a5, Oct  7 2024, 09:38:07) [MSC v.1941 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> 
... t = ('ishu', 'harsha', 'ishu', 'harsha')
... 
... type(t)
... <class 'tuple'>
... 
... t.count('harsha')
... 2
... 
... t.count('ishu')
... 2
... 
... t.index('ishu')
... 0
... 
... t
... ('ishu', 'harsha', 'ishu', 'harsha')
... 
... t = list(t)
... 
... t
... ['ishu', 'harsha', 'ishu', 'harsha']
... 
... t.append('nikithain')
... 
... t
... ['ishu', 'harsha', 'ishu', 'harsha', 'nikithain']
... 
... t = tuple(t)
... 
... t
... ('ishu', 'harsha', 'ishu', 'harsha', 'nikithain')
... 
... t1 = (20, 70, 30)
... 
... t
... ('ishu', 'harsha', 'ishu', 'harsha', 'nikithain')

t1
(20, 70, 30)

t = t + t1

t
('ishu', 'harsha', 'ishu', 'harsha', 'nikithain', 20, 70, 30)



