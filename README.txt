HOUSE RENT PREDICTION WEBSITE

1. From your Jupyter notebook save the final model:
   joblib.dump(lr_model, "house_rent_prediction_model.pkl")

2. Put house_rent_prediction_model.pkl beside app.py.

3. Install:
   pip install -r requirements.txt

4. Run:
   python app.py

5. Open:
   http://127.0.0.1:5000

The website sends exactly the 13 columns expected by your trained pipeline:
BHK, Size, Area Type, Area Locality, City, Furnishing Status,
Tenant Preferred, Bathroom, Point of Contact, Post_Year,
Post_Month, Current_Floor, Total_Floors.
