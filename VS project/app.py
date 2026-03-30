from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Mock land data for Dehradun
lands = [
    {
        'id': 1,
        'location': 'Rajpur Road',
        'size': '500 sqm',
        'price': '₹50,00,000',
        'description': 'Prime residential land near Rajpur Road, suitable for building a house.',
        'lat': 30.3180,
        'lon': 78.0322
    },
    {
        'id': 2,
        'location': 'Mussoorie Road',
        'size': '1000 sqm',
        'price': '₹1,00,00,000',
        'description': 'Commercial land on Mussoorie Road with high visibility.',
        'lat': 30.3741,
        'lon': 78.1300
    },
    {
        'id': 3,
        'location': 'Sahastradhara Road',
        'size': '300 sqm',
        'price': '₹30,00,000',
        'description': 'Scenic land near Sahastradhara, ideal for a resort.',
        'lat': 30.3801,
        'lon': 78.0978
    },
    {
        'id': 4,
        'location': 'Clement Town',
        'size': '800 sqm',
        'price': '₹80,00,000',
        'description': 'Residential plot in Clement Town, close to schools and markets.',
        'lat': 30.3420,
        'lon': 78.0820
    },
    {
        'id': 5,
        'location': 'Doiwala',
        'size': '2000 sqm',
        'price': '₹2,00,00,000',
        'description': 'Large agricultural land in Doiwala, suitable for farming or development.',
        'lat': 30.2675,
        'lon': 77.8852
    }
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        new_land = {
            'id': len(lands) + 1,
            'location': request.form['location'],
            'size': request.form['size'],
            'price': request.form['price'],
            'description': request.form['description'],
            'lat': float(request.form['lat']),
            'lon': float(request.form['lon'])
        }
        lands.append(new_land)
        return redirect('/')
    return render_template('add.html', lands=lands)

@app.route('/search', methods=['POST'])
def search():
    query = request.form.get('query', '').lower()
    results = [land for land in lands if query in land['location'].lower() or query in land['description'].lower()]
    return render_template('results.html', results=results, query=query)

if __name__ == '__main__':
    app.run(debug=True)