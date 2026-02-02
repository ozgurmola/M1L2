import random

chars="+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

lenght=int(input("şifrenin uzunluğu ne kadar olacak"))

my_pasword=""
for i in range(lenght):

    my_pasword += (random.choice(chars))

print(my_pasword)
