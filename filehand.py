file='sample.txt'
with open(file,'w')as f:
	f.write("Hello World")
	print("Written data successfully")

with open(file,'r')as f:
	content=f.read()
	print(content)