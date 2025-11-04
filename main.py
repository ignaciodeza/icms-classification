from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import ICMS_ML
import re
import nltk

app = Flask(__name__)
CORS(app)

# Set NLTK data path
nltk.data.path.append('./nltk_data')

# Load model and data once at startup
clf = joblib.load('Random_Forests_trained_model.joblib.gz')
icms = joblib.load('icms1_dictionnary.joblib')

def checkCode(c):
    '''Check if the ICMS code is valid'''
    pattern = re.compile(r'^[123]\.0\d\.[01]\d0$')
    if pattern.match(c):
        return c
    
    code = c.split(".")
    if len(code) != 3:
        return False
    
    # Validate first part
    if code[0] not in ['1', '2', '3']:
        return False
    
    # Validate second part
    try:
        tmp = int(code[1])
        if tmp < 10:
            code[1] = f"0{tmp}"
        else:
            return False
    except ValueError:
        return False
    
    # Validate third part
    try:
        tmp = int(code[2])
        if tmp > 190 or tmp % 10 != 0:
            return False
        code[2] = f"0{tmp}" if tmp >= 10 else f"00{tmp}"
    except ValueError:
        return False
    
    return '.'.join(code)

def format_description(code, desc):
    '''Format ICMS code and description into response'''
    parts = code.split('.')
    desc_parts = [x.strip() for x in desc.split('\\')]
    
    return {
        'success': 'true',
        'ICMS': code,
        'Description': desc,
        'R2': parts[0],
        'R3': parts[1],
        'R4': parts[2],
        'Desc2': desc_parts[0],
        'Desc3': desc_parts[1],
        'Desc4': desc_parts[2]
    }

@app.route('/', methods=['GET'])
def test():
    return jsonify({'success': 'true', 'response': 'API working correctly'})

@app.route('/desc/<code>', methods=['GET'])
def get_desc_from_code_get(code):
    '''Get the ICMS description from the code'''
    validated_code = checkCode(code)
    
    if not validated_code:
        return jsonify({'success': 'false', 'response_code': '400', 'error': 'Invalid code format'}), 400
    
    desc = icms.get(validated_code)
    if not desc:
        return jsonify({'success': 'false', 'response_code': '404', 'error': 'Code not found'}), 404
    
    return jsonify(format_description(validated_code, desc))

@app.route('/desc/', methods=['POST'])
def get_desc_from_code():
    '''Get ICMS descriptions from codes (batch)'''
    data = request.get_json()
    
    if not data:
        return jsonify({'success': 'false', 'error': 'No JSON data provided'}), 400
    
    codes = data.get('code', [])
    if isinstance(codes, str):
        codes = [codes]
    
    descriptions = []
    for c in codes:
        validated_code = checkCode(c)
        if not validated_code:
            descriptions.append({'success': 'false', 'response_code': '400', 'text': c, 'error': 'Invalid format'})
            continue
        
        desc = icms.get(validated_code)
        if not desc:
            descriptions.append({'success': 'false', 'response_code': '404', 'text': c, 'error': 'Not found'})
            continue
        
        descriptions.append(format_description(validated_code, desc))
    
    return jsonify({'descriptions': descriptions})

@app.route('/icms/', methods=['POST'])
def classify():
    '''Classify product names into ICMS codes'''
    data = request.get_json()
    
    if not data:
        return jsonify({'success': 'false', 'error': 'No JSON data provided'}), 400
    
    names = data.get('name', [])
    if isinstance(names, str):
        names = [names]
    
    if len(names) > 1000:
        return jsonify({'success': 'false', 'error': 'Maximum 1000 names per request'}), 400
    
    if not names:
        return jsonify({'success': 'false', 'error': 'No names provided'}), 400
    
    classification = ICMS_ML.predict(names, clf)
    return jsonify({'classification': classification})

if __name__ == '__main__':
    app.run(host='localhost', port=8000, debug=True)