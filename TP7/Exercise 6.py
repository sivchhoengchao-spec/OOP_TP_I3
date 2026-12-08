
class MLModel:

    def __init__(self, model_name, learning_rate):
        self.model_name = model_name
        self.learning_rate = learning_rate

    def train(self):
        print(f"Training {self.model_name}...")

    def predict(self, data):
        print(f"Prediction: {data}")

class LinearRegression(MLModel):

    def train(self):
        print("Training Linear Regression...")

    def predict(self, data):
        print(f"Prediction: {data}")

class DecisionTree(MLModel):

    def train(self):
        print("Training Decision Tree...")

    def predict(self, data):
        print(f"Prediction: {data}")

class NeuralNetwork(MLModel):

    def __init__(self, model_name, learning_rate, epochs):
        super().__init__(model_name, learning_rate)
        self.epochs = epochs

    def train(self):
        print("Training Neural Network...")

    def predict(self, data):
        print(f"Prediction: {data}")

lr = LinearRegression("Linear Regression", 0.01)
dt = DecisionTree("Decision Tree", 0.05)
nn = NeuralNetwork("Neural Network", 0.001, 100)

print("========== MACHINE LEARNING MODELS ==========")

print("\nModel:", lr.model_name)
lr.train()
lr.predict(125.5)

print("\nModel:", dt.model_name)
dt.train()
dt.predict("Class A")

print("\nModel:", nn.model_name)
print("Epochs:", nn.epochs)
nn.train()
nn.predict(0.9)
