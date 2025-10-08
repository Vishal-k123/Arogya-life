def preprocess_user_data(data):
    """
    Preprocess user data for ML model input.
    Calculate BMI and prepare feature vector.
    """
    try:
        # Convert inputs to appropriate numeric types
        height_cm = float(data.get('height', 0))
        height_m = height_cm / 100  # convert cm to meters
        weight_kg = float(data.get('weight', 0))
        bmi = weight_kg / (height_m ** 2) if height_m > 0 else 0

        age = int(data.get('age', 0))
        gender = data.get('gender', '').lower()
        goal = data.get('fitness_goal', '').lower()

        # Simple encoding for gender
        gender_encoded = 0
        if gender == 'male':
            gender_encoded = 1
        elif gender == 'female':
            gender_encoded = 2

        # Simple encoding for fitness goal
        goal_map = {
            'weight loss': 1,
            'muscle gain': 2,
            'fitness maintenance': 3
        }
        goal_encoded = goal_map.get(goal, 0)

        features = [age, bmi, gender_encoded, goal_encoded]

        return {
            'bmi': bmi,
            'features': features
        }
    except Exception as e:
        import logging
        logging.error(f"Error in preprocess_user_data: {e}")
        return {
            'bmi': 0,
            'features': None
        }
