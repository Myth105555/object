class employ:
    def __init__(self):
        print('employ created')
    def _del_(self):
        print("destrucutor called")
def create_object():
    print('making object')
    object=employ()
    print("function end")
    return object
print("calling create object")
obj=create_object
print("program end")
