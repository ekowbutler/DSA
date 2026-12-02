import pandas as pd

data = {
    "income": [2000, 1200, 3500],
    "debt": [300, 700, 500],
    "repaid": ["Yes", "No", "Yes"],
}

customers = pd.DataFrame(data)
print(customers)
