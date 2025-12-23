from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def hello():
    return render_template('index.html', message="Hello, World!")

@app.route('/random')
def random():
    return render_template('random.html')

if __name__ == '__main__':
    app.run()