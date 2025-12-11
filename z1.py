import requests
import json
N = 5
try:
    response = requests.get('https://jsonplaceholder.typicode.com/posts')
    if response.status_code == 200:
        posts = response.json()
        
        for i, post in enumerate(posts[:N], 1):
            print(i)
            print("заголовок: ",post['title'])
            print("тело: ",post['body'],"\n")
    else:
        print('Ошибка запроса')
        
except:
    print(f"ошибка")