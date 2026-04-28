import requests


def get_video_info():
    url = "https://api.freeapi.app/api/v1/public/randomusers"
    querystring = {"page":"1","limit":"10"}
    headers = {"accept": "application/json"}
    response = requests.get(url, headers=headers, params=querystring)

    if response.status_code == 200:
        return response.json()["data"]["data"]
    else:
        raise Exception(f"API request failed with status code {response.status_code}")
    

def main():
    try:
        user_info = get_video_info()[0]["login"]["username"]
        print(user_info)
    except Exception as e:
        print(f"An error occurred: {e}")

    

if __name__ == "__main__":    
    main()