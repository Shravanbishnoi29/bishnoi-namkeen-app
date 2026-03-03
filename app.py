import streamlit as st
import pandas as pd

# पेज सेटअप
st.set_page_config(page_title="BISHNOI Udhyog Inventory", layout="wide")

st.title("🥘 BISHNOI Udhyog - एडवांस स्टॉक मैनेजमेंट")
st.write("Gkg नमकीन भुजिया और अन्य प्रोडक्ट्स")

# अलग-अलग प्रोडक्ट्स का शुरुआती स्टॉक
if 'inventory' not in st.session_state:
    st.session_state.inventory = {
        "बीकानेरी भुजिया": 500,
        "मसाला मूँगफली": 200,
        "शाही मिक्सचर": 150,
        "सादा नमकीन": 300
    }

# --- डैशबोर्ड (स्टॉक की स्थिति) ---
st.subheader("📊 वर्तमान स्टॉक की स्थिति")
cols = st.columns(len(st.session_state.inventory))

for i, (item, qty) in enumerate(st.session_state.inventory.items()):
    cols[i].metric(label=item, value=f"{qty} kg")

st.divider()

# --- एंट्री सेक्शन ---
col1, col2 = st.columns(2)

with col1:
    st.subheader("📝 नई एंट्री दर्ज करें")
    product = st.selectbox("प्रोडक्ट चुनें:", list(st.session_state.inventory.keys()))
    action = st.radio("काम चुनें:", ["बिक्री (Sales Out)", "उत्पादन (Production In)"])
    amount = st.number_input("मात्रा (kg) दर्ज करें:", min_value=0.0, step=1.0)

    if st.button("अपडेट करें"):
        if action == "बिक्री (Sales Out)":
            if st.session_state.inventory[product] >= amount:
                st.session_state.inventory[product] -= amount
                st.success(f"✅ {product} की {amount} kg बिक्री दर्ज हुई।")
            else:
                st.error("❌ पर्याप्त स्टॉक नहीं है!")
        else:
            st.session_state.inventory[product] += amount
            st.info(f"✅ {product} का {amount} kg नया स्टॉक जोड़ा गया।")

with col2:
    st.subheader("📈 स्टॉक समरी (Table)")
    # डेटा को टेबल के रूप में दिखाना
    df = pd.DataFrame(list(st.session_state.inventory.items()), columns=['प्रोडक्ट नाम', 'बचा हुआ स्टॉक (kg)'])
    st.table(df)

# फुटर
st.write("---")
st.caption("BISHNOI Udhyog - बीकानेर | डिजिटल स्टॉक रजिस्टर")