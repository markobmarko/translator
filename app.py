import random
from flask import Flask, render_template, request

app = Flask(__name__)

# Lista "strašnih" i glupih prevoda na srpski
POGRESNI_PREVODI = [
    "Svrbi me guzica i puca mi kurac.",
    "Spavao sam sa tvojom rođenom sestrom.",
    "Prevarila sam te sa našim prvim komšijom.",
    "Nemam dinara u džepu, hoćeš li mi pozajmiti za parizer?",
    "Zalepio sam crnu traku preko Check Engine lampice.",
    "Opet mi je propao tiket u 92. minutu za 500 evra.",
    "Majstor mi je uzeo 300 evra, a auto i dalje lupa u krivini.",
    "Uštinuo me vepar za koleno jutros iza kuće.",
    "Popio sam litar domaće rakije i sad ne vidim na levo oko.",
    "Gazda mi je smanjio dnevnicu jer sam slomio lopatu."
]

@app.route('/', methods=['GET', 'POST'])
def index():
    prevod = None
    originalni_tekst = ""
    izabrani_jezik = "en" # Podrazumevano engleski

    if request.method == 'POST':
        originalni_tekst = request.form.get('tekst_za_prevod', '').strip()
        izabrani_jezik = request.form.get('jezik_sa', 'en')
        
        if originalni_tekst:
            # Šta god da napiše, izvlačimo nasumičnu glupost iz liste
            prevod = random.choice(POGRESNI_PREVODI)

    return render_template('index.html', prevod=prevod, originalni_tekst=originalni_tekst, izabrani_jezik=izabrani_jezik)

if __name__ == '__main__':
    app.run(debug=True)