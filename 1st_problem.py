def grades(lst:list[int]) :
    c=0
    p=int(input("Passing Gradeni kiriting: "))
    for i in lst:
        if i>=p:
            c+=1
           

    
    return c

lst=[45,60,75,30,90]
natija=grades(lst)
print(natija)

# [10, 20, 30, 40, 50]
# [100, 90, 80, 70, 60]
# [49, 50, 51]

