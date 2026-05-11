
from flask import Flask, render_template_string, request, redirect

app = Flask(__name__)

# Store quiz data
quizzes = []



@app.route('/')
def home():

    html = """

    <!DOCTYPE html>
    <html>

    <head>

        <title>Online Quiz Maker</title>

        <link rel="stylesheet"
        href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css">

    </head>

    <body class="container mt-5">

        <h1 class="text-center">
            🎯 Online Quiz Maker
        </h1>

        <div class="text-center mt-5">

            <a href="/create"
            class="btn btn-warning">
                Create Quiz
            </a>

            <a href="/quizzes"
            class="btn btn-primary">
                Take Quiz
            </a>

        </div>

    </body>

    </html>

    """

    return render_template_string(html)



@app.route('/create', methods=['GET', 'POST'])
def create():

    if request.method == 'POST':

        quiz = {
            "question": request.form['question'],
            "option1": request.form['option1'],
            "option2": request.form['option2'],
            "option3": request.form['option3'],
            "option4": request.form['option4'],
            "answer": request.form['answer']
        }

        quizzes.append(quiz)

        return redirect('/quizzes')

    html = """

    <!DOCTYPE html>
    <html>

    <head>

        <title>Create Quiz</title>

        <link rel="stylesheet"
        href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css">

    </head>

    <body class="container mt-5">

        <h2>Create Quiz</h2>

        <form method="POST">

            <input type="text"
            name="question"
            placeholder="Enter Question"
            class="form-control mb-3"
            required>

            <input type="text"
            name="option1"
            placeholder="Option 1"
            class="form-control mb-3"
            required>

            <input type="text"
            name="option2"
            placeholder="Option 2"
            class="form-control mb-3"
            required>

            <input type="text"
            name="option3"
            placeholder="Option 3"
            class="form-control mb-3"
            required>

            <input type="text"
            name="option4"
            placeholder="Option 4"
            class="form-control mb-3"
            required>

            <input type="text"
            name="answer"
            placeholder="Correct Answer"
            class="form-control mb-3"
            required>

            <button class="btn btn-success">
                Save Quiz
            </button>

        </form>

    </body>

    </html>

    """

    return render_template_string(html)



@app.route('/quizzes')
def quiz_list():

    html = """

    <!DOCTYPE html>
    <html>

    <head>

        <title>Quiz List</title>

        <link rel="stylesheet"
        href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css">

    </head>

    <body class="container mt-5">

        <h2>Available Quizzes</h2>

        {% for quiz in quizzes %}

        <div class="card p-3 mb-3">

            <h4>{{ quiz.question }}</h4>

            <form action="/result" method="POST">

                <input type="hidden"
                name="correct"
                value="{{ quiz.answer }}">

                <input type="radio"
                name="answer"
                value="{{ quiz.option1 }}">
                {{ quiz.option1 }}
                <br>

                <input type="radio"
                name="answer"
                value="{{ quiz.option2 }}">
                {{ quiz.option2 }}
                <br>

                <input type="radio"
                name="answer"
                value="{{ quiz.option3 }}">
                {{ quiz.option3 }}
                <br>

                <input type="radio"
                name="answer"
                value="{{ quiz.option4 }}">
                {{ quiz.option4 }}
                <br><br>

                <button class="btn btn-primary">
                    Submit
                </button>

            </form>

        </div>

        {% endfor %}

    </body>

    </html>

    """

    return render_template_string(
        html,
        quizzes=quizzes
    )



@app.route('/result', methods=['POST'])
def result():

    user_answer = request.form['answer']
    correct = request.form['correct']

    if user_answer == correct:
        result = "✅ Correct Answer!"
    else:
        result = f"❌ Wrong Answer! Correct Answer is: {correct}"

    html = """

    <!DOCTYPE html>
    <html>

    <head>

        <title>Result</title>

        <link rel="stylesheet"
        href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css">

    </head>

    <body class="container mt-5 text-center">

        <h1>{{ result }}</h1>

        <a href="/"
        class="btn btn-success mt-4">
            Go Home
        </a>

    </body>

    </html>

    """

    return render_template_string(
        html,
        result=result
    )



if __name__ == '__main__':
    app.run(debug=True)