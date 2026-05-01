from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime
import random

def generate_invoice(customer, products, filename="invoice.pdf"):
    doc = SimpleDocTemplate(filename)
    elements = []

    styles = getSampleStyleSheet()

    # -------- Invoice Header --------
    invoice_number = f"INV-{random.randint(1000,9999)}"
    date = datetime.now().strftime("%d-%m-%Y")

    elements.append(Paragraph("<b>INVOICE</b>", styles['Title']))
    elements.append(Spacer(1, 10))

    elements.append(Paragraph(f"Invoice No: {invoice_number}", styles['Normal']))
    elements.append(Paragraph(f"Date: {date}", styles['Normal']))
    elements.append(Spacer(1, 20))

    # -------- Customer Details --------
    elements.append(Paragraph("<b>Customer Details</b>", styles['Heading2']))
    elements.append(Paragraph(f"Name: {customer['name']}", styles['Normal']))
    elements.append(Paragraph(f"Email: {customer['email']}", styles['Normal']))
    elements.append(Paragraph(f"Address: {customer['address']}", styles['Normal']))
    elements.append(Spacer(1, 20))

    # -------- Product Table --------
    data = [["Product", "Quantity", "Price", "Total"]]

    total_amount = 0

    for item in products:
        total = item['quantity'] * item['price']
        total_amount += total

        data.append([
            item['name'],
            item['quantity'],
            f"₹{item['price']}",
            f"₹{total}"
        ])

    # Add total row
    data.append(["", "", "Grand Total", f"₹{total_amount}"])

    table = Table(data)

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.grey),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),

        ('GRID', (0,0), (-1,-1), 1, colors.black),
        ('ALIGN', (1,1), (-1,-1), 'CENTER'),

        ('BACKGROUND', (0,-1), (-1,-1), colors.lightgrey),
    ]))

    elements.append(table)

    elements.append(Spacer(1, 20))
    elements.append(Paragraph("Thank you for your purchase!", styles['Normal']))

    # Build PDF
    doc.build(elements)

    print(f"Invoice generated: {filename}")


# -------- Example Data --------
customer_data = {
    "name": "Rutuja Nanavare",
    "email": "rutuja@email.com",
    "address": "Pune, Maharashtra, India"
}

products_data = [
    {"name": "Shovel", "quantity": 2, "price": 500},
    {"name": "Tractor Tool Kit", "quantity": 1, "price": 1500},
    {"name": "Water Pump", "quantity": 1, "price": 2500}
]

# -------- Generate Invoice --------
# generate_invoice(customer_data, products_data)