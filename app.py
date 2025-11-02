from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# --- Simple Rule-Based Chatbot Logic ---
def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I assist you today?"
    elif "your name" in user_input or "yourname" in user_input:
        return "I’m UniBot — your friendly AI chatbot for university queries!"
    elif "how are you" in user_input:
        return "I’m doing great, thank you! How about you?"
    elif "courses" in user_input:
        return "We offer B.Tech, BCA, MCA, and AI/ML specialization courses."
    elif "bye" in user_input:
        return "Goodbye! Have a great day!"
    else:
        return "Sorry, I didn’t understand that. Please try again."

# --- Flask Routes ---
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def get_bot_response():
    user_input = request.form["msg"]
    response = chatbot_response(user_input)
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)
