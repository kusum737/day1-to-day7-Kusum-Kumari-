try:
    num=int(input("enter the number: "))
    print(100/num)
except ZeroDivisionError:
    print("can not divide by 0")
except ValueError:
    print("type only number")