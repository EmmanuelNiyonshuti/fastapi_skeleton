# FastAPI folder structure skeleton

This script generates a bare bone fastapi folder structure.

This is what it generates:
```python3
.
├── README.md
├── app
│   ├── __init__.py
│   ├── api
│   │   ├── __init__.py
│   │   ├── dependencies.py
│   │   ├── main.py
│   │   └── routes
│   │       └── __init__.py
│   ├── core
│   │   ├── __init__.py
│   │   ├── config.py
│   │   ├── database.py
│   │   └── security.py
│   ├── main.py
│   └── models
│       └── __init__.py
├── main.py
└── tests
    ├── __init__.py
    └── conftest.py

```

# Run
```python3
python3 main.py
```