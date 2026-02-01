# 🍷 Wine Quality Predictor

An AI-powered **Streamlit web application** that predicts the quality of wine based on its **chemical composition**. The app uses a trained machine learning model along with feature scaling to classify wine quality as **Low**, **Medium**, or **High** — wrapped in a premium glassmorphism UI.

---

##  Features

*  Predicts wine quality score using ML
*  Takes 11 chemical input parameters
*  Uses a pre-trained model with a scaler
*  Premium UI with glass effect & background image
*  Built with Streamlit for fast deployment

---

##  Machine Learning Details

* **Model**: Pre-trained regression/classification model (Pickle file)
* **Scaler**: StandardScaler (Pickle file)
* **Prediction Output**:

  * `≤ 4` → Low Quality
  * `5–6` → Medium Quality
  * `≥ 7` → High Quality

---

## 📁 Project Structure

```
Wine-Quality-Predictor/
│
├── app.py                     # Main Streamlit application
├── finalized_model.sav        # Trained ML model
├── scaler_model.sav           # Feature scaler
├── wine img.jpg               # Background image
├── requirements.txt           # Python dependencies
└── README.md                  # Project documentation
```

---

##  Installation & Setup

### 1️ Clone the Repository

```bash
git clone https://github.com/your-username/wine-quality-predictor.git
cd wine-quality-predictor
```

### 2️⃣ Create Virtual Environment (Optional but Recommended)

```bash
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Run the Application

```bash
streamlit run app.py
```

The app will open automatically in your browser.

---

##  Input Parameters

The model requires the following chemical properties:

* Fixed Acidity
* Volatile Acidity
* Citric Acid
* Residual Sugar
* Chlorides
* Free Sulfur Dioxide
* Total Sulfur Dioxide
* Density
* pH Level
* Sulphates
* Alcohol (%)

---

## 🖥️ UI Preview

* Glassmorphism card layout
* Gradient prediction button
* Color-coded result box:

  * 🔴 Low Quality
  * 🟠 Medium Quality
  * 🟢 High Quality

---

##  Requirements

Example `requirements.txt`:

```
streamlit
numpy
scikit-learn
pickle-mixin
```

---

##  Notes

* Ensure all `.sav` and image files are in the **same directory** as `app.py`.
* Background image path is hardcoded as:

  ```python
  set_bg_image("wine img.jpg")
  ```
* Do **not rename** files unless you update the code accordingly.

---

##  Author

**G. Sri Lakshmi**
