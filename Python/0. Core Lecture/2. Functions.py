# How to define a function in python.
#
#
#
# How to define a function in python:
#
#
#  def FunctionName():
#      print("This is a test function")
#
#  def FunctionName():
#      x = "Hello World!"
#      print=(x)
#
#
#  def FunctionName():
#      global x = "Hello World!"
#
def test():
    print("This is a test function")


def test2():
    x = "Hello World! Test 2"
    print(x)


print("Hello World!")

test()
test2()


def test3():
    global z
    z = "Awsome! Test 3"


test3()

print("This is " + z)