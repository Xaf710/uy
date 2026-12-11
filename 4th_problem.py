def times(lst:list[str]) :
    c=2
    for index,qiymat in enumerate(lst[:-1]) :
        if qiymat!= lst[index+1]:
            c+=1
            c+=2
        else:
            c+=2
    return c

lst=["Red", "Blue", "Red", "Blue", "Red"] 
natija=times(lst)
print(natija)



# ["Green", "Green", "Green", "Green"]
# ["Red", "Green", "Blue", "Yellow"]
