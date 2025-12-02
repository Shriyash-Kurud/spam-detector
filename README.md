# Spam Detector - Full Website

## Setup
1. Clone project
2. Create virtualenv and activate:
   python -m venv venv
   source venv/bin/activate   # Linux/Mac
   venv\Scripts\activate      # Windows

3. Install requirements:
   pip install -r requirements.txt

4. Download dataset:
   - Place `SMSSpamCollection` in model_training/

5. Train model:
   cd model_training
   python train_model.py

6. Run the app:
   cd ../app
   python app.py

Open http://localhost:5000
