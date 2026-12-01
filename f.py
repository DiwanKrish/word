import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier,plot_tree 
from sklearn.metrics import accuracy_score
iris=load_iris()
X=iris.data
y=iris.target
X_train,X_test,y_train,y_test=train_test_split(
    X,y,test_size=0.2,random_state=42)
model=DecisionTreeClassifier()
model.fit(X_train,y_train)
y_pred=model.predict(X_test)
print("accuracy",accuracy_score(y_test,y_pred))
plt.figure(figsize=(15,8))
plot_tree(model,
          feature_names=iris.feature_names,
          class_names=iris.target_names,
          filled=True,rounded=True)
plt.title("decision tree")
plt.show()
plt.scatter(X_test[:,0],X_test[:,1],c=y_pred,cmap='coolwarm')
plt.xlabel("sepal length")
plt.ylabel("sepal width")
plt.title("Decision tree Graph")
plt.show()
