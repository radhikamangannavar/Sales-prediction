from flask import Flask, render_template, request
from model import predict

app = Flask(__name__)

# Home route
@app.route('/')
def home():
    return render_template('index.html')

# Prediction route
@app.route('/predict', methods=['POST'])
def get_prediction():
    temp = float(request.form['temp'])

    # ❄️ Real-world condition
    if temp < 0:
        return render_template(
            'index.html',
            prediction=0,
            insight="Temperature too low ❄️ - Ice cream demand is negligible",
            temp=temp
        )

    result = round(predict(temp), 2)

    if result < 40:
        insight = "Low Demand 📉"
    elif result < 120:
        insight = "Moderate Demand 📈"
    else:
        insight = "High Demand 🚀"

    return render_template('index.html', prediction=result, insight=insight, temp=temp)

# Run app
if __name__ == '__main__':
    app.run(debug=True)