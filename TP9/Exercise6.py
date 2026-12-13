
class Researcher:
    def __init__(self, name, researcher_id):
        self.name = name
        self.researcher_id = researcher_id


class Dataset:
    def __init__(self, name, file_path, number_of_records):
        self.name = name
        self.file_path = file_path
        self.number_of_records = number_of_records


class Experiment:
    def __init__(self, experiment_name, model_name):
        self.experiment_name = experiment_name
        self.model_name = model_name


class DataScienceProject:
    def __init__(self, project_name):
        self.project_name = project_name
        self.researchers = []
        self.datasets = []
        self.experiments = []

    def add_researcher(self, researcher):
        self.researchers.append(researcher)
        print(f"Researcher {researcher.name} added successfully!")

    def add_dataset(self, dataset):
        self.datasets.append(dataset)
        print(f"Dataset {dataset.name} added successfully!")

    def add_experiment(self, experiment):
        self.experiments.append(experiment)
        print(f"Experiment {experiment.experiment_name} added successfully!")

    def show_project_summary(self):
        print("\n========== PROJECT SUMMARY ==========")
        print(f"Project Name: {self.project_name}")

        print("\n--- Researchers ---")
        if len(self.researchers) == 0:
            print("No researchers available.")
        else:
            for researcher in self.researchers:
                print(f"ID: {researcher.researcher_id}")
                print(f"Name: {researcher.name}")
                print("----------------------")

        print("\n--- Datasets ---")
        if len(self.datasets) == 0:
            print("No datasets available.")
        else:
            for dataset in self.datasets:
                print(f"Name: {dataset.name}")
                print(f"File Path: {dataset.file_path}")
                print(f"Number of Records: {dataset.number_of_records}")
                print("----------------------")

        print("\n--- Experiments ---")
        if len(self.experiments) == 0:
            print("No experiments available.")
        else:
            for experiment in self.experiments:
                print(f"Experiment Name: {experiment.experiment_name}")
                print(f"Model Name: {experiment.model_name}")
                print("----------------------")


researcher1 = Researcher("Chao", "R001")
researcher2 = Researcher("Dara", "R002")
researcher3 = Researcher("Sok", "R003")

dataset1 = Dataset("Student Performance", "data/students.csv", 1000)
dataset2 = Dataset("Sales Data", "data/sales.csv", 5000)

experiment1 = Experiment("Student Score Prediction", "Linear Regression")
experiment2 = Experiment("Customer Classification", "Decision Tree")
experiment3 = Experiment("Image Recognition", "Neural Network")

project = DataScienceProject("Data Science Research Project")

project.add_researcher(researcher1)
project.add_researcher(researcher2)
project.add_researcher(researcher3)

project.add_dataset(dataset1)
project.add_dataset(dataset2)

project.add_experiment(experiment1)
project.add_experiment(experiment2)
project.add_experiment(experiment3)

project.show_project_summary()

