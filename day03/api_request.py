import  requests
response = requests.get("https://api.github.com")
print(response,response.status_code)
print(response.json())

jsonresponse = response.json()
print("this is json of current_user_key", jsonresponse["current_user_url"])

print("this is json of current_user_value", jsonresponse["current_user_url"])





