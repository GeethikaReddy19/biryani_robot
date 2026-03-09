from flask import Flask, render_template, request, jsonify, send_from_directory, url_for
from threading import Thread
import time, uuid, os

app = Flask(__name__)
orders = {}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/order', methods=['POST'])
def order():
    data = request.get_json()
    oid = str(uuid.uuid4())
    orders[oid] = 'Received: Preparing your ' + data['item']
    Thread(target=prepare, args=(oid, data['item'])).start()
    return jsonify({'order_id': oid, 'status': orders[oid]})

@app.route('/status/<oid>')
def status(oid):
    return jsonify({'status': orders.get(oid, 'Order not found')})

def prepare(oid, item):
    time.sleep(5)
    orders[oid] = f'{item.capitalize()} Biryani is Ready!'

# 🍪 Favicon route to prevent 404:
@app.route('/favicon.ico')
def favicon():
    return send_from_directory(os.path.join(app.root_path, 'static'),
                               'favicon.ico',
                               mimetype='image/vnd.microsoft.icon')

if __name__ == '__main__':
    app.run(debug=True)

