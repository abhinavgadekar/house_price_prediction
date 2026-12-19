import pandas as pd
import pickle

def load_predict(test_data):
    with open("model.pkl","rb") as file2:
        loaded_model = pickle.load(file2)

    with open("housing_preprocessor.pkl","rb") as prep:
        loaded_preprocessor = pickle.load(prep)

    x_ohe = loaded_preprocessor.transform(test_data)
    predictions = loaded_model.predict(x_ohe.iloc[:1])
    return predictions[0]

data = {
    'area': 6550,
    'bedrooms': 3,
    'bathrooms': 1,
    'stories': 2,
    'mainroad': 'yes',
    'guestroom': 'no',
    'basement': 'yes',
    'hotwaterheating': 'no',
    'airconditioning': 'yes',
    'parking': 0,
    'prefarea': 'yes',
    'furnishingstatus': 'furnished',
}

if __name__ == "__main__":
    test_data = pd.DataFrame([data])
    price = load_predict(test_data)
    print(f'House Price := {load_predict(test_data):.2f} Rs')
     