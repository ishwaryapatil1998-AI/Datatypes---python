Python 3.13.0 (tags/v3.13.0:60403a5, Oct  7 2024, 09:38:07) [MSC v.1941 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> bike = {'brand': 'tvs motor' , 'model' : 'rtx300' , 'biketype' : 'apache' , 'price': 280000}
>>> 
>>> type(bike)
<class 'dict'>
>>> 
>>> bike
{'brand': 'tvs motor', 'model': 'rtx300', 'biketype': 'apache', 'price': 280000}
>>> 
>>> bike = bike = {'brand': 'tvs motor' , 'model' : 'rtx300' , 'biketype' : 'apache' , 'price': 280000 , 'model' : 'raider'}
>>> 
>>> bike
{'brand': 'tvs motor', 'model': 'raider', 'biketype': 'apache', 'price': 280000}
>>> 
>>> bike1 = {'brand' : 'apache' , 'model' : 'apache'}
>>> bike[0]
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    bike[0]
KeyError: 0
>>> 
>>> bike['brand']
'tvs motor'
>>> 
>>> bike['model']
'raider'
>>> 
>>> bike1['brand']
'apache'
>>> bike1['model']
'apache'
>>> 
>>> bike1['model'] = 'rtr160'
>>> 
>>> bike1
{'brand': 'apache', 'model': 'rtr160'}

car
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    car
NameError: name 'car' is not defined. Did you mean: 'chr'?
bike
{'brand': 'tvs motor', 'model': 'raider', 'biketype': 'apache', 'price': 280000}

bike.keys()
dict_keys(['brand', 'model', 'biketype', 'price'])

bike.values()
dict_values(['tvs motor', 'raider', 'apache', 280000])

bike.items()
dict_items([('brand', 'tvs motor'), ('model', 'raider'), ('biketype', 'apache'), ('price', 280000)])

bike.get('model')
'raider'

bike['model']
'raider'

bike.pop('price')
280000

bike.pop('biketype')
'apache'

bike
{'brand': 'tvs motor', 'model': 'raider'}

bike .popitem()
('model', 'raider')

a
Traceback (most recent call last):
  File "<pyshell#45>", line 1, in <module>
    a
NameError: name 'a' is not defined
