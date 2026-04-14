def square(n):
    iteration=0
    for i in range(0,n):
        for j in  range(0,n):
            print("*", end =" ")
            iteration+=1
            print("")
            print("when 'n' is ",n,"iterations:",iteration) 

square(5)   
square(4)
square(3)                

print("\nWith every n the time taken = n^2")
print("O(n^2)")