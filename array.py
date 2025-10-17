arr=[]
rows=int(input("Enter number of rows"))
col=int(input("Enter number of columns"))
for i in range(rows):
    for j in range(col):
        arr[i][j]=int(input("Enter a number"))
for i in range(rows):
    for j in range(col):
        print("The matrix elememnts",arr[i][j])

        