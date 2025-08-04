from flask import Flask, render_template, request, jsonify
from core.external.external import get_auto, update_auto
from core.config.config import new

config = new()
app = Flask(__name__)

BRANDS = {
    "Ауди": ["A1", "A3", "Q5", "Q7"],
    "Volvo": ["XC60", "XC90", "V40", "C30"],
    "Lada": ["Vesta", "Granta", "Aura", "Priora"]
}

current_value = {"brand": "", "model": ""}

@app.route('/')
def index():
    auto = get_auto()
    current_value["brand"] = auto[0]
    current_value["model"] = auto[1]
    return render_template('index.html', brands=BRANDS, current=current_value)

@app.route('/get_current')
def get_current():
    return jsonify(current_value)

@app.route('/update', methods=['POST'])
def update():
    data = request.json
    brand = data.get("brand")
    model = data.get("model")
    if brand in BRANDS and model in BRANDS[brand]:
        current_value.update({"brand": brand, "model": model})
        try:
            update_auto(brand, model)
        except Exception as e:
            return jsonify({"error": str(e)}), 500
        return jsonify({"success": True, "current": current_value})
    return jsonify({"error": "Invalid selection"}), 400

if __name__ == '__main__':
    app.run(host=config.APP_HOST, port=config.APP_PORT)
