class raiseerror(Exception):
    pass

def fun(inputs):
    if inputs == 0:
        raise raiseerror("summa error")

try:
    fun(0)
except raiseerror as re:
    print("Error:",re)