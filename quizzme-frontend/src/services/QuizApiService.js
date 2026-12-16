import axios from "axios";

const instance = axios.create({
	baseURL: `${import.meta.env.VITE_API_URL}`,
  json: true
});

export default {
  async call(method, resource, data = null, token = null) {
    var headers = {
      "Content-Type": "application/json",
    };
    if (token != null) {
      headers.authorization = "Bearer " + token;
    }

    return instance({
      method,
      headers: headers,
      url: resource,
      data,
    })
      .then((response) => {
        return { status: response.status, data: response.data };
      })
      .catch((error) => {
        console.error(error);
      });
  },
  getQuizInfo() {
    return this.call("get", "/quiz-info");
  },
  getQuestion(position) {
    return this.call("get", "/questions?position=" + position);
  },
  submitParticipation(data) {
    return this.call("post", "/participations", data);
  },
  login(password) {
    return this.call("post", "/login", { password });
  },
  createQuestion(token, data) {
    return this.call("post", "/questions", data, token);
  },
  updateQuestion(token, questionId, data) {
    return this.call("put", "/questions/" + questionId, data, token);
  },
  deleteQuestion(token, questionId) {
    return this.call("delete", "/questions/" + questionId, null, token);
  },
  getQuestionById(questionId) {
    return this.call("get", "/questions/" + questionId);
  }
};