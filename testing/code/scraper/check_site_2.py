import truststore
truststore.inject_into_ssl()

import requests

url = "https://www.formula1.com/en/results/2026/races"

r = requests.get(url, timeout=30)

print(r.status_code)
print(r.url)