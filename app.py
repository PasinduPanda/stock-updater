from flask import Flask, render_template, request, redirect, url_for
import pandas as pd

app = Flask(__name__)

# Load the inventory data
def load_inventory():
    return pd.read_csv('cleaned_inventory.csv')

# Save the inventory data
def save_inventory(df):
    df.to_csv('cleaned_inventory.csv', index=False)

@app.route('/')
def index():
    inventory_df = load_inventory()
    inventory = inventory_df.to_dict('records')
    return render_template('index.html', inventory=inventory)

@app.route('/update', methods=['POST'])
def update():
    sku = request.form['sku']
    new_stock = int(request.form['stock'])

    inventory_df = load_inventory()
    inventory_df.loc[inventory_df['Warehouse SKU'] == sku, 'Available Products Volume'] = new_stock
    save_inventory(inventory_df)

    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)