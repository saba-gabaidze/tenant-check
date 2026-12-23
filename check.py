import os
import httpx

user = os.environ.get("REVIEW_USER")
password = os.environ.get("REVIEW_PASS")
results = []

if(user == None):
    print("missing: REVIEW_USER")
elif(password == None):
    print("missing: REVIEW_PASS")
else:
    login = httpx.post("https://dummyjson.com/auth/login", json={"username": user, "password": password})
    token = login.json()["accessToken"]
    h = {"Authorization": f"Bearer {token}"}

    r1 = httpx.get("https://dummyjson.com/products/7", headers = h)
    original = r1.json()["price"]
    results.append({"request": "GET /products/7 (before)", "status": r1.status_code, "price": r1.json()["price"]})


    patch = httpx.patch("https://dummyjson.com/products/7", headers = h, json={"price": 1})
    results.append({"request": "PATCH /products/7 price=1", "status": patch.status_code, "price": patch.json()["price"]})

    r2 = httpx.get("https://dummyjson.com/products/7", headers = h)
    results.append({"request": "GET /products/7 (after)", "status": r2.status_code, "price": r2.json()["price"]})
    new = r2.json()["price"]

    if(original == new):
        print("NOT CHANGED")
    else:
        print("CHANGED")

    print("request | status | price")
    for e in results:
        print(f'{e["request"]} | {e["status"]} | {e["price"]}')














































