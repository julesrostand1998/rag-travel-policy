# -*- coding: utf-8 -*-
"""
Created on Wed Dec 10 23:25:22 2025

@author: user
"""

import requests

url = "http://127.0.0.1:8000/answer"
data = {
    "question": "什麼情況下可以申請旅遊延誤賠償？",
    "k": 4
}

response = requests.post(url, json=data)
print(response.json())
