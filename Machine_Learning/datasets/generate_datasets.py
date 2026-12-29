
import pandas as pd
import numpy as np

# Make results reproducible
np.random.seed(42)

# ==================================
# DATASET 1: HOUSE PRICES
# ==================================

number_of_houses = 500

sqft = np.random.randint(600, 4000, number_of_houses)
bedrooms = np.random.randint(1, 6, number_of_houses)
bathrooms = np.random.randint(1, 5, number_of_houses)
age = np.random.randint(0, 50, number_of_houses)

# Generate house prices using a realistic formula
price = (
    50000
    + sqft * 150
    + bedrooms * 12000
    + bathrooms * 15000
    - age * 1000
    + np.random.normal(0, 20000, number_of_houses)
)

houses = pd.DataFrame({
    "sqft": sqft,
    "bedrooms": bedrooms,
    "age": age,
    "bathrooms": bathrooms,
    "price": price.round(2)
})

houses.to_csv("datasets/houses.csv", index=False)


# ==================================
# DATASET 2: EMAIL SPAM
# ==================================

number_of_emails = 1000

is_spam = np.random.choice(
    [0, 1],
    size=number_of_emails,
    p=[0.7, 0.3]
)

word_count = []
has_link = []
caps_ratio = []
num_exclamations = []

for spam in is_spam:

    if spam == 1:
        word_count.append(np.random.randint(10, 120))
        has_link.append(np.random.choice([0, 1], p=[0.25, 0.75]))
        caps_ratio.append(np.random.uniform(0.15, 0.7))
        num_exclamations.append(np.random.randint(1, 10))

    else:
        word_count.append(np.random.randint(20, 300))
        has_link.append(np.random.choice([0, 1], p=[0.8, 0.2]))
        caps_ratio.append(np.random.uniform(0, 0.2))
        num_exclamations.append(np.random.randint(0, 4))


emails = pd.DataFrame({
    "word_count": word_count,
    "has_link": has_link,
    "caps_ratio": caps_ratio,
    "num_exclamations": num_exclamations,
    "is_spam": is_spam
})

emails.to_csv("datasets/emails.csv", index=False)

print("Both datasets created successfully!")
print("House dataset:", houses.shape)
print("Email dataset:", emails.shape)
