import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

# 1. Verilənlərin Hazırlanması (Sadə dataset)
data = [
    ("Bu film möhtəşəmdir", "positive"),
    ("Çox bəyəndim, əla iş", "positive"),
    ("Həyatım gözəlləşdi", "positive"),
    ("Pis gün keçirdim", "negative"),
    ("Bu yemək çox dadlıdır", "positive"),
    ("Xidmət bərbaddır", "negative"),
    ("Heç xoşuma gəlmədi", "negative"),
    ("Vaxt itkisi idi", "negative"),
    ("Məsləhət görmürəm", "negative"),
    ("Əla nəticə", "positive")
]

# Verilənləri cədvələ çeviririk
df = pd.DataFrame(data, columns=['text', 'label'])

# 2. Modelin Yaradılması (Pipeline)
# CountVectorizer: Mətni rəqəmlərə çevirir
# MultinomialNB: Mətni təsnif edir (Maşın öyrənməsi alqoritmi)
model = make_pipeline(CountVectorizer(), MultinomialNB())

# 3. Modelin Təlimi (Training)
print("Model öyrədilir...")
model.fit(df['text'], df['label'])
print("Model hazırdır! (Çıxmaq üçün 'q' yazın)")

# 4. İstifadəçidən soruşmaq
while True:
    user_input = input("\nCümlə yazın: ")
    if user_input.lower() == 'q':
        break
    
    # Proqnoz vermək
    prediction = model.predict([user_input])[0]
    print(f"Təxmin: {prediction.upper()}")