from flask import Flask, render_template, session, redirect
import random

app = Flask(__name__)
app.secret_key = "blackjack"

valeurs = [2,3,4,5,6,7,8,9,10,"V","D","R","AS"]
couleurs = ["Carreau","Coeur","Trefle","Pique"]

def nouveau_deck():
    deck = [str(i) + " " + j for i in valeurs for j in couleurs]
    random.shuffle(deck)
    return deck

def calculer_points(main):
    total = 0
    for carte in main:
        valeur = carte.split()[0]
        if valeur in ["V", "D", "R"]:
            total += 10
        elif valeur == "AS":
            total += 11
        else:
            total += int(valeur)
    return total

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/nouvelle_partie")
def nouvelle_partie():
    if "solde" not in session:
        session["solde"] = 1000
    deck = nouveau_deck()
    main_joueur = [deck.pop(), deck.pop()]
    main_dealer = [deck.pop(), deck.pop()]
    session["deck"] = deck
    session["main_joueur"] = main_joueur
    session["main_dealer"] = main_dealer
    return render_template("jeu.html",
        main_joueur=main_joueur,
        main_dealer=main_dealer,
        points_joueur=calculer_points(main_joueur),
        solde=session["solde"])


@app.route("/mise/<int:montant>")
def mise(montant):
    session["mise"] = montant
    return redirect("/nouvelle_partie")


@app.route("/piocher")
def piocher():
    deck = session["deck"]
    main_joueur = session["main_joueur"]
    main_joueur.append(deck.pop())
    session["deck"] = deck
    session["main_joueur"] = main_joueur
    points = calculer_points(main_joueur)
    if points > 21:
        return render_template("resultat.html", message="T'as dépassé 21, tu perds ! 💀")
    return render_template("jeu.html",
        main_joueur=main_joueur,
        main_dealer=session["main_dealer"],
        points_joueur=points)

@app.route("/rester")
def rester():
    main_dealer = session["main_dealer"]
    deck = session["deck"]
    while calculer_points(main_dealer) < 17:
        main_dealer.append(deck.pop())
    points_joueur = calculer_points(session["main_joueur"])
    points_dealer = calculer_points(main_dealer)
    if points_dealer > 21:
        message = "Le dealer dépasse 21, tu gagnes "
    elif points_joueur > points_dealer:
        message = "Tu gagnes "
    elif points_joueur == points_dealer:
        message = "Égalité "
    else:
        message = "Le dealer gagne "
    return render_template("resultat.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)
