import requests


BASE_URL = "https://stellarburgers.education-services.ru"


class ApiClient:
    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url.rstrip("/")

    def post(self, path: str, json=None, headers=None):
        return requests.post(self.base_url + path, json=json, headers=headers)

    def get(self, path: str, headers=None):
        return requests.get(self.base_url + path, headers=headers)