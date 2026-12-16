from flask import Flask, request
from config import config
from flask_cors import CORS
import hashlib

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "http://localhost:3000"}})

ADMIN_PASSWORD = "iloveflask"
ADMIN_TOKEN = hashlib.sha256(ADMIN_PASSWORD.encode()).hexdigest()

SAMPLE_QUESTIONS = [
    {
        "title": "Quelle est la capitale de la France ?",
        "image": None,
        "position": 1,
        "possibleAnswers": [
            {"text": "Lyon", "isCorrect": False},
            {"text": "Paris", "isCorrect": True},
            {"text": "Marseille", "isCorrect": False},
            {"text": "Toulouse", "isCorrect": False}
        ]
    },
    {
        "title": "Quel langage utilise Flask ?",
        "image": None,
        "position": 2,
        "possibleAnswers": [
            {"text": "JavaScript", "isCorrect": False},
            {"text": "Python", "isCorrect": True},
            {"text": "Java", "isCorrect": False},
            {"text": "Ruby", "isCorrect": False}
        ]
    },
    {
        "title": "Combien de bits dans un octet ?",
        "image": None,
        "position": 3,
        "possibleAnswers": [
            {"text": "4", "isCorrect": False},
            {"text": "16", "isCorrect": False},
            {"text": "8", "isCorrect": True},
            {"text": "2", "isCorrect": False}
        ]
    },
    {
        "title": "Que signifie HTML ?",
        "image": None,
        "position": 4,
        "possibleAnswers": [
            {"text": "HyperText Markup Language", "isCorrect": True},
            {"text": "High Tech Modern Language", "isCorrect": False},
            {"text": "Home Tool Markup Language", "isCorrect": False},
            {"text": "Hyper Transfer Markup Language", "isCorrect": False}
        ]
    },
    {
        "title": "Quel port HTTP par defaut ?",
        "image": None,
        "position": 5,
        "possibleAnswers": [
            {"text": "443", "isCorrect": False},
            {"text": "8080", "isCorrect": False},
            {"text": "3000", "isCorrect": False},
            {"text": "80", "isCorrect": True}
        ]
    },
]

SAMPLE_PARTICIPATIONS = [
    {"playerName": "Ilo", "score": 4, "date": "10/12/2026"},
    {"playerName": "Ahmet", "score": 3, "date": "10/12/2026"},
]


def check_admin_token():
    auth = request.headers.get("Authorization", "")
    if not auth.startswith("Bearer "):
        return False
    return auth[7:] == ADMIN_TOKEN


# ----- Endpoints publics -----

@app.route("/quiz-info", methods=["GET"])
def get_quiz_info():
    sorted_scores = sorted(SAMPLE_PARTICIPATIONS, key=lambda x: x["score"], reverse=True)
    return {
        "size": len(SAMPLE_QUESTIONS),
        "scores": sorted_scores
    }


@app.route("/questions/<questionId>", methods=["GET"])
def get_question_by_id(questionId):
    qid = int(questionId)
    for q in SAMPLE_QUESTIONS:
        if q["position"] == qid:
            return q
    return {"message": "Question not found"}, 404


@app.route("/questions", methods=["GET"])
def get_question_by_position():
    position = request.args.get("position", type=int)
    if position is None:
        return {"message": "Missing position parameter"}, 400
    for q in SAMPLE_QUESTIONS:
        if q["position"] == position:
            return q
    return {"message": "Question not found"}, 404


@app.route("/participations", methods=["POST"])
def submit_participation():
    data = request.get_json()
    player_name = data.get("playerName", "Anonyme")
    answers = data.get("answers", [])

    score = 0
    for i, answer_index in enumerate(answers):
        if i < len(SAMPLE_QUESTIONS):
            correct_index = next(
                (j + 1 for j, a in enumerate(SAMPLE_QUESTIONS[i]["possibleAnswers"]) if a["isCorrect"]),
                None
            )
            if answer_index == correct_index:
                score += 1

    from datetime import datetime
    participation = {
        "playerName": player_name,
        "score": score,
        "date": datetime.now().strftime("%d/%m/%Y")
    }
    SAMPLE_PARTICIPATIONS.append(participation)

    return {"playerName": player_name, "score": score}


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    password = data.get("password", "")
    if password == ADMIN_PASSWORD:
        return {"token": ADMIN_TOKEN}
    return {"message": "Unauthorized"}, 401


# ----- Endpoints d'administration (authentifiés) -----

@app.route("/questions", methods=["POST"])
def create_question():
    if not check_admin_token():
        return {"message": "Unauthorized"}, 401
    data = request.get_json()
    SAMPLE_QUESTIONS.append(data)
    return data, 201


@app.route("/questions/<questionId>", methods=["PUT"])
def update_question(questionId):
    if not check_admin_token():
        return {"message": "Unauthorized"}, 401
    qid = int(questionId)
    data = request.get_json()
    for i, q in enumerate(SAMPLE_QUESTIONS):
        if q["position"] == qid:
            SAMPLE_QUESTIONS[i] = data
            return data
    return {"message": "Question not found"}, 404


@app.route("/questions/<questionId>", methods=["DELETE"])
def delete_question(questionId):
    if not check_admin_token():
        return {"message": "Unauthorized"}, 401
    qid = int(questionId)
    for i, q in enumerate(SAMPLE_QUESTIONS):
        if q["position"] == qid:
            SAMPLE_QUESTIONS.pop(i)
            return "", 204
    return {"message": "Question not found"}, 404


@app.route("/questions/all", methods=["DELETE"])
def delete_all_questions():
    if not check_admin_token():
        return {"message": "Unauthorized"}, 401
    SAMPLE_QUESTIONS.clear()
    return "", 204


@app.route("/participations/all", methods=["DELETE"])
def delete_all_participations():
    if not check_admin_token():
        return {"message": "Unauthorized"}, 401
    SAMPLE_PARTICIPATIONS.clear()
    return "", 204


if "__main__" == __name__:
    app.run(host="0.0.0.0", port=config["PORT"])
