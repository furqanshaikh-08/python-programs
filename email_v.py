import re
def email_val(email):
	pat=r"^[a-zA-Z0-9._]+@[a-zA-Z]+\.[a-z]{2,}"
	if(re.match(pat,email)):
		print("email valid")
	else:
		print("Invlaid email")

email_val("Hello@gmail.in")
email_val("ewjje532")