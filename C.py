weight = input("Weight? ")
category = input("(L)bs or (K)gs? ")
if category.upper() == "L" :
    weight_other = int(weight) * 0.45
    print (f" You are {weight_other} kgs")
elif category.upper() == "K" :
    weight_other = int(weight) / 0.45
    print (f"You arre {weight_other} pounds ")
