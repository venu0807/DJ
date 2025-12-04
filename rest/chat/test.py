# output in prompt by type ...........py test.py

import requests  # python app communicate with django app
BASE_URL = 'http://127.0.0.1:8000/'
ENDPOINT = 'jsonc'
resp = requests.delete(BASE_URL+ENDPOINT) 
data = resp.json()
#print('#'*50)
#print('Name :' , data['name'])
#print('Age :' , data['age'])  
#print('City :' , data['city'])  
print(data)                     


# ......Retrive................... And Serializer


import requests  # python app communicate with django app
BASE_URL = 'http://127.0.0.1:8000/'
ENDPOINT =  'serialize/'                                                                               #'retrive/'

def get_resource(id):
    resp = requests.get(BASE_URL+ENDPOINT+id+'/')
    print(resp.status_code)      # status_code is imp
    print(resp.json())

id = input('Enter ID :')
get_resource(id)


import requests  # python app communicate with django app
BASE_URL = 'http://127.0.0.1:8000/'
ENDPOINT =  'list/'                                                                                     #'all/'

def get_all():
    resp = requests.get(BASE_URL+ENDPOINT)
    print(resp.status_code)      # status_code is imp
    print(resp.json())

get_all()