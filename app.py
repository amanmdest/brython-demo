from flask import Flask, render_template


def create_app():
    app = Flask(__name__)

    @app.route('/')
    def index():
        return render_template('index.html')

    @app.route('/rota', methods=['POST'])
    def rota():
        print('post')
        return {'status':'ok'}

    return app