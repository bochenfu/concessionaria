import requests

def get_automobili():
    url = "http://localhost:8000/automobili"
    response=requests.get(url)
    if response.status_code==200:
        return response.json()
    else:
        return '{"message":"error"}'

def post_auto(marca, modello, anno, prezzo):
    url = "http://localhost:8000/auto"
    auto = {}
    auto["marca"]=marca
    auto["modello"]=modello
    auto["anno"]=anno
    auto["prezzo"]=prezzo
    response=requests.post(url, json=auto)
    if response.status_code==201:
        return response.json()
    else:
        return '{"message":"error"}'

post_auto("Toyota", "Yaris Cross", "2026", "20850")
print(get_automobili())

def put_auto(id, marca,modello, anno, prezzo):
    url = "http://localhost:8000/auto/"+str(id)
    response = requests.put(
        url,
        json={"marca": marca,"modello":modello,"anno":anno,"prezzo":prezzo},
        timeout=5
    )

    if response.status_code == 200:
        return response.json()
    else:
        return '{"message":"error"}'

def delete_auto(id):
    url = f"http://localhost:8000/auto/{id}"
    response = requests.delete(url, timeout=5)

    if response.status_code == 200:
        return response.json()
    else:
        return '{"message":"error"}'

delete_auto(6)
print(get_automobili())