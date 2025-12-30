from flask import Flask, request, jsonify
from langgraph_workflow import app as workflow_app

app = Flask(__name__)

# ---------------- Routes ----------------

@app.route("/run", methods=["POST"])
def run_workflow():
    """
    Expects JSON:
    {
        "candidate": "Alice",
        "slot_time": "10:00 AM"
    }
    """
    data = request.json
    if not data:
        return jsonify({"error": "No input provided"}), 400

    candidate = data.get("candidate", "")
    slot_time = data.get("slot_time", "")

    state = {
        "candidate": candidate,
        "slot_time": slot_time,
        "response": ""
    }

    try:
        result = workflow_app.invoke(state)
        return jsonify({"response": result["response"]})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/")
def index():
    return "Interview Slot Manager API is running."

# ---------------- Run Server ----------------
if __name__ == "__main__":
    app.run(debug=True, port=5000)