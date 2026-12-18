def tailsum(n , acc = 0):
    if n == 0 :
        return acc
    return tailsum(n - 1 , acc + n)

input("Tail Recursion the last action is the Recursive call with an accumalator ,,, press ENTER ")
print("Calling the Method : " , tailsum(4) , " = 4 + 3 + 2 + 1")
print("Calling the Method : " , tailsum(5) , " = 5 + 4 + 3 + 2 + 1")

n = input("Enter a number to Find its TailSum : ")
guess = input("What is the Tail sum of (" +  str(n) +")")
print("The Tailsum is : " , tailsum(n))