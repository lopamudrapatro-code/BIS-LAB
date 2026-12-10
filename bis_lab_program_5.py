# -*- coding: utf-8 -*-


import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score


data = load_breast_cancer()
X = data.data
y = data.target


X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)


num_wolves = 10
iterations = 20
num_features = X_train.shape[1]


wolves = np.random.rand(num_wolves, num_features)


def fitness(position):
    selected = position >= 0.5

    if np.sum(selected) == 0:
        selected[np.argmax(position)] = True

    model = SVC(kernel='linear')
    model.fit(X_train[:, selected], y_train)

    pred = model.predict(X_train[:, selected])
    acc = accuracy_score(y_train, pred)

    error = 1 - acc
    penalty = np.sum(selected) / num_features

    return 0.99 * error + 0.01 * penalty


alpha_pos = np.zeros(num_features)
beta_pos = np.zeros(num_features)
delta_pos = np.zeros(num_features)

alpha_score = float('inf')
beta_score = float('inf')
delta_score = float('inf')


for t in range(iterations):

    for i in range(num_wolves):
        score = fitness(wolves[i])

        if score < alpha_score:
            delta_score = beta_score
            delta_pos = beta_pos.copy()

            beta_score = alpha_score
            beta_pos = alpha_pos.copy()

            alpha_score = score
            alpha_pos = wolves[i].copy()

        elif score < beta_score:
            delta_score = beta_score
            delta_pos = beta_pos.copy()

            beta_score = score
            beta_pos = wolves[i].copy()

        elif score < delta_score:
            delta_score = score
            delta_pos = wolves[i].copy()


    a = 2 - 2 * t / iterations


    for i in range(num_wolves):
        r1 = np.random.rand(num_features)
        r2 = np.random.rand(num_features)

        A1 = 2 * a * r1 - a
        C1 = 2 * r2
        D1 = abs(C1 * alpha_pos - wolves[i])
        X1 = alpha_pos - A1 * D1

        r1 = np.random.rand(num_features)
        r2 = np.random.rand(num_features)

        A2 = 2 * a * r1 - a
        C2 = 2 * r2
        D2 = abs(C2 * beta_pos - wolves[i])
        X2 = beta_pos - A2 * D2

        r1 = np.random.rand(num_features)
        r2 = np.random.rand(num_features)

        A3 = 2 * a * r1 - a
        C3 = 2 * r2
        D3 = abs(C3 * delta_pos - wolves[i])
        X3 = delta_pos - A3 * D3

        wolves[i] = (X1 + X2 + X3) / 3

    wolves = np.clip(wolves, 0, 1)

    print("Iteration", t + 1,
          "Best Fitness:", round(alpha_score, 4))


best_features = alpha_pos >= 0.5

if np.sum(best_features) == 0:
    best_features[np.argmax(alpha_pos)] = True

print("\nSelected Features:")
print(data.feature_names[best_features])

print("Number of Features:", np.sum(best_features))


model = SVC(kernel='linear')
model.fit(X_train[:, best_features], y_train)

pred = model.predict(X_test[:, best_features])

accuracy = accuracy_score(y_test, pred)

print("\nClassification Accuracy:",
      round(accuracy * 100, 2), "%")
