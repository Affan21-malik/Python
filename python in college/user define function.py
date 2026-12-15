#A. Function without argument
def my_function():
    print("Hello I am here")
    my_function()

my_function()      

#B.Function with arguments / parameters:By using function argument we can input the data to a functions.

def my_function(coursename):           #function declaration with argument
 print (coursename + " BTech")
my_function ("Civil")                   # function calling with value as argument
my_function ("Electronics")
my_function ("Mechanical")

#C. Function with Arbitrary Arguments, *args [Feature in python, when we did not have confirmation about the parameter, how many arguments will be passes

def my_function(*data):     # function declaration with arbitary arguments

 print ("The details is " + data[1])
my_function ("Email", "Contact_no", "Address")        # function calling


#D. Passing a List as an Argument: We can send any data types of argument to a function like list, dictionary etc inside the function.
def my_function(course):   # Function declaration with argument passing as a list
    for x in course:
        print(x)

# List declaration
list_course = ["BTech", "MCA", "BCA"]

# Function calling
my_function(list_course)
 
# Return Statement: A return statement is written to exit the function and return the calculated value

def my_function(x):
    return 5 * x  # Use of return statement

print(my_function(3))

#Pass Statement: We cannot put function definition empty. It will avoid the error.

def myfunction():
 pass

#Anonymous Functions in Python: using lambda function

cube_v2 = lambda x : x*x*x
print (cube_v2(7))