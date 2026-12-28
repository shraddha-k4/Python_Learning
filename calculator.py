#create calculator
print("***CALCULTAOR***")


num1 = float(input("Enter First number :"))
num2 = float(input("Enter Second  number:"))

print("No.1=",num1)
print("No.2=",num2)
while True:
            print("1.Addition")
            print("2.Subtraction")
            print("3.Multiplication")
            print("4.Division")
            print("5.Exponential")
            print("6.Modules")
            print("7.Floor Division")
            print("8.Exit")
            choice =int(input("Enter your choice:"))

            match choice :
                case 1:
                    ans = num1 +num2
                    print("Addition of two no.:",ans)
                case 2:
                    ans = num1 -num2
                    print("Subtraction of two no.:",ans)
                case 3:
                        ans = num1 *num2
                        print("Multiplication of two no.:",ans)
                case 4:
                        ans = num1 /num2
                        print("Division of two no.:",ans)
                case 5:
                        ans = num1**num2
                        print("Exponential of two no.:",ans)
                case 6:
                            ans = num1%num2
                            print("Modules of two no.:",ans)
                case 7:
                            ans = num1//num2
                            print("Floor Division of two no.:",ans)
                case 8: 
                        print("Exiting program")
                        break
                case _: print("Enter no is invalid")
                


