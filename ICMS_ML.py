import joblib
import pandas as pd
import re
import nltk
from nltk.stem import WordNetLemmatizer

# Load joblib files once at module level
Cat = joblib.load('Categories_ML.joblib')
Cat[-1] = 'xx.xx.xxx'

icms_dct = joblib.load('icms1_dictionnary.joblib') 
icms_dct['xx.xx.xxx'] = 'ICMS code not found \ ICMS code not found \ ICMS code not found'

accepted_words = joblib.load('accepted_words.joblib')
lst_stopwords = joblib.load('stopwords.joblib')

# Initialize once
lemmatizer = WordNetLemmatizer()

MAX_FEATURES = 6000

def utils_preprocess_text(text, lst_stopwords=None):
    """Preprocess text: lowercase, remove punctuation, tokenise, remove stopwords, lemmatise"""
    # Clean: lowercase, remove punctuation
    text = re.sub(r'[^\w\s]', '', str(text).lower().strip())
    
    # Remove words with 1-2 characters
    text = re.sub(r'\W*\b\w{1,2}\b', '', text)
    
    # Tokenise
    words = text.split()
    
    # Remove stopwords
    if lst_stopwords:
        words = [word for word in words if word not in lst_stopwords]
    
    # Lemmatise
    words = [lemmatizer.lemmatize(word) for word in words]
    
    return " ".join(words)

def clean_text_data(text_series):
    """Clean text data: remove prefixes, digits, punctuation, extra whitespace"""
    # Remove text before "|" character
    text_split = text_series.str.split("|")
    text_clean = text_split.apply(lambda x: x[1] if len(x) > 1 else x[0])
    
    # Remove digits and words containing digits
    text_clean = text_clean.apply(lambda x: re.sub(r"\w*\d\w*", "", x))
    
    # Remove punctuation
    text_clean = text_clean.apply(lambda x: re.sub(r"[^\w\s]", "", x))
    
    # Remove extra whitespace
    text_clean = text_clean.apply(lambda x: re.sub(r'\s+', ' ', x).strip())
    
    return text_clean

def format_result(name, code, desc):
    """Format prediction result into structured response"""
    parts = code.split('.')
    desc_parts = [x.strip() for x in desc.split('\\')]
    
    return {
        'success': 'true',
        'Message': name,
        'ICMS': code,
        'Description': desc,
        'R2': parts[0],
        'R3': parts[1],
        'R4': parts[2],
        'Desc2': desc_parts[0],
        'Desc3': desc_parts[1],
        'Desc4': desc_parts[2]
    }

def predict(names, clf):
    """Predict ICMS codes for product names"""
    if isinstance(names, str):
        names = [names]
    
    # Create dataframe
    df = pd.DataFrame({'text': names})
    
    # Preprocess
    df['preprocessed'] = df['text'].apply(
        lambda x: utils_preprocess_text(x, lst_stopwords=lst_stopwords)
    )
    df['cleaned'] = clean_text_data(df['preprocessed'])
    
    # Vectorise
    from sklearn.feature_extraction.text import CountVectorizer
    vectorizer = CountVectorizer(
        max_features=MAX_FEATURES,
        strip_accents='ascii',
        vocabulary=accepted_words
    )
    X = vectorizer.fit_transform(df['cleaned']).toarray()
    
    # Predict
    y_pred = clf.predict(X)
    
    # Map predictions to codes and descriptions
    codes = [Cat[pred] for pred in y_pred]
    descriptions = [icms_dct[code] for code in codes]
    
    # Format results
    results = [
        format_result(names[i], codes[i], descriptions[i]) 
        for i in range(len(names))
    ]
    
    return results