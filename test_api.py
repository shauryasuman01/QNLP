import requests

url = 'http://127.0.0.1:8000/analyze'
files = {'file': open('d:/QNLP/data/cloud_computing_feedback_detailed.csv', 'rb')}

try:
    response = requests.post(url, files=files)
    print("Status Code:", response.status_code)
    print("Response JSON keys:", response.json().keys())
    if "data" in response.json():
         print("First record sentiment:", response.json()['data'][0]['sentiment'])
         print("First record text (truncated):", response.json()['data'][0]['text'])
except Exception as e:
    print("Error:", e)
