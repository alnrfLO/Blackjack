# 🃏 Blackjack

Un Blackjack en Python, fait en deux temps : d'abord une version **terminal**, puis une **app web Flask** avec une interface façon console rétro.

<p align="center">
  <img src="https://rafatns.vercel.app/assets/projets/blackjack/mise.webp" width="32%" alt="Choix de la mise"/>
  <img src="https://rafatns.vercel.app/assets/projets/blackjack/main.webp" width="32%" alt="Main du joueur"/>
  <img src="https://rafatns.vercel.app/assets/projets/blackjack/resultat.webp" width="32%" alt="Résultat de la partie"/>
</p>

## Les deux versions

| Fichier | Version |
|---|---|
| `debut.py` | La première version, jouable dans le terminal |
| `app.py` | L'app web Flask, avec les pages dans `templates/` et le style dans `static/` |

## Règles de la version web

- Tu commences avec un solde de **1 000 €** et tu choisis ta mise : 50, 100, 200 ou 500 €.
- Tu reçois deux cartes ; le dealer aussi, mais une des siennes reste cachée.
- **Piocher** : tu tires une carte. Au-delà de 21, tu perds.
- **Rester** : le dealer tire jusqu'à atteindre au moins 17, puis on compare les points.
- Les figures valent 10, l'as vaut 11.

## Lancer le jeu

```bash
pip install flask
python app.py          # version web, sur http://127.0.0.1:5000
python debut.py        # version terminal
```

## À venir

- Mettre à jour le solde en fonction de la mise après chaque partie
- Compter l'as comme 1 ou 11 selon la main

🔗 Portfolio : [rafatns.vercel.app](https://rafatns.vercel.app)
