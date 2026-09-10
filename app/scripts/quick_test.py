import requests
from pprint import pprint


products = requests.get("http://127.0.0.1:8000/products?page=2&limit=3")
pprint(products.json())


# product = requests.get("http://127.0.0.1:8000/products/3")
# print(product.status_code)
# pprint(product.json())


# product = requests.post("http://127.0.0.1:8000/products/", json={
#     'name': 'product_1_new',
#     'description': 'This is our best product for selling.',
#     'price': 12,
#     'stock': 10
# })
# print(product.status_code)
# pprint(product.json())


# product = requests.delete("http://127.0.0.1:8000/products/60")
# print(product.status_code)


# product = requests.patch("http://127.0.0.1:8000/products/60", json={
#     'name': 'prd_5_new'
# })
# print(product.status_code)
# pprint(product.json())
