car.index('creta')
0

car[2]
'beetle'

car[3]
'ciaz'

car.insert(2, 'mobilo')

car
['creta', 'swift', 'mobilo', 'beetle', 'ciaz', 'civic', 'taigun']

car[2] = 'ishu'

car
['creta', 'swift', 'ishu', 'beetle', 'ciaz', 'civic', 'taigun']

car.pop()
'taigun'

car
['creta', 'swift', 'ishu', 'beetle', 'ciaz', 'civic']

car.pop(3)
'beetle'

car
['creta', 'swift', 'ishu', 'ciaz', 'civic']

car.remove('ciaz')

car
['creta', 'swift', 'ishu', 'civic']

car.reverse()

car
['civic', 'ishu', 'swift', 'creta']

car.sort()

car
['civic', 'creta', 'ishu', 'swift']

car
['civic', 'creta', 'ishu', 'swift']

car_dup = car

car
['civic', 'creta', 'ishu', 'swift']

car_dup
['civic', 'creta', 'ishu', 'swift']

car_dup[1]
'creta'

car_dup[0] = 'santafe'

car
['santafe', 'creta', 'ishu', 'swift']

dup = car.copy()

car
['santafe', 'creta', 'ishu', 'swift']

dup[1] = 'vdi'

dup
['santafe', 'vdi', 'ishu', 'swift']

car
['santafe', 'creta', 'ishu', 'swift']
```

The only change made was replacing every occurrence of **`veera`** with **`ishu`**.
