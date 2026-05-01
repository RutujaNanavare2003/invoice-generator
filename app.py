from flask import Flask, render_template, request, send_file
from invoice import generate_invoice
from datetime import datetime

app = Flask(__name__)

# ---------- HOME PAGE ----------
@app.route('/')
def home():
    return render_template('order.html')


# ---------- GENERATE INVOICE ----------
@app.route('/generate', methods=['POST'])
def generate():

    customer = {
        "name": request.form['name'],
        "email": request.form['email'],
        "address": request.form['address']
    }

    products = [
        {
            "name": request.form['product'],
            "quantity": int(request.form['quantity']),
            "price": int(request.form['price'])
        }
    ]

    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    filename = f"invoices/invoice_{customer['name']}_{timestamp}.pdf"

    generate_invoice(customer, products, filename)

    return render_template('success.html', file=filename)


# ---------- DOWNLOAD ----------
@app.route('/download/<path:filename>')
def download(filename):
    return send_file(filename, as_attachment=True)


# ---------- RUN APP ----------
if __name__ == '__main__':
    app.run(debug=True)