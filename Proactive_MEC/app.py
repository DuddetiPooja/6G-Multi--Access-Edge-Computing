from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import random
import math
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///mec_survey.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# --- Database Models ---

class EdgeNode(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    node_type = db.Column(db.String(50))  # Terrestrial or Non-Terrestrial
    status = db.Column(db.String(20), default="Active")
    cpu_load = db.Column(db.Float)
    latency = db.Column(db.Float)

class TransactionLedger(db.Model):
    """Simulates the Lightweight DAG Ledger"""
    id = db.Column(db.Integer, primary_key=True)
    edge_node_id = db.Column(db.Integer)
    action = db.Column(db.String(100))
    dag_hash = db.Column(db.String(128)) # Simulated hash linkage
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

# --- Core Algorithms (Simulated Logic) ---

def mobility_prediction_algorithm(user_id):
    """
    Algorithm 1: MPA (Simulated LSTM output)
    Predicts spatial movement for the next 5 seconds.
    """
    prediction = {
        "current_coord": (random.uniform(0, 100), random.uniform(0, 100)),
        "predicted_coord": (random.uniform(0, 100), random.uniform(0, 100)),
        "target_node": random.choice(["BS-Node-A", "LEO-Satellite-X"])
    }
    return prediction

def resource_allocation_optimization(load):
    """
    Algorithm 2: Optimization
    Decides between Terrestrial vs Non-Terrestrial nodes based on load.
    """
    if load > 80:
        return "Scale to LEO Satellite (Non-Terrestrial)"
    return "Optimize Local Terrestrial Slice"

def dag_consensus_log(node_id, action):
    """
    Algorithm 3: Lightweight Consensus
    Logs action to the DAG ledger.
    """
    prev_hash = "0x" + str(random.getrandbits(64))
    entry = TransactionLedger(edge_node_id=node_id, action=action, dag_hash=prev_hash)
    db.session.add(entry)
    db.session.commit()

# --- Routes ---

#@app.before_first_request
def create_tables():
    db.create_all()

@app.route('/')
def dashboard():
    return render_template('index.html')

@app.route('/api/predict', methods=['POST'])
def predict():
    prediction = mobility_prediction_algorithm(1)
    
    # Save to History
    new_entry = MovementHistory(
        curr_x=prediction['current_coord'][0],
        curr_y=prediction['current_coord'][1],
        pred_x=prediction['predicted_coord'][0],
        pred_y=prediction['predicted_coord'][1],
        target=prediction['target_node']
    )
    db.session.add(new_entry)
    
    # Resource Decision & DAG Log
    decision = resource_allocation_optimization(random.uniform(20, 90))
    dag_consensus_log(101, f"Predicted Handoff to {prediction['target_node']}")
    
    db.session.commit()
    
    return jsonify({
        "status": "Success",
        "movement": prediction,
        "decision": decision
    })
# Remove or comment out the old block:
# @app.before_first_request
# def create_tables():
#     db.create_all()
def mobility_prediction_algorithm(user_id):
    """
    Refined Algorithm 1: MPA
    Simulates spatial-temporal prediction for 6G environments.
    """
    # Current simulated position (x, y)
    curr_x, curr_y = random.uniform(10, 50), random.uniform(10, 50)
    
    # Simulate velocity (m/s) and direction
    velocity = random.uniform(5, 15) # Typical urban vehicle speed
    angle = random.uniform(0, 2 * math.pi)
    
    # Predict position in 5 seconds: d = v * t
    # Added a small 'uncertainty' factor to mimic LSTM error margins
    uncertainty = random.uniform(0.9, 1.1)
    pred_x = curr_x + (velocity * 5 * math.cos(angle)) * uncertainty
    pred_y = curr_y + (velocity * 5 * math.sin(angle)) * uncertainty

    # Determine if we should hand off to a LEO Satellite (Non-Terrestrial)
    # If predicted coordinate is outside 'Terrestrial Cell' range (0-100)
    target = "BS-Node-Alpha"
    if pred_x > 80 or pred_y > 80 or pred_x < 0 or pred_y < 0:
        target = "LEO-Satellite-Starlink-Gen3"

    return {
        "current_coord": (round(curr_x, 2), round(curr_y, 2)),
        "predicted_coord": (round(pred_x, 2), round(pred_y, 2)),
        "target_node": target,
        "velocity": f"{round(velocity, 2)} m/s"
    }

class MovementHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    curr_x = db.Column(db.Float)
    curr_y = db.Column(db.Float)
    pred_x = db.Column(db.Float)
    pred_y = db.Column(db.Float)
    target = db.Column(db.String(50))

if __name__ == '__main__':
    # New way to initialize the database in Flask 3.x
    with app.app_context():
        db.create_all()
        print("MEC Database & DAG Ledger Initialized.")
        
    import os
app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))