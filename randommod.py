import random as rd
print(rd.random())
print(rd.uniform(1,3))
print(rd.randint(1,30))
print(rd.randrange(1,40,6))
ls=['apple','cherry','banana']
print(rd.sample(ls,k=1))
print(rd.choice(ls))
print(rd.choices(ls,k=2))
rd.shuffle(ls)
print(ls)