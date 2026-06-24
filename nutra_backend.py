import streamlit as st

st.set_page_config(
    page_title="NUTRA AI SYSTEM",
    page_icon="💊",
    layout="centered"
)
st.markdown("""
<style>

/* Main Background */
.stApp{
    background: linear-gradient(135deg,#071E3D,#1F4287,#278EA5);
}

/* Hide Streamlit Branding */
#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

/* Hero Section */
.hero{
    text-align:center;
    padding:25px;
    border-radius:20px;
    background:rgba(255,255,255,0.08);
    backdrop-filter: blur(8px);
    box-shadow:0px 10px 30px rgba(0,0,0,0.3);
    margin-bottom:20px;
}

.hero-title{
    font-size:60px;
    font-weight:bold;
    color:white;
    text-shadow:0px 0px 25px #00E6FF;
}

.hero-sub{
    font-size:18px;
    color:#EAF6FF;
}

/* Input Boxes */
.stTextInput input{
    border-radius:15px;
    border:2px solid #00E6FF;
    padding:12px;
    font-size:18px;
}

/* Select Box */
.stSelectbox{
    border-radius:15px;
}

/* Beautiful Button */
.stButton > button{
    width:100%;
    height:60px;
    border:none;
    border-radius:18px;
    background:linear-gradient(90deg,#00E6FF,#00FFA3);
    color:white;
    font-size:20px;
    font-weight:bold;
    transition:0.3s;
    box-shadow:0px 5px 20px rgba(0,255,255,0.4);
}

.stButton > button:hover{
    transform:scale(1.04);
    box-shadow:0px 8px 30px rgba(0,255,255,0.8);
}

/* Result Cards */
.result-safe{
    background:#0f5132;
    color:white;
    padding:20px;
    border-radius:15px;
    text-align:center;
    font-size:24px;
    font-weight:bold;
}

.result-unsafe{
    background:#842029;
    color:white;
    padding:20px;
    border-radius:15px;
    text-align:center;
    font-size:24px;
    font-weight:bold;
}

.result-neutral{
    background:#664d03;
    color:white;
    padding:20px;
    border-radius:15px;
    text-align:center;
    font-size:24px;
    font-weight:bold;
}

</style>
""", unsafe_allow_html=True)

# ==========================
# HEADER
# ==========================

st.markdown("""
<div class="hero">

<h1 class="hero-title">
👩‍⚕️ NUTRA AI SYSTEM
</h1>

<p class="hero-sub">
Analyze Drug-Food Interactions and Identify Food Taste Categories Instantly
</p>

</div>
""", unsafe_allow_html=True)

# ==========================
# MODEL SELECTION
# ==========================

option = st.selectbox(
    "Choose Service",
    [
        "💊 Drug-Food Interaction",
        "🍬 Taste Classification"
    ]
)
st.info(
    "🩺 Welcome to NUTRA AI SYSTEM. Choose a service below to start your health analysis."
)


# ==========================
# DRUG FOOD DATA
# ==========================

unsafePairs = [

"warfarin-vitamin k",
"warfarin-spinach",
"warfarin-broccoli",
"warfarin-kale",
"warfarin-cabbage",

"aspirin-alcohol",
"aspirin-garlic",
"aspirin-ginger",
"aspirin-ginkgo",
"aspirin-fish oil",

"metformin-alcohol",
"metformin-sugar",
"metformin-soft drink",
"metformin-cake",
"metformin-candy",

"atorvastatin-grapefruit",
"simvastatin-grapefruit",
"lovastatin-grapefruit",
"rosuvastatin-grapefruit",
"pravastatin-grapefruit",

"ciprofloxacin-milk",
"ciprofloxacin-cheese",
"ciprofloxacin-yogurt",
"ciprofloxacin-curd",
"ciprofloxacin-calcium",

"tetracycline-milk",
"tetracycline-yogurt",
"tetracycline-cheese",
"tetracycline-curd",
"tetracycline-calcium",

"doxycycline-milk",
"doxycycline-yogurt",
"doxycycline-cheese",
"doxycycline-curd",
"doxycycline-calcium",

"levothyroxine-coffee",
"levothyroxine-soy",
"levothyroxine-walnuts",
"levothyroxine-fiber",
"levothyroxine-milk",

"digoxin-licorice",
"digoxin-oatmeal",
"digoxin-bran",
"digoxin-high fiber",
"digoxin-wheat bran",

"lisinopril-banana",
"lisinopril-orange",
"lisinopril-coconut water",
"lisinopril-avocado",
"lisinopril-potato"
]

safePairs = [

"paracetamol-apple",
"paracetamol-banana",
"paracetamol-rice",
"paracetamol-bread",
"paracetamol-orange",

"amoxicillin-apple",
"amoxicillin-banana",
"amoxicillin-rice",
"amoxicillin-bread",
"amoxicillin-orange",

"cetirizine-apple",
"cetirizine-banana",
"cetirizine-rice",
"cetirizine-bread",
"cetirizine-orange",

"vitamin c-apple",
"vitamin c-banana",
"vitamin c-orange",
"vitamin c-rice",
"vitamin c-bread",

"calcium-apple",
"calcium-banana",
"calcium-rice",
"calcium-bread",
"calcium-milk",

"iron-apple",
"iron-banana",
"iron-rice",
"iron-bread",
"iron-orange",

"omeprazole-apple",
"omeprazole-banana",
"omeprazole-rice",
"omeprazole-bread",
"omeprazole-orange",

"pantoprazole-apple",
"pantoprazole-banana",
"pantoprazole-rice",
"pantoprazole-bread",
"pantoprazole-orange",

"azithromycin-apple",
"azithromycin-banana",
"azithromycin-rice",
"azithromycin-bread",
"azithromycin-orange",

"multivitamin-apple",
"multivitamin-banana",
"multivitamin-rice",
"multivitamin-bread",
"multivitamin-orange"
]

# ==========================
# TASTE DATA
# ==========================

sweetFoods = [
"sugar","chocolate","cake","ice cream","honey","candy",
"milkshake","cookie","donut","jam","ladoo","gulab jamun",
"rasgulla","barfi","pudding","brownie","muffin","cupcake",
"soft drink","cola","fruit juice","banana shake","mango shake",
"custard","jaggery","halwa","kheer","payasam","caramel",
"toffee","waffle","pancake","dates","figs","marshmallow"
]

sourFoods = [
"lemon","orange","vinegar","curd","yogurt","tamarind",
"amla","green apple","pickle","lime","cranberry","kiwi",
"raw mango","gooseberry","buttermilk","kokum","tomato",
"plum","pomegranate","tangerine"
]

bitterFoods = [
"coffee","neem","bitter gourd","turmeric","spinach",
"tea","dark chocolate","aloe vera","ginger","fenugreek",
"broccoli","cabbage","garlic","green tea","black coffee",
"kale","oregano","thyme","rosemary"
]

neutralFoods = [
"rice","bread","chapati","idly","dosa","pasta",
"noodles","egg","chicken","milk","dal","sambar",
"upma","poha","sandwich","oats","corn","water",
"roti","naan","paratha","toast"
]

# ==========================
# DRUG FOOD PAGE
# ==========================

if option == "💊 Drug-Food Interaction":

    st.markdown("""
    <h2 style='color:white;text-align:center'>
    🩺 Drug-Food Interaction Analysis
    </h2>
    """, unsafe_allow_html=True)

    drug = st.text_input("💊 Enter Drug Name")

    food = st.text_input("🍎 Enter Food Name")

    if st.button("🔍 Analyze Interaction"):

        pair = drug.lower().strip() + "-" + food.lower().strip()

        if pair in unsafePairs:

            st.error("🚫 Result: Unsafe Drug-Food Combination")

        elif pair in safePairs:

            st.success("✅ Result: Safe Drug-Food Combination")

        else:

            st.warning("⚠ Result: Interaction Information Not Available")

# ==========================
# TASTE PAGE
# ==========================

if option == "🍬 Taste Classification":

    st.markdown("""
    <h2 style='color:white;text-align:center'>
    👩‍⚕️ Taste Classification Analysis
    </h2>
    """, unsafe_allow_html=True)

    item = st.text_input(
    "🍽️ Enter Food Item"
)

    if st.button("🔍 Analyze Taste"):

        food = item.lower().strip()

        if food in sweetFoods:

            st.success("🍬 Taste Category: SWEET")

        elif food in sourFoods:

            st.success("🍋 Taste Category: SOUR")

        elif food in bitterFoods:

            st.success("☕ Taste Category: BITTER")

        elif food in neutralFoods:

            st.success("🍚 Taste Category: NEUTRAL")

        else:

            st.warning(
                "⚠ TASTE DATA NOT AVAILABLE"
            )
# ==========================
# FOOTER
# ==========================

st.markdown("""
<hr style='margin-top:40px;'>

<div style='text-align:center;
            color:white;
            padding:15px;
            font-size:16px;'>

🩺 NUTRA AI SYSTEM <br>
AI-Powered Drug-Food Interaction & Taste Classification

</div>
""", unsafe_allow_html=True)