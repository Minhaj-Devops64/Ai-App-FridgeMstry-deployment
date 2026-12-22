
import streamlit as st
from vision import detect_ingredients
from recipe import generate_recipe


# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="FridgeMystery | Cook Smarter, Waste Less",
    page_icon="🥑",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ---------------- SESSION STATE ----------------

defaults = {
    "selected_ingredients": [],
    "detected_ingredients": [],
    "uncertain_ingredients": [],
    "recipe_result": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ---------------- CUSTOM STYLING ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background-color: #F8F7F0;
    color: #243D2C;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    color: #24432F;
}

.hero-title {
    font-family: 'Playfair Display', serif;
    font-size: 48px;
    font-weight: 700;
    color: #24432F;
    line-height: 1.15;
}

.hero-subtitle {
    font-size: 17px;
    color: #667568;
    margin-top: 10px;
    margin-bottom: 25px;
}

.brand {
    font-family: 'Playfair Display', serif;
    font-size: 25px;
    font-weight: 700;
    color: #24432F;
}

.feature-card {
    background: #FFFFFF;
    border: 1px solid #E8E9DF;
    border-radius: 15px;
    padding: 20px;
    min-height: 130px;
}

.feature-icon {
    font-size: 27px;
}

.feature-title {
    font-size: 17px;
    font-weight: 700;
    color: #24432F;
    margin-top: 8px;
}

.feature-text {
    font-size: 13px;
    color: #758075;
    margin-top: 5px;
}

.section-heading {
    font-family: 'Playfair Display', serif;
    font-size: 25px;
    font-weight: 700;
    color: #24432F;
    margin-bottom: 8px;
}

.section-description {
    color: #778276;
    font-size: 14px;
    margin-bottom: 18px;
}

.recipe-card {
    background: #FFFFFF;
    border: 1px solid #E6E9DE;
    border-radius: 16px;
    padding: 22px;
    margin-top: 12px;
    margin-bottom: 15px;
}

.recipe-card,
.recipe-card * {
    color: #243D2C !important;
}

.recipe-description {
    color: #536657 !important;
}

div[data-testid="stMetricValue"] {
    color: #24432F !important;
}

div[data-testid="stMetricLabel"] {
    color: #536657 !important;
}

.stMarkdown p,
.stMarkdown li,
.stMarkdown h3 {
    color: #243D2C !important;
}

.recipe-title {
    font-family: 'Playfair Display', serif;
    font-size: 32px;
    color: #24432F;
    font-weight: 700;
}

.recipe-description {
    color: #687568;
    font-size: 15px;
}

div.stButton > button {
    background-color: #315D3D;
    color: white;
    border-radius: 9px;
    border: none;
    padding: 10px 20px;
    font-weight: 600;
    width: 100%;
}

div.stButton > button:hover {
    background-color: #24432F;
    color: white;
    border: none;
}

div[data-testid="stFileUploader"] {
    background: #FFFFFF;
    border: 1px dashed #B8C8B5;
    border-radius: 12px;
    padding: 15px;
}

hr {
    border-color: #E5E8DE;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HELPER FUNCTIONS ----------------

def clean_list(items):
    """Convert AI list items into safe displayable text."""

    if not isinstance(items, list):
        return []

    cleaned = []

    for item in items:
        if isinstance(item, dict):
            name = item.get("name", "")
            quantity = item.get("quantity", "")

            if name and quantity:
                cleaned.append(f"{name} — {quantity}")
            elif name:
                cleaned.append(str(name))
            else:
                cleaned.append(str(item))

        elif item is not None:
            cleaned.append(str(item))

    return cleaned


def display_list(title, items):
    """Display a recipe section safely."""

    if items:
        st.markdown(f"### {title}")

        for item in clean_list(items):
            st.markdown(f"- {item}")


def display_recipe(recipe):
    """Display all generated recipe information."""

    if not isinstance(recipe, dict):
        st.error("The AI returned an invalid recipe format. Please generate another recipe.")
        return

    meal_name = recipe.get("meal_name", "Your FridgeMystery Recipe")
    description = recipe.get("description", "")

    st.markdown('<div class="recipe-card">', unsafe_allow_html=True)

    st.markdown(
        f'<div class="recipe-title">{meal_name}</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f'<div class="recipe-description">{description}</div>',
        unsafe_allow_html=True
    )

    st.markdown("</div>", unsafe_allow_html=True)

    # Alternative names

    alternatives = clean_list(recipe.get("alternative_names", []))

    if alternatives:
        st.markdown("**Other name ideas:** " + " | ".join(alternatives))

    # Recipe timings

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Preparation",
        f"{recipe.get('prep_time_minutes', 0)} min"
    )

    col2.metric(
        "Cooking",
        f"{recipe.get('cook_time_minutes', 0)} min"
    )

    col3.metric(
        "Total time",
        f"{recipe.get('total_time_minutes', 0)} min"
    )

    col4.metric(
        "Servings",
        recipe.get("servings", 1)
    )

    st.caption(
        f"Difficulty: {recipe.get('difficulty', 'Not specified')}"
    )

    st.divider()

    # Ingredients

    display_list(
        "🥕 Ingredients Used",
        recipe.get("ingredients_used", [])
    )

    display_list(
        "➕ Optional Additions",
        recipe.get("optional_additions", [])
    )

    st.divider()

    # Equipment

    display_list(
        "🍳 Kitchen Equipment",
        recipe.get("equipment", [])
    )

    st.divider()

    # Preparation steps

    display_list(
        "🔪 Preparation Steps",
        recipe.get("preparation_steps", [])
    )

    # Cooking steps

    display_list(
        "👨‍🍳 Cooking Instructions",
        recipe.get("cooking_steps", [])
    )

    st.divider()

    # Safety

    display_list(
        "⚠️ Food Safety Cautions",
        recipe.get("safety_cautions", [])
    )

    # Tips

    display_list(
        "💡 Chef Tips",
        recipe.get("chef_tips", [])
    )

    anti_waste_tip = recipe.get("anti_waste_tip", "")

    if anti_waste_tip:
        st.markdown("### ♻️ Anti-Waste Tip")
        st.info(str(anti_waste_tip))


# ---------------- HEADER ----------------

st.markdown(
    '<div class="brand">🥑 FridgeMystery</div>',
    unsafe_allow_html=True
)

st.markdown("---")

st.markdown(
    '<div class="hero-title">Make something delicious '
    'out of what\'s left.</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="hero-subtitle">'
    'Turn your leftover ingredients into creative meals. '
    'Waste less, cook smarter, and discover something delicious.'
    '</div>',
    unsafe_allow_html=True
)


# ---------------- FEATURE CARDS ----------------

feature1, feature2, feature3 = st.columns(3)

with feature1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📸</div>
        <div class="feature-title">Scan Your Fridge</div>
        <div class="feature-text">
            Upload a picture and let AI identify your ingredients.
        </div>
    </div>
    """, unsafe_allow_html=True)

with feature2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🥕</div>
        <div class="feature-title">Choose Ingredients</div>
        <div class="feature-text">
            Review and edit the ingredients you want to use.
        </div>
    </div>
    """, unsafe_allow_html=True)

with feature3:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">✨</div>
        <div class="feature-title">Create Recipes</div>
        <div class="feature-text">
            Get creative AI-powered recipes based on your food.
        </div>
    </div>
    """, unsafe_allow_html=True)


st.markdown("<br>", unsafe_allow_html=True)


# ---------------- MAIN WORKSPACE ----------------

left_column, right_column = st.columns(2, gap="large")


# ---------------- IMAGE UPLOAD ----------------

with left_column:

    st.markdown(
        '<div class="section-heading">📸 Your Fridge</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-description">'
        'Upload a photo of your fridge or available ingredients.'
        '</div>',
        unsafe_allow_html=True
    )

    uploaded_image = st.file_uploader(
        "Upload your fridge image",
        type=["jpg", "jpeg", "png", "webp"],
        help="Upload a clear image of your available ingredients."
    )

    if uploaded_image is not None:

        st.image(
            uploaded_image,
            caption="Your uploaded ingredients",
            use_container_width=True
        )

        if st.button("✨ Identify Ingredients"):

            with st.spinner("AI is examining your ingredients..."):

                try:
                    result = detect_ingredients(uploaded_image)

                    if not isinstance(result, dict):
                        raise ValueError("Unexpected response from image recognition.")

                    detected = result.get("ingredients", [])
                    uncertain = result.get("uncertain", [])

                    if not isinstance(detected, list):
                        detected = []

                    if not isinstance(uncertain, list):
                        uncertain = []

                    detected_names = clean_list(detected)
                    uncertain_names = clean_list(uncertain)

                    st.session_state.detected_ingredients = detected_names
                    st.session_state.uncertain_ingredients = uncertain_names

                    # Add newly detected ingredients without duplicates.
                    current = st.session_state.selected_ingredients

                    for ingredient in detected_names:
                        if ingredient not in current:
                            current.append(ingredient)

                    st.session_state.selected_ingredients = current

                    st.success("Ingredients identified successfully!")

                except Exception as error:
                    st.error(f"Image recognition failed: {error}")

    else:
        st.info("Upload an image to identify your ingredients.")


# ---------------- INGREDIENT SELECTION ----------------

with right_column:

    st.markdown(
        '<div class="section-heading">🥕 Your Ingredients</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-description">'
        'Select or edit the ingredients available to you.'
        '</div>',
        unsafe_allow_html=True
    )

    common_ingredients = [
        "Tomato", "Onion", "Potato", "Carrot", "Garlic",
        "Red bell pepper", "Green bell pepper", "Cucumber",
        "Spinach", "Lettuce", "Cabbage", "Broccoli",
        "Parsley", "Coriander", "Lemon", "Banana",
        "Apple", "Orange", "Kiwi", "Egg", "Milk",
        "Cheese", "Butter", "Yogurt", "Chicken",
        "Beef", "Fish", "Salami", "Ham", "Sausage",
        "Pickles", "Rice", "Pasta", "Bread", "Flour",
        "Beans", "Chickpeas", "Lentils"
    ]

    ingredient_options = list(dict.fromkeys(
        common_ingredients
        + st.session_state.detected_ingredients
        + st.session_state.selected_ingredients
    ))

    st.multiselect(
        "Available ingredients",
        options=ingredient_options,
        key="selected_ingredients",
        placeholder="Choose your ingredients..."
    )

    if st.session_state.uncertain_ingredients:

        st.warning(
            "Some ingredients were unclear. Please check these before "
            "using them in a recipe."
        )

        st.write(
            ", ".join(st.session_state.uncertain_ingredients)
        )

    st.caption(
        "You can add or remove ingredients manually using the selection above."
    )


# ---------------- COOKING PREFERENCES ----------------

st.markdown("---")

st.markdown(
    '<div class="section-heading">⚙️ Cooking Preferences</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'Customize the recipe according to your time, taste, and kitchen.'
    '</div>',
    unsafe_allow_html=True
)

pref1, pref2, pref3 = st.columns(3)

with pref1:
    cooking_time = st.selectbox(
        "Available cooking time",
        ["15 minutes", "30 minutes", "45 minutes", "60 minutes", "90+ minutes"]
    )

with pref2:
    spice_level = st.selectbox(
        "Spice level",
        ["Mild", "Medium", "Hot", "Very Hot"]
    )

with pref3:
    meal_type = st.selectbox(
        "Meal type",
        ["Any meal", "Breakfast", "Lunch", "Dinner", "Snack", "Dessert"]
    )

pref4, pref5 = st.columns(2)

with pref4:
    dietary_preference = st.selectbox(
        "Dietary preference",
        [
            "No preference",
            "Vegetarian",
            "Vegan",
            "Gluten-free",
            "Dairy-free",
            "High-protein"
        ]
    )

with pref5:
    kitchen_equipment = st.selectbox(
        "Available kitchen equipment",
        [
            "Basic kitchen equipment",
            "Stovetop",
            "Oven",
            "Microwave",
            "Air fryer",
            "Blender",
            "Full kitchen"
        ]
    )


# ---------------- GENERATE RECIPE ----------------

st.markdown("---")

st.markdown(
    '<div class="section-heading">✨ Discover Your Recipe</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'Let AI turn your selected ingredients into something delicious.'
    '</div>',
    unsafe_allow_html=True
)

if st.button("🍽️ Generate My AI Recipe"):

    ingredients = st.session_state.selected_ingredients

    if not ingredients:
        st.warning("Please select at least one ingredient first.")

    else:

        preferences = {
            "cooking_time": cooking_time,
            "spice_level": spice_level,
            "meal_type": meal_type,
            "dietary_preference": dietary_preference,
            "equipment": kitchen_equipment
        }

        with st.spinner("Your AI chef is creating a recipe..."):

            try:
                result = generate_recipe(
                    ingredients,
                    preferences
                )

                if not isinstance(result, dict):
                    raise ValueError("The AI returned an invalid recipe response.")

                st.session_state.recipe_result = result

            except Exception as error:
                st.error(f"Recipe generation failed: {error}")


# ---------------- DISPLAY GENERATED RECIPE ----------------

if st.session_state.recipe_result is not None:

    st.markdown("---")

    st.markdown(
        '<div class="section-heading">🍽️ Your FridgeMystery Recipe</div>',
        unsafe_allow_html=True
    )

    # Define recipe before accessing any recipe fields.
    recipe = st.session_state.recipe_result

    display_recipe(recipe)

    st.markdown("---")

    if st.button("🔄 Generate Another Recipe"):

        st.session_state.recipe_result = None

        st.rerun()


# ---------------- FOOTER ----------------

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; color:#788477; padding:15px;">
        🥑 <b>FridgeMystery</b><br>
        Cook Smarter. Waste Less. Live Better.
    </div>
    """,
    unsafe_allow_html=True
)
