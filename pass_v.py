import re
def pass_val(password):
	pat=r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[%$#@!&*])([a-zA-Z\d$#%&*@#_-]{8,})$"
	if(re.match(pat,password)):
		print("Valid password")
	else:
		print("Invalid password")

pass_val("@Killer783")
pass_val("hueeo33d")