# string formatting
from pyscript import display, document


students_name = 'Lucas Achilles Flores'
age = 14  # str
height = 175.2 # int
Countries_Iwanttovisit = 'japan, Italy, Ice land' # float
Student_type = False # str
what_ilove = {              #dict
'color': 'Red',
'car brand': 'BMW',
'Shoe size': '10',
'Best friend': 'lebron', }

favorite_frutis ={'mango','banana','apple','watermelon','strawberry'}   # set

sevendays_ofweek =('monday', 'tuesday','Wednesday','Thursday','friday','saturday','Sunday') # tuple

display(F"Hello! My name is <i>{students_name}</i>. I am {age} years old. My height is {height} cm. I want to visit {Countries_Iwanttovisit}. I am {Student_type}. I like the color {what_ilove['color']}. My favorite car is {what_ilove['car brand']}. My shoe size is {what_ilove['Shoe size']}. My best friend is {what_ilove['Best friend']}.", target='result')




