import requests

r = requests.get('https://api.github.com/users/patelasi')

print(r.text)

with open("codewith harry.text",'w') as f:
    f.write(r.text)