def uch_max(lst:list[tuple]) :
    new=[]
    d=[]
    b=()
    for tpl in lst:
        d=list(tpl)
        b=sorted(d,reverse=True)[:3]
        b=tuple(b)
        new.append(b)
    return new

data = [(10, 20, 30, 11), (5, 15), (40,), (7, 8, 50, 3)]
natija=uch_max(data)
print(natija)



# [(5,), (12, 3), (0, -1)]
# [(4, 4, 4, 4), (2, 2, 2), (10, 10, 10, 10)]
# [(-10, -5, -20, -1), (-3, -2, -1), (-50, -100)]

