from abc import ABC, abstractmethod


class MLModel(ABC):

    @abstractmethod
    def train(self, X, y):
        pass

    @abstractmethod
    def predict(self, X):
        pass


class LinearRegression(MLModel):

    def train(self, X, y):
        print("Training Linear Regression Model...")
        self.model_info = "Linear Regression trained"

    def predict(self, X):
        return [10, 20, 30]


class DecisionTree(MLModel):

    def train(self, X, y):
        print("Training Decision Tree Model...")
        self.model_info = "Decision Tree trained"

    def predict(self, X):
        return [15, 25, 35]


class NeuralNetwork(MLModel):

    def train(self, X, y):
        print("Training Neural Network Model...")
        self.model_info = "Neural Network trained"

    def predict(self, X):
        return [12, 22, 32]


# Polymorphism
def run_model(model):

    X = [1, 2, 3]
    y = [10, 20, 30]

    model.train(X, y)

    predictions = model.predict(X)

    print("Model:", model.model_info)
    print("Predictions:", predictions)
    print("------------------------")


# Create Objects
model1 = LinearRegression()
model2 = DecisionTree()
model3 = NeuralNetwork()

# Run different models
run_model(model1)
run_model(model2)
run_model(model3)
