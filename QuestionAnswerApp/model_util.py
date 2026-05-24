import os
import pickle
import numpy as np
import random
import joblib

from django.conf import settings

from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences

# BASE DIRECTORY
BASE_DIR = settings.BASE_DIR

model = None
tokenizer = None
label_encoder = None
responses = None
classifier = None
label_encoderml = None
responseml = None
max_len = 20
CONFIDENCE_THRESHOLD = 0.15

FALLBACKS = [
    "I'm not sure I understood. Please ask about admission, fees, exams, placements, hostel, or other college topics.",
    "Could you rephrase your question? I can help with admission process, fee structure, exam schedule, or placement statistics.",
    "Please ask me about college-related topics like admission, fees, exams, hostel, or placements."
]

# MODEL PATHS
MODEL_PATH = os.path.join(BASE_DIR,"QuestionAnswerApp","ml_models","chat_model.h5")

TOKENIZER_PATH = os.path.join(BASE_DIR,"QuestionAnswerApp","ml_models","tokenizer.pkl")

LABEL_PATH = os.path.join(BASE_DIR,"QuestionAnswerApp","ml_models","label_encoder.pkl")

RESP_PATH = os.path.join(BASE_DIR,"QuestionAnswerApp","ml_models","responses.pkl")

MAXLEN_PATH = os.path.join(BASE_DIR,"QuestionAnswerApp","ml_models","max_len.pkl")

CLASSIFIER_PATH = os.path.join(BASE_DIR,"QuestionAnswerApp","ml_models","classifier.pkl")

RESP_ML_PATH = os.path.join(BASE_DIR,"QuestionAnswerApp","ml_models","responsesml.pkl")

LABEL_ML_PATH = os.path.join(BASE_DIR,"QuestionAnswerApp","ml_models","label_encoderml.pkl")

# LOAD MODEL
try:

    model = load_model(MODEL_PATH)

    classifier = joblib.load(CLASSIFIER_PATH)

    with open(TOKENIZER_PATH, "rb") as f:
        tokenizer = pickle.load(f)

    with open(LABEL_PATH, "rb") as f:
        label_encoder = pickle.load(f)

    with open(RESP_PATH, "rb") as f:
        responses = pickle.load(f)

    with open(MAXLEN_PATH, "rb") as f:
        max_len = pickle.load(f)

    with open(LABEL_ML_PATH, "rb") as f:
        label_encoderml = pickle.load(f)

    with open(RESP_ML_PATH, "rb") as f:
        responseml = pickle.load(f)

    print("✅ Chatbot model loaded successfully")

except Exception as e:

    print("❌ Error loading chatbot model:")
    print(e)

# GET ANSWER
def get_answer(text):

    global tokenizer, model, label_encoder, responses, max_len

    if tokenizer is None or model is None:
        return "⚠️ Chatbot not loaded properly."

    seq = tokenizer.texts_to_sequences([text])

    padded = pad_sequences(seq, maxlen=max_len, truncating="post")

    result = model.predict(padded, verbose=0)

    tag_index = np.argmax(result)

    tag = label_encoder.inverse_transform([tag_index])[0]

    return random.choice(responses.get(tag, ["I don't know"]))

def get_chat_answer(text):
    global classifier, label_encoderml, responseml

    probs = classifier.predict_proba([text.lower()])[0]
    confidence = np.max(probs)
    predicted_index = np.argmax(probs)
    if confidence < CONFIDENCE_THRESHOLD:
        #print(f"Tag: UNKNOWN (low confidence)")
        return random.choice(FALLBACKS)

    tag = label_encoderml.inverse_transform([predicted_index])[0]

    if tag in responseml:
        return random.choice(responseml[tag])
    return random.choice(FALLBACKS)
