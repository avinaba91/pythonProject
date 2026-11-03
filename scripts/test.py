from collections import Counter

# cost = [1,2,3,4, 5, 6]
# for i in range(len(cost)-1,-1, -1):
#     print(cost[i])

# for i in range(2, len(cost)):
#     print(cost[i])


s = "hello"
print(s[-2:])



grid = []

grid = [[ 0 for _ in range(3) ] for _ in range(3)]

print(grid)



with open("/Users/a-avinaba91/git/pythonProject/scripts/mru.py", 'r') as f:
    for line in f:
        print(line.strip())
    f.close()

with open("a.txt", 'w') as f:
    f.write("hello")
    f.close()

arr = [1,2,2,3,5,6,8,2,2]

count = Counter(arr)

print(count)


print(sorted(list(set(arr))))