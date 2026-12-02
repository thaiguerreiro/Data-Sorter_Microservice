Needs flask installed

Call with:
```
Sort by key
response = requests.post("http://localhost:5089/sort/key", json={
    "items": data,
    "order": "asc/desc"
    }
)

Sort by trait
response = requests.post("http://localhost:5089/sort/trait", json={
    "items": data,
    "trait": trait,
    "order": "asc/desc"
    }
)

Sort by trait
response = requests.post("http://localhost:5089/sort/trait", json={
    "items": data,
    "trait": trait,
    "order": "asc/desc"
    }
)

Sort by custom
response = requests.post("http://localhost:5089/sort/custom", json={
    "items": data,
    "trait": trait,
    "order": "asc/desc",
    "customOrder": [customOrder]
    }
)

```