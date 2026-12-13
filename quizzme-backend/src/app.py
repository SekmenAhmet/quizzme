from flask import Flask, request
from config import config
from flask_cors import CORS

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "http://localhost:3000"}})


def not_implemented():
    return {"message": "Not implemented yet"}, 501


# ----- Endpoints publics -----

@app.route("/quiz-info", methods=["GET"])
def get_quiz_info():
    # Get quiz info and past scores
    return {
            'size': len(SAMPLE_QUESTIONS),
            'scores':[
                {'playerName':'Ilo','score':67,'date':'10/12/2026'},
                {'playerName':'Ahmet','score':69,'date':'10/12/2026'}
            ]
        }
            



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
    # Submit player's quiz answers
    return not_implemented()


@app.route("/login", methods=["POST"])
def login():
    # Login as admin
    return not_implemented()


# ----- Endpoints d'administration (authentifiés) -----

@app.route("/questions", methods=["POST"])
def create_question():
    # Create new question
    return not_implemented()


@app.route("/questions/<questionId>", methods=["PUT"])
def update_question(questionId):
    # Update one question
    return not_implemented()


@app.route("/questions/<questionId>", methods=["DELETE"])
def delete_question(questionId):
    # Delete one question
    return not_implemented()


@app.route("/questions/all", methods=["DELETE"])
def delete_all_questions():
    # Delete all questions
    return not_implemented()


@app.route("/participations/all", methods=["DELETE"])
def delete_all_participations():
    # Delete all participations
    return not_implemented()


if "__main__" == __name__:
    app.run(host="0.0.0.0", port=config["PORT"])
