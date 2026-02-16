import requests

url = input("Enter URL: ")
r = requests.get(url)

headers = [" X-Frame-Option", "Content-Security-Policy", "Strict-Transport-Security"]
for h in headers:
    if h in r.headers:
        print(h, " present")
    else:
        print(h, " Missing (Potential Risk)")