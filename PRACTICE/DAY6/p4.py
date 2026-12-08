matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

n = len(matrix)
def RotatrMatrix( matrix , n , r):
    count = 0
    while count < r:
        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        
        for row in matrix:
            row.reverse()
        count +=1

RotatrMatrix( matrix , n , 4)

for row in matrix:
    print(row)       
