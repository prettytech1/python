#Varible 
name = "zinat"
age = 6 
print (age)

name = "tata"
age = 3

print(name)

#Casting
#If you want to specify the data type of a variable, this can be done with casting." 
x = int (5)
s = str (4)
h = float (3)
print (x)
print(s)

#Get the Type
student = "amaka"
teachers = 80
print(type(student))
print(type(teachers))

#Mutiply varibales 
#Python allows you to assign values to multiple variables in one line:
people , many , great  = "grace " , "peter" , 'hello '
print(people)
print(great)

#One Value to Multiple Variables
#And you can assign the same value to multiple variables in one line:
y = f = g = 5
print(y) 
print(g)
print(f)

#Unpack a Collection
#If you have a collection of values in a list, tuple etc. Python allows you to extract the values into variables. This is called unpacking.
friends = ["mimi","pretty","tata"]
x ,y ,z , = friends

print(z)
print(y)
print(x)

#Python - Output Variables
#The Python print ()is used to out put varibles 
x = "python is awosome"
print(x)


x = "python"
y = "is"
z = "good"
print(x , y , z)

w = "hello"
h = "world"
print(w,h)

#Assigmnt 
z = "14"
k = "3"
q = z + k
print(q)
print(k)
print(z,k,q)

#Global Varible
#Variables that are created outside of a function (as in all of the examples in the previous pages) are known as global variables.
#Global variables can be used by everyone, both inside of functions and outside.

hello = "say hello little one"
def SayHi():
    print("mike" + hello)
SayHi()


#Create a variable outside of a function, and use it inside the function
collage = "basic collage"

def nameBestSchool():
    print("the best school in kano now is " + collage)

nameBestSchool()

#If you create a variable with the same name inside a function, this variable will be local, and can only be used inside the function. 
# The global variable with the same name will remain as it was, global and with the original value.
#function 
def sayhello():
    collage = "Self Taught is Werid"
    print(collage)
sayhello()


#Normally, when you create a variable inside a function, that variable is local, and can only be used inside that function.
#To create a global variable inside a function, you can use the global keyword.
#Global Keywords varibles

def main():
    global people
    people = "i am the main charater"
main()
print(people)

#Also, use the global keyword if you want to change a global variable inside a function.

def change():
    global collage
    collage = "i will be great"

change()
print(collage)

#Assignment 
xee = 'awesome'
def myfunc():
  xee = 'fantastic'
  print("python ia " + xee)
myfunc()
print('Python is ' + xee)

#Data Type 

num = 3
float = 5.0

#List
#List is a data type used to strore mutilple items in a varible 
#List items are ordered, changeable, and allow duplicate values.
#When we say that lists are ordered, it means that the items have a defined order, and that order will not change.
#If you add new items to a list, the new items will be placed at the end of the list.



fav_name = ['amira','zee','halima','mira','hadiza']
print(fav_name)
print(fav_name[:2]) #print from index 2 to end
print(fav_name[-1]) #nagative 1 print the last number 
print(fav_name[0:3]) # this print from zero to 2 without number 3
print(fav_name[:])# this print all


#List Function
fav_name.sort () # this sort the lsit Alphabetically 
print(fav_name)
fav_name.sort(reverse =True) #this reveser the list in desending other 
print(fav_name)
fav_name.reverse() #this reverse , not in a sorting reverse
print(fav_name)

cars = ['Suv' , 'ranger ','honda','Bmw']
print(cars)
cars.append(fav_name) #add two list together
print(cars)
print(cars.index('Suv'))# find the oposition of the list 
fav_name.append("pretty") #add the pretty to the list
print(fav_name)

fav_name[1] = "tata" # change the list 
print(fav_name)
fav_name.extend(cars)
print(fav_name)
print(cars)
print(fav_name)

country = ['newyork','london','maryland','uk','pampak','austra','canada']
print(country)
country.remove('newyork') #remove newyork from the list
print(country)
country.pop() #remove the last element in a list
print(country)
country.pop(1)#remove the element number 2
print(country)
country.clear( ) #to clear a list
del country # to delete the whole liste 

#copying a lsit 
place = ['maita','apapa','jahi']
print(place)
city = place [:]
city = place.copy()
city = list(place)
print(place)

#tuple 
#Tuples are used to store multiple items in a single variable.
#A tuple is a collection which is ordered and unchangeable. we cannot change, add or remove items after the tuple has been created.
#Tuples are written with round brackets , tuple allow duplicated value .

Fruits = ("banana " , "orange " , "mango", "banana")
print(Fruits[0])
print(Fruits)
print(len(Fruits)) #Tuple Length

#Create Tuple With One Item
#To create a tuple with only one item, you have to add a comma after the item, otherwise Python will not recognize it as a tuple.
religion = ("Muslim",) # this is a tuple 
religion = ("Muslim") # not a tuple 
print(religion)
print(type(religion))


#Tuple items can be of any data type
tuple1 = (True , 3 , "mine") # A tuple with strings, integers and boolean values:

print(type(tuple1))

#The tuple() Constructor
#note the double round-brackets
subject = tuple (('maths ' , 'english ' , 'hausa ' ,))
print(type(subject))

peaople = list(("man", "woman" , "sis" , "bouy"))
print(type(peaople))
#Access Tuple Items
print(peaople)
print(peaople[2])


#Sets are used to store multiple items in a single variable.
#A set is a collection which is unordered, unchangeable*, and unindexed.
#Set items are unordered, unchangeable, and do not allow duplicate values.
#True and 1 is considered the same value:
#False and 0 is considered the same value:
#Set items can be of any data type:

phone_models = {"nokia " ,"iphone" ,"samsung", "blackberry", "nokia " ," GSM"}
print(phone_models)
print(len(phone_models))#Get the number of items in a set

mix = {True , 34 , "hello world"} #set can have mix data type 
print(mix)


#Access Items

new_set = { "mimi" , "sam", "helen"} 
for x in new_set :     #Loop through the set, and print the values:
    print(x)

#Check if "mimi" is present in the set:
print("mimi" in new_set)  

# Once a set is created, you cannot change its items, but you can add new items.
#To add one item to a set use the add() method.

new_set.add("pretty")
print(new_set)

#Remove Item
#Remove "mimi" by using the remove() method:


new_set.remove("mimi")
print(new_set)


#Remove "pretty" by using the discard() method:
new_set.discard("pretty")
print(new_set)

#add 
new_set.add("tata" )
print(new_set)

#Loop Items
for x in new_set:
    print(x)


#Join Sets , There are several ways to join two or more sets in Python.

#The union() and update() methods joins all items from both sets.
# The union() method returns a new set with all items from both sets.

set_1 ={ 1, 2, 4, 5}
set_2 = {'reading', "movie","game "}

set_3 = set_1.union(set_2)
print(set_3)
 

#You can use the | operator instead of the union() method, and you will get the same result.

use_num = {4,5,6,7,9,9}
use_str = {"a","b","c","d"}

add = use_num|use_str
print(add)

#Join multiple sets with the union() method:

myset = set_1.union(set_2,use_num,use_str)
print(myset)

add_all = use_str | use_num | set_1 | set_2
print(add_all)

#Join a set with a tuple:
bee = {"a" , "b", "c", "d"}
list = ["on", "it", "do"]
cee = (0 , 1 , 2 , 3, 4)

z = bee.union(cee,list)
print(z)

w = bee.union(list)
print(w)

#Update
#The update() method inserts all items from one set into another.
#The update() changes the original set, and does not return a new set.


#The update() method inserts the items in set2 into set1:
set1 = {"him","her","them"}
set2 = {"me","you","us"}

set1.update(set2)
print(set1)

#Intersection Keep ONLY the duplicates
#The intersection() method will return a new set, that only contains the items that are present in both sets.

favPlace = {"berlin","kano","jos"}
favCity = { "newyor","berlin","kano","jigawa"}

town = favPlace.intersection(favCity)
print(town)

#Function 
def sayhello(nam , age ):
    print("hello my name is " + name  + "i am " +  str (age) + "years old ")

sayhello("Zee" , 50 )