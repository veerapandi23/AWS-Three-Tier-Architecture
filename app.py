from flask import Flask, request, jsonify
import pymysql
import os 
app = Flask(__name__)
 
DB_CONFIG = DB_CONFIG = {
    'host': os.environ['DB_HOST'],
    'user': os.environ['DB_USER'],
    'password': os.environ['DB_PASSWORD'],
    'db': 'feedbackdb',
    'port': 3306,
    'ssl_ca': './global-bundle.pem',
    'ssl_verify_cert': True,
    'ssl_verify_identity': True,
    'cursorclass': pymysql.cursors.DictCursor
}
 
@app.route('/')
def health():
    return jsonify({'status': 'Flask is running'})
 
@app.route('/submit', methods=['POST'])
def submit():
    data = request.get_json()
    conn = pymysql.connect(**DB_CONFIG)
    with conn.cursor() as cur:
        cur.execute(
            'INSERT INTO feedback (name, email, feedback) VALUES (%s, %s, %s)',
            (data['name'], data['email'], data['feedback'])
        )
    conn.commit()
    conn.close()
    return jsonify({'message': 'Feedback submitted successfully!'})
 
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
