import re
text="i am furqan i got 23 and 43 my gmail is Furqan@gmail.com"

srh=re.search(r'\d+',text)
if(srh):
	print("search():",srh.group())

fnd=re.findall(r'\d+',text)
print("findall",fnd)

mt=re.match(r'i',text)
if(mt):
	print("match:",mt.group())

sb=re.sub(r'\d+',"$$",text)
print("sub",sb)

sp=re.split(r'\s+',text)
print("split",sp)

pat=re.compile(r'[a-zA-Z0-9-+_]+@[a-zA-Z]+\.[a-z]{2,}')
cm=pat.search(text)
if(cm):
	print("compile:",cm)

fm=re.fullmatch(r'.*',text)
if(fm):
	print(fm)