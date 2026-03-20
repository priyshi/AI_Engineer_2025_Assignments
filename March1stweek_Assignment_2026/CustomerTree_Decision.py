import pandas as pd
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
import matplotlib.pyplot as plt

# Step 1: Data Preparation

df = pd.read_csv('customer_purchase_data.csv')
print(df.head())

# Selecting features(X) and target(y)

X = df[['Age', 'EstimatedSalary']]
y = df['Purchased']

# Splitting into 80% training and 20% testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

# step 2: Train a Decision Tree Model
model = DecisionTreeClassifier(random_state=42)
model_train = model.fit(X_train, y_train)
y_pred = model_train.predict(X_test)

print(model_train)
print(y_pred)

# Step 3: Model Evaluation

print("\n--- Model Evalution---")
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
print(f"Accuracy Score: {accuracy_score(y_test, y_pred):.4f}")
print(f"Precision Score: {precision_score(y_test, y_pred):.4f}")
print(f"recall Score:{recall_score(y_test, y_pred):.4f}")

# step 4: Visualize the Decision Tree

plt.figure(figsize=(20, 10))
plot_tree(
    model_train,
    feature_names=['Age', 'EstimatedSalary'],
    class_names=['Not Purchased', 'Purchased'],
    filled=True,
    rounded=True
)
plt.title("Decision Tree Visualization")
plt.show()

# step 5: User Prediction
try:
    user_age = int(input("Enter Age:"))
    user_salary = float(input("Enter Salary:"))

    user_data = pd.DataFrame(
        {'Age': [user_age], 'EstimatedSalary': [user_salary]})

    prediction = model_train.predict(user_data)

    if prediction[0] == 1:
        print("The Customer is likely to purchase! (Yes)")
    else:
        print("The Customer is not likely to purchase! (No)")

except ValueError:
    print("Invalid input. Please enter numeric values for Age and Salary.")
