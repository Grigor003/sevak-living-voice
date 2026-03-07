from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/works')
def works():
    return render_template('works.html')

@app.route('/poem/your-name')
def poem1():
    return render_template('poem_1.html')
@app.route('/comic/poem1')
def dynamic_poem1():
    return render_template('dynamic_poem_1.html')

@app.route('/poem/pain-pushes')
def poem2():
    return render_template('poem_2.html')
@app.route('/comic/poem2')
def dynamic_poem2():
    return render_template('dynamic_poem_2.html')

@app.route('/poem/i-hate-your-name')
def poem3():
    return render_template('poem_3.html')
@app.route('/comic/poem3')
def dynamic_poem3():
    return render_template('dynamic_poem_3.html')

@app.route('/poem/your-name1')
def poem4():
    return render_template('poem_4.html')
@app.route('/comic/poem4')
def dynamic_poem4():
    return render_template('dynamic_poem_4.html')

@app.route('/poem/your-name2')
def poem5():
    return render_template('poem_5.html')
@app.route('/comic/poem5')
def dynamic_poem5():
    return render_template('dynamic_poem_5.html')

@app.route('/poem/your-name3')
def poem6():
    return render_template('poem_6.html')
@app.route('/comic/poem6')
def dynamic_poem6():
    return render_template('dynamic_poem_6.html')

@app.route('/poem/your-name4')
def poem7():
    return render_template('poem_7.html')
@app.route('/comic/poem7')
def dynamic_poem7():
    return render_template('dynamic_poem_7.html')

@app.route('/poem/your-name5')
def poem8():
    return render_template('poem_8.html')
@app.route('/comic/poem8')
def dynamic_poem8():
    return render_template('dynamic_poem_8.html')

if __name__ == '__main__':
    app.run(debug=True)