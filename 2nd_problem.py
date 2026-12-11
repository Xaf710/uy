def gram(lst:list[str]) :
    new=[]
    for i in lst:
        if i.endswith("gram") :
            new.append(i)
    return(new)

lst=["telegram", "Instagram", "hello", "program", "diagram", "world"]
natija=gram(lst)
print(natija)



# ["photo", "diagram", "Instagram"]
# ["code", "test", "function"]
