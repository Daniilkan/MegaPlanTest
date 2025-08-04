from core.config.config import new
import requests

config = new()

def get_auto():
    url = f"{config.API_URL}/deal/{config.DEAL_ID}"
    headers = {
        "AUTHORIZATION": f"Bearer {config.TOKEN}"
    }
    response = requests.get(url, headers=headers).json()
    car_field = response["data"].get("Category1000115CustomFieldMarkaModelAvto", "")
    return str(car_field).split(":")

def update_auto(brand, model):
    url = f"{config.API_URL}/deal/{config.DEAL_ID}"
    headers = {
        "AUTHORIZATION": f"Bearer {config.TOKEN}"
    }
    payload = {
        "Category1000115CustomFieldMarkaModelAvto": f"{brand}:{model}",
    }
    response = requests.post(url, headers=headers, json=payload)
    if response.status_code == 200:
        return response.json()
    else:
        raise Exception(f"Failed to update auto: {response.text}")