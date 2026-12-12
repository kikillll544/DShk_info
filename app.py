from flask import Flask, render_template

app = Flask(__name__)

# Главная страница
@app.route('/')
def home():
    return render_template('index.html')

# Страница друзей (ВОТ ЭТОГО СКОРЕЕ ВСЕГО НЕ ХВАТАЕТ)
@app.route('/friends')
def friends():
    return render_template('friends.html')

if __name__ == '__main__':
    app.run(debug=False)