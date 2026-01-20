import requests
from requests.auth import HTTPDigestAuth

url='https://httpbin.org/digest-auth/auth/user/pass'
response=requests.get(url,auth=HTTPDigestAuth('user', 'pass'))
print(response.status_code)
print(response.text)
print(response.json())
print(response.ok)