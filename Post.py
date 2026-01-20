import requests
from requests.auth import HTTPBasicAuth

# payload={'username':'test','password':'test1234'}

# response=requests.post('https://httpbin.org/post',data=payload)
#
# try:
#     print(response.text)
#     print(response.status_code)
#     print(response.headers)
#     print(response.json())
#     print("Sends form data to the server.\n data=payload sends the data in the request body.\nThe server echoes back the data for testing.")

# except Exception as e:
#     print(e)


try:
    response = requests.get('https://api.github.com/user', auth=HTTPBasicAuth('akshk', 'testing06'))
    print(response.status_code)
    print(response.json())
    print(response.headers)
    print(response.text)
    print("--------------------------------")
    print(response.json().keys())
    print("--------------------------------")
    print(response.url)
    print(response.text)
    print("--------------------------------")
    print(response.status_code)
    print("--------------------------------")
    print(response.request)
    print("--------------------------------")
    print(response.reason)
    print("--------------------------------")
    print(response.raise_for_status)
    print("--------------------------------")
    print(response.ok)
    print("--------------------------------")
    print(response.links)
    # print(response.url)
    print(response.status_code)
    print(response.headers['content-type'])
    print(response.encoding)
    print(response.elapsed)
    print(response.close())
    print(response.content)
    print(response.cookies)
    print(response.history)
    print(response.is_permanent_redirect)
    print(response.is_redirect)
    print(response.iter_content)

    print("Sends a GET request to the specified URL with HTTP Basic Authentication.\nThe server responds with user information if the credentials are valid.")
except Exception as e:
    print(e)