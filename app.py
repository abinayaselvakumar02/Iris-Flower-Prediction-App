
import gradio as gr
import joblib

# Load saved model
model_data = joblib.load("model.joblib")

model = model_data["model"]
target_names = model_data["target_names"]


def predict_iris(sepal_length, sepal_width,
                 petal_length, petal_width):

    values = [
        sepal_length,
        sepal_width,
        petal_length,
        petal_width
    ]

    # Check for empty inputs
    if any(value is None for value in values):
        return "Invalid input! Please enter all four measurements."

    # Check for valid numeric ranges
    limits = [
        (4.0, 8.0),
        (2.0, 4.5),
        (1.0, 7.0),
        (0.1, 2.5)
    ]

    for value, (minimum, maximum) in zip(values, limits):
        if not minimum <= value <= maximum:
            return "Invalid input! Please enter realistic flower measurements."

    # Make prediction
    prediction = model.predict([values])[0]

    species = target_names[prediction]

    return f"Predicted Iris Species: {species.title()}"


# Create interface
demo = gr.Interface(
    fn=predict_iris,

    inputs=[
        gr.Number(label="Sepal Length (cm)"),
        gr.Number(label="Sepal Width (cm)"),
        gr.Number(label="Petal Length (cm)"),
        gr.Number(label="Petal Width (cm)")
    ],

    outputs=gr.Textbox(label="Prediction Result"),

    title="Iris Flower Prediction",
    description="Enter the four flower measurements to predict its Iris species."
)

demo.launch(share=True)
