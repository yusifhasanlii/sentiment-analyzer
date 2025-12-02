Markdown

# 🧠 Sentiment Analysis CLI (Emosiya Analizatoru)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Scikit-Learn](https://img.shields.io/badge/Library-Scikit--Learn-orange)
![Status](https://img.shields.io/badge/Status-Educational-green)

Bu layihə, daxil edilən mətnin emosional tonunu (**Positive** və ya **Negative**) təyin edən Machine Learning modelidir. **AI Engineering** öyrənmə prosesimdə *Natural Language Processing (NLP)* və *Supervised Learning* anlayışlarını tətbiq etmək üçün hazırlanmışdır.

## 📂 Layihənin Strukturu

- `main.py` - Modelin təlimi və proqnozlaşdırma kodu.
- `requirements.txt` - Lazımi kitabxanaların siyahısı.
- `README.md` - Layihə haqqında məlumat.

## 🛠 İstifad olunan texnologiyalar

* **Python** - Əsas proqramlaşdırma dili.
* **Scikit-learn** - *Multinomial Naive Bayes* alqoritmi və *CountVectorizer* üçün.
* **Pandas** - Verilənlər bazasını (dataset) yaratmaq və idarə etmək üçün.

## 🚀 Necə işlətməli?

Layihəni kompyuterinizdə işlətmək üçün aşağıdakı addımları izləyin:

**1. Repozitoriyanı klonlayın (yükləyin):**
```bash
git clone [https://github.com/istifadeci_adin/sentiment-analyzer.git](https://github.com/istifadeci_adin/sentiment-analyzer.git)
cd sentiment-analyzer
2. Kitabxanaları quraşdırın:

Bash

pip install -r requirements.txt
3. Proqramı işə salın:

Bash

python main.py
📝 Nümunə (Example)
Proqram işə düşdükdən sonra cümlə daxil edin:

Plaintext

Model öyrədilir...
Model hazırdır! (Çıxmaq üçün 'q' yazın)

Cümlə yazın: Bu gün hava çox gözəldir
Təxmin: POSITIVE

Cümlə yazın: Xidmət bərbad idi
Təxmin: NEGATIVE
Bu layihə təhsil məqsədlidir.
