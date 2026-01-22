def dot_product(x,y):
    dot = []
    for i in range(len(x)):
        dot.append(x[i]*y[i])
    return(dot)

a = int(input("Enter rows for M1: "))
b = int(input("Enter columns for M1: "))
c = int(input("Enter rows for M2: "))
d = int(input("Enter columns for M2: "))
arr1 = []
arr2 = []

for i in range(a):
    for j in range(b):
        arr1.append(int(input("Enter elements of M1: ")))

for i in range(c):
    for j in range(d):
        arr2.append(int(input("Enter elements M2: ")))

#dp = dot_product(arr1,arr2)
#print(dp)

def mat_product(s,t):
    res = [[0 for _ in range(len(t[0]))] for _ in range(len(s))]
    for i in range(len(s)):
        for j in range(len(t[0])):
            for k in range(len(t)):
                res[i][j] += s[i][k] * t[k][j]
    return res

ar1=[[1,2],[3,4]]
ar2=[[1,2],[3,4]]

mm = mat_product(ar1,ar2)
print(mm)




