import requests

url = "http://10.3.10.104:3000"

def create_token():

    response = requests.post(f"{url}/api/token",headers={"accept":"application/json"},timeout=2)

    print ("Status:",response.status_code)
    print ("Result:", response.json())
    return response.json()["token"]

def verify(token):
    
    response = requests.post(f"{url}/api/verify", headers={"Authorization": f"Bearer {token}"},timeout=2)

    print ("Status:",response.status_code)
    print ("Result:", response.json())
    return response.json()["secret"]


def flag(token,secret):
    
    response = requests.post(f"{url}/api/flag",headers={"Authorization": f"Bearer {token}"}, json = {"secret" : secret }, timeout=2)

    print ("Status:",response.status_code)
    print ("Result:", response.json())


if __name__== "__main__":  
    try:
      token = create_token()
      secret = verify(token)
      flag(token,secret)
      
    except Exception as e:
        print(type(e).__name__, e)

