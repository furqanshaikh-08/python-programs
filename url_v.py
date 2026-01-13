import re
def url_v(url):
	pat=r"^(https?://)?(www\.)?([a-zA-Z0-9-])+\.([a-z]{2,})([/?].*)?$"
	if(re.match(pat,url)):
		print("Valid url")
	else:
		print("invalid url")

url_v("www.facebook.com")
url_v("http://www.google.com")
url_v("wwishiufs")