def fizzbuzz():
    for i in range(1,31):
        if i%3==0 and i%5==0:
            print("fizz buzz", end="")
        elif i%5==0:
            print("buzz ",end="")
        elif i%3==0:
            print("fizz ",end="")
        else:
            print(i,end=" ")


fizzbuzz()