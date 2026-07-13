from ucimlrepo import fetch_ucirepo

dataset = fetch_ucirepo(id=34)

X = dataset.data.features
y = dataset.data.targets

print(X.head())
print(y.head())

X.to_csv("data/raw/features.csv", index=False)
y.to_csv("data/raw/targets.csv", index=False)

print("Dataset downloaded successfully.")