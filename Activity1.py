string=input("Pls Enter Your Own Word: ")
char=input("Pls Enter Your Own Character: ")
i=0
count=0
while(i<len(string)):

    if (string[i]==char):
        count=count+1
    i=i+1

print("The Total Number of Times",char,"has Ocurred=",count)