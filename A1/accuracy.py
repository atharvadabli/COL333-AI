correct = open("./data/output.txt", "r").read()
single_update = open("./data/pred.txt", "r").read()

# double_update = open(".txt", "r").read()


# print(single_update)
# print(single_update == double_update)


i=0
j=0
n = len(correct)

c =0
inc = 0

initialC = 0
initialInc =0

for k in range(n):
    if(correct[i] == single_update[i]):
        c += 1
    else:
        inc+=1
    i+=1



acc = (c/(c+inc))*100
print("single update char match : ", acc)


