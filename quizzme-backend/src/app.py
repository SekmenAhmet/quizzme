from flask import Flask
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
            'size': 0,
            'scores':[
                {'playerName':'Ilo','score':67,'date':'10/12/2026'},
                {'playerName':'Ahmet','score':69,'date':'10/12/2026'}
            ]
        }
            



@app.route("/questions/<questionId>", methods=["GET"])
def get_question_by_id(questionId):
    # Get question by id
    return not_implemented()


@app.route("/questions", methods=["GET"])
def get_question_by_position():
    # Get question by position (?position={position})
    return not_implemented()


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
