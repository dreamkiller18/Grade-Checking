totalmarks = 0
for i in range(1,6): #for loop to get marks of 5 subjects
    marks = int(input("Enter your marks in subject(out of 100)"+ str(i)+ ":"))
    totalmarks = totalmarks + marks
avgmarks = totalmarks / 5
if avgmarks >90 : 
    print("You got A grade!!")
elif avgmarks >=75 and  avgmarks <90 :
    print("You got B grade!!")
elif avgmarks >=50 and avgmarks <75 :
    print("You got C grade!!")
else :
    print("You got F grade!!")


print("Total marks achieved : " , totalmarks) #to print total marks
print("Average marks achieved : " ,avgmarks ) #to print the average marks 
