import requests as re
import json

def post():

    url = ''
    payload = [{}]
    headers = {
        'accept': '*/*',
        'accept-encoding': 'gzip, deflate',
        'accept-language': 'en-US;q=0.9,en;q=0.8',
        'content-length': '',
        'content-type': 'application/json',
        'cookie': '',
        'origin': '',
        'referer': '', 
        }


    response = re.post(url, data=json.dumps(payload), headers=headers)
    print(response.status_code) 
    print(json.loads(response.text) )

if __name__ == "__main__":
    post()