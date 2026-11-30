def changecase(func):
    def myinner():
       return func().upper()
    return myinner

@changecase
def myfunction():
    return "HELLO WORLD"
@changecase
def otherfunct():
    return "bye bye"

print(myfunction())
print(otherfunct())

