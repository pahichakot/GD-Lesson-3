school = ["Eisenhower","Hamilton", 5, "BRMS","BRHS"]

print(school[0])
print(school[-1])

print(len(school))
school.append("Hillside")
print(school)

school.insert(3, "Milltown")
print(school)

school.pop(2)
print(school)

#Create 2D list
print("2D List")
matrix = [[1,2,3], [4,5,6], [7,8,9]]
print(matrix[1][1])
print(matrix[2][0])

#Number of rows
print(len(matrix))

#Number of columns
print(len(matrix[0]))

print(matrix)

for i in range(3): #Row
    for j in range(3): #Column
        print(matrix[i][j], end = " ")

    print("\n")

#Get input from user
row = int(input("How many rows do you want : "))
col = int(input("How many columns do you want : "))

matrix1 = []

for i in range(row):
    temp = []
    for j in range(col):
        x = int(input("What values would you like to have : "))
        temp.append(x)
    
    matrix1.append(temp)

for i in range(row):
    for j in range(col):
        print(matrix1[i][j], end = " ")
    
    print("\n")