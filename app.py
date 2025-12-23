from flask import Flask, render_template, request, redirect, url_for


app = Flask(__name__)

gorevler = [
    {"id": 1, "gorev": "Flask Demo Projesini Geliştirme"},
    {"id": 2, "gorev": "Araştırma Raporunu Sonlandırma"}
]
next_id = 3 

@app.route('/', methods=['GET', 'POST'])
def index():
    global next_id
    
    if request.method == 'POST':
        yeni_gorev = request.form.get('gorev_adi')
        if yeni_gorev:
            gorevler.append({"id": next_id, "gorev": yeni_gorev})
            next_id += 1
       
        return redirect(url_for('index'))

    return render_template('index.html', gorev_listesi=gorevler)


@app.route('/sil/<int:gorev_id>', methods=['POST'])
def sil(gorev_id):
    global gorevler
    
 
    gorevler = [gorev for gorev in gorevler if gorev["id"] != gorev_id]
   
    return redirect(url_for('index'))


if __name__ == '__main__':
    
    app.run(debug=True)