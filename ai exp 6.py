bird = ["Parrot","Sparrow","Pigeon","Kingfisher","Egale"]
def Bird(x):
    return x in bird
def CanFly(x):
    if Bird(x):
        return True
    else:
        return False


animal = input("Enter the name of the bird: " )
print("Is" ,animal,"a Bird?")
print(Bird(animal))
print("Can", animal ,"Fly?")
print(CanFly(animal))
