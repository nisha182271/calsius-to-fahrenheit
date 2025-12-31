# there are few lines of code that convert the temperature from degree celcius to fehrenhite 
#function to convert celsius to fehrenheit  without using return

# A different type of coding in which i taking input from user in my defined function
def cel_to_feh(cel):
    feh = (cel*9/5)+32
    print(feh)
tem2 = cel_to_feh(int(input("enter the value of tem")))
print(tem2)