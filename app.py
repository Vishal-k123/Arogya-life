from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import pickle
import os

from utils import preprocess_user_data
from ai_recommender import generate_recommendation

app = Flask(__name__)
CORS(app)

# Load ML model
MODEL_PATH = os.path.join('ml_model', 'health_predictor.pkl')
if os.path.exists(MODEL_PATH):
    with open(MODEL_PATH, 'rb') as f:
        model = pickle.load(f)
else:
    model = None  # Placeholder if model not found

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/recommend', methods=['POST'])
def recommend():
    data = request.form.to_dict()
    if not data:
        return render_template('index.html', error='No input data provided')

    # Map mealPreference to meal_preference for compatibility with recommendation function
    if 'mealPreference' in data:
        data['meal_preference'] = data.pop('mealPreference')

    # Preprocess data
    processed_data = preprocess_user_data(data)

    # Predict health category or risk if model available
    prediction = None
    if model:
        features = processed_data.get('features')
        if features is not None:
            prediction = model.predict([features])[0]

    # Generate AI recommendation
    recommendation_data = generate_recommendation(data, prediction)

    return render_template('recommendation.html', recommendation=recommendation_data['text'], food_image=recommendation_data['food_image'], workout_image=recommendation_data['workout_image'], yoga_image=recommendation_data['yoga_image'])

@app.route('/recommendation_test')
def recommendation_test():
    # Temporary test route to render recommendation.html without POST data
    sample_recommendation = "Sample recommendation text for testing."
    return render_template('recommendation.html', recommendation=sample_recommendation, food_image='', workout_image='', yoga_image='')

if __name__ == '__main__':
    app.run(debug=True)
