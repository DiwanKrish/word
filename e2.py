import numpy as np 
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import ConfusionMatrixDisplay,confusion_matrix,accuracy_score
iris=load_iris()
X=iris.data[:,:2]
y=(iris.target==0).astype(int)
X_train,X_test,y_train,y_test=train_test_split(
X,y,test_size=0.2,random_state=42)
model=LogisticRegression()
model.fit(X_train,y_train)
y_pred=model.predict(X_test)
print("Accuracy:",accuracy_score(y_test,y_pred))
cm=confusion_matrix(y_test,y_pred)
print("confusion Matrix:\n",cm)
ConfusionMatrixDisplay(
confusion_matrix=cm,
display_labels=["not setosa","setosa"]).plot()
plt.title("confusion matrix")
plt.show()
plt.scatter(X_test[:,0],X_test[:,1],c=y_pred,cmap="coolwarm")
plt.xlabel("sepal length")
plt.ylabel("sepal width")
plt.title("logistic ")
plt.show()
