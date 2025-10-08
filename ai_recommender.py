import os

# Placeholder for generative AI call
def generate_recommendation(user_data, prediction=None):
    """
    Construct prompt and call generative AI to get diet and workout plan.
    For now, returns a detailed recommendation string and image paths.
    """
    name = user_data.get('full_name', 'User')
    age = user_data.get('age', None)
    gender = user_data.get('gender', None)
    height = user_data.get('height', None)
    weight = user_data.get('weight', None)
    goal = user_data.get('fitness_goal', 'N/A').lower()
    meal_pref = user_data.get('meal_preference', 'N/A').lower() if user_data.get('meal_preference') else 'none'

    # Calculate BMI if height and weight are provided
    bmi = None
    try:
        if height and weight:
            height_m = float(height) / 100  # convert cm to meters
            weight_kg = float(weight)
            bmi = weight_kg / (height_m ** 2)
    except Exception:
        bmi = None

    # Basic diet plans based on fitness goal and meal preference
    diet_plans = {
        'weight loss': {
            'non-vegetarian': {
                'breakfast': 'Moong dal chilla (lentil pancakes) with mint chutney and a cup of green tea',
                'lunch': 'Grilled tandoori chicken with mixed vegetable salad',
                'dinner': 'Steamed vegetables with brown rice and a small portion of dal (lentil soup)',
                'image': '/static/images/weight_loss_food.jpg'
            },
            'vegetarian': {
                'breakfast': 'Moong dal chilla (lentil pancakes) with mint chutney and a cup of green tea',
                'lunch': 'Mixed vegetable salad with paneer tikka',
                'dinner': 'Steamed vegetables with brown rice and dal (lentil soup)',
                'image': '/static/images/weight_loss_food.jpg'
            }
        },
        'muscle gain': {
            'non-vegetarian': {
                'breakfast': 'Besan (gram flour) omelette with whole wheat toast and a glass of lassi',
                'lunch': 'Brown rice with rajma (kidney bean curry) and steamed broccoli',
                'dinner': 'Paneer tikka with mixed vegetable stir-fry and sweet potatoes',
                'image': '/static/images/muscle_gain_food.jpg'
            },
            'vegetarian': {
                'breakfast': 'Besan (gram flour) omelette with whole wheat toast and a glass of lassi',
                'lunch': 'Brown rice with rajma (kidney bean curry) and steamed broccoli',
                'dinner': 'Paneer tikka with mixed vegetable stir-fry and sweet potatoes',
                'image': '/static/images/muscle_gain_food.jpg'
            }
        },
        'fitness maintenance': {
            'non-vegetarian': {
                'breakfast': 'Curd (yogurt) with honey and mixed nuts',
                'lunch': 'Whole wheat roti with chicken curry and a side salad',
                'dinner': 'Baked fish with asparagus and jeera (cumin) rice',
                'image': '/static/images/fitness_maintenance_food.jpg'
            },
            'vegetarian': {
                'breakfast': 'Curd (yogurt) with honey and mixed nuts',
                'lunch': 'Whole wheat roti with mixed vegetable curry and a side salad',
                'dinner': 'Baked vegetables with jeera (cumin) rice',
                'image': '/static/images/fitness_maintenance_food.jpg'
            }
        }
    }

    # Determine meal preference category with two options: vegetarian, non-vegetarian
    if meal_pref == 'vegetarian':
        meal_cat = 'vegetarian'
    elif meal_pref == 'non-vegetarian':
        meal_cat = 'non-vegetarian'
    else:
        meal_cat = 'vegetarian'  # default to vegetarian if unknown

    # Select diet plan based on goal and meal preference
    diet = diet_plans.get(goal, diet_plans['fitness maintenance']).get(meal_cat)

    # Adjust workout plans based on age, gender, bmi
    workout_plans = {
        'weight loss': [
            '30 minutes of moderate to high-intensity cardio (running, cycling, or swimming)',
            '20 minutes of bodyweight strength training (push-ups, squats, lunges)',
            '15 minutes of HIIT (High-Intensity Interval Training) for fat burning',
            '45 minutes of brisk walking or jogging',
            'Circuit training combining cardio and strength exercises',
            'Jump rope exercises for 10-15 minutes',
            'Core strengthening exercises like planks and leg raises'
        ],
        'muscle gain': [
            'Weight lifting focusing on major muscle groups (bench press, deadlifts, squats)',
            'High-protein diet to support muscle repair',
            'Resistance training with progressive overload',
            'Compound exercises like pull-ups and dips',
            'Isolation exercises targeting biceps and triceps',
            'Use of free weights and machines for varied resistance',
            'Adequate rest and recovery between workout sessions'
        ],
        'fitness maintenance': [
            'Balanced mix of cardio and strength training (jogging, light weightlifting)',
            'Active lifestyle with daily walking or cycling',
            'Flexibility exercises like stretching or yoga',
            'Swimming for cardiovascular health',
            'Pilates sessions for core strength',
            'Light hiking or nature walks',
            'Regular group fitness classes or sports activities'
        ]
    }

    # Adjust workout intensity for older age or high BMI
    workout = workout_plans.get(goal, workout_plans['fitness maintenance'])
    if age:
        try:
            age_int = int(age)
            if age_int > 60:
                workout = [
                    'Low-impact cardio like walking or swimming',
                    'Light strength training with resistance bands',
                    'Gentle yoga and stretching exercises'
                ]
        except Exception:
            pass
    if bmi and bmi > 30:
        workout.append('Consult a healthcare professional before starting intense workouts')

    # Yoga plans remain the same
    yoga_plans = {
        'weight loss': [
            '15 minutes of yoga for flexibility and relaxation',
            'Sun Salutation (Surya Namaskar) - 5 rounds',
            'Warrior Pose (Virabhadrasana) - 3 sets each side',
            'Triangle Pose (Trikonasana) - 3 sets each side',
            'Bridge Pose (Setu Bandhasana) - hold for 30 seconds, 3 times',
            'Seated Forward Bend (Paschimottanasana) - hold for 1 minute'
        ],
        'muscle gain': [
            'Yoga sessions twice a week for muscle recovery',
            'Chair Pose (Utkatasana) - 3 sets of 30 seconds',
            'Plank Pose (Phalakasana) - hold for 1 minute',
            'Boat Pose (Navasana) - hold for 30 seconds, 3 times',
            'Camel Pose (Ustrasana) - hold for 30 seconds, 3 times',
            'Crow Pose (Bakasana) - practice balance and strength'
        ],
        'fitness maintenance': [
            'Regular yoga sessions for balance and flexibility',
            'Cat-Cow Pose (Marjaryasana-Bitilasana) - 10 rounds',
            'Downward Dog (Adho Mukha Svanasana) - hold for 1 minute',
            'Child’s Pose (Balasana) - hold for 2 minutes',
            'Tree Pose (Vrikshasana) - hold for 30 seconds each side',
            'Corpse Pose (Savasana) - relax for 5 minutes'
        ]
    }
    yoga = yoga_plans.get(goal, yoga_plans['fitness maintenance'])

    motivational_tips = [
        "Stay consistent with your routine.",
        "Listen to your body and rest when needed.",
        "Keep a positive mindset and track your progress."
    ]

    # Add special tip with example
    special_tip = "Special Tip: Consistency is key! For example, start your day with a 10-minute morning walk to boost metabolism and energy levels."

    recommendation_text = f"Hello {name}, based on your profile, here is a personalized weekly diet, workout, and yoga plan:\n\n"
    recommendation_text += f"Age: {age if age else 'N/A'}, Gender: {gender if gender else 'N/A'}, BMI: {round(bmi, 2) if bmi else 'N/A'}\n\n"
    recommendation_text += "Diet Plan:\n"
    recommendation_text += f"- Breakfast: {diet['breakfast']}\n"
    recommendation_text += f"- Lunch: {diet['lunch']}\n"
    recommendation_text += f"- Dinner: {diet['dinner']}\n\n"

    # Prepare Indian food recipe suggestions as a list
    # recipe_suggestions = []
    # if goal == 'weight loss':
    #     recipe_suggestions = [
    #         "Moong dal chilla: Soak moong dal overnight, blend into a batter, and cook like pancakes.",
    #         "Tandoori chicken: Marinate chicken with yogurt and spices, then grill.",
    #         "Dal soup: Cook lentils with turmeric, cumin, and garlic."
    #     ]
    # elif goal == 'muscle gain':
    #     recipe_suggestions = [
    #         "Besan omelette: Mix gram flour with vegetables and spices, cook on a pan.",
    #         "Rajma curry: Soak kidney beans overnight, cook with tomatoes and spices.",
    #         "Paneer tikka: Marinate paneer cubes with yogurt and spices, grill until charred."
    #     ]
    # elif goal == 'fitness maintenance':
    #     recipe_suggestions = [
    #         "Curd with honey and nuts: Mix yogurt with honey and chopped nuts.",
    #         "Chicken curry: Cook chicken with onions, tomatoes, and spices.",
    #         "Jeera rice: Cook rice with cumin seeds and ghee."
    #     ]
    # else:
    #     recipe_suggestions = [
    #         "Explore a variety of Indian dishes focusing on balanced nutrition."
    #     ]

    recommendation_text += "\nWorkout Plan:\n"
    for idx, workout_item in enumerate(workout, 1):
        recommendation_text += f"{idx}. {workout_item}\n"
    recommendation_text += "\nYoga Plan:\n"
    for idx, yoga_item in enumerate(yoga, 1):
        recommendation_text += f"{idx}. {yoga_item}\n"
    recommendation_text += "\nMotivational Tips:\n"
    for tip in motivational_tips:
        recommendation_text += f"- {tip}\n"

    # Return the recommendation text and image path
    return {
        'text': recommendation_text,
        'food_image': diet.get('image', None),
        # 'recipe_suggestions': recipe_suggestions,
        'workout_image': '/static/images/workout.jpg',
        'yoga_image': '/static/images/yoga.jpg'
    }

