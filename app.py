from flask import Flask
import re
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)


def get_movies():
    url = "https://www.amis-du-cinema.com/films/"

    response = requests.get(
        url,
        timeout=(5, 30),
        headers={
            "User-Agent": "Mozilla/5.0",
            "Accept-Language": "fr-FR,fr;q=0.9"
        }
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    movies = []
    seen = set()

    # La page actuelle contient surtout des liens avec un texte du genre :
    # "Hamnet De Chloé Zhao - 2h05 - Tout public VO"
    for a in soup.find_all("a"):
        text = a.get_text(" ", strip=True)

        if " De " not in text:
            continue

        # on garde les lignes qui ressemblent à des fiches films
        if not re.search(r"\b\d+h\d+\b|\b\d+min\.?\b", text):
            continue

        # coupe tout ce qui vient après le premier " - "
        clean = re.sub(r"\s+-\s+.*$", "", text).strip()

        # enlève une éventuelle durée restée collée
        clean = re.sub(r"\s+\d+h\d+$", "", clean).strip()
        clean = re.sub(r"\s+\d+min\.?$", "", clean).strip()

        if " De " not in clean:
            continue

        # on coupe sur le dernier " De " pour éviter les soucis
        # avec les titres contenant déjà "de"
        title, director = clean.rsplit(" De ", 1)

        title = title.strip()
        director = director.strip()

        if (title, director) not in seen:
            seen.add((title, director))
            movies.append({
                "title": title,
                "director": director
            })

    return movies


@app.route("/")
def hello_world():
    return "Hello World!"


@app.route("/films")
def films():
    movies = get_movies()

    if not movies:
        return "Aucun film trouvé."

    html = "<h1>Liste des films</h1><ul>"
    for movie in movies:
        html += f"<li><strong>{movie['title']}</strong> — {movie['director']}</li>"
    html += "</ul>"

    return html


if __name__ == "__main__":
    app.run(debug=True)

####################################################################

# from flask import Flask
# import requests
# from bs4 import BeautifulSoup, ResultSet, Tag

# app = Flask(__name__)
#
#
# @app.route('/')
# def hello_world():  # put application's code here
#     return 'Hello World!'

# @app.route('/home-request')
# def home_request():
#     return request_chantecler.text


# if __name__ == '__main__':
#     app.run()

###################################################################

# url = "https://www.amis-du-cinema.com/films/"
# response = requests.get(url)
#
# with open("page.html", "w", encoding="utf-8") as f:
#     f.write(response.text)
#
# with open("page.html", "r", encoding="utf-8") as f:
#     html = f.read()

# print(response.status_code)
# print(response.text)

# soup = BeautifulSoup(html, "html.parser")
# print(soup.find("h3", class_="movie-subtitle")) # Affichera "Titre de la page"
# movies = soup.find_all("div", class_="movie-infos")

# print(movies)

#je veux récupérer titre et auteur
#exemple :
#<h2 class="movie-title">La guerre des prix</h2>
#<h3 class="movie-subtitle">De Anthony Déchaux</h3>

# movies_title = soup.find_all("h2", class_="movie-title")
# movies_subtitle = soup.find_all("h3", class_="movie-subtitle")
# print(movies_title)
# print("--------------------------------------------------------")
# print(movies_subtitle)


##################################################################
# url = "https://www.amis-du-cinema.com/"
# url_chantecler = "https://www.amis-du-cinema.com/horaires/?date=20260407"
# url_les_seances = "https://www.amis-du-cinema.com/les-seances/"
# request = requests.get(url)
# request_chantecler = requests.get(url_chantecler)
# request_les_seances = requests.get(url_les_seances)
#
# headers = {
#     "User-Agent": "Mozilla/5.0"
# }
#
# home_html = request.text
# chantecler_html = request_chantecler.text
# les_seances_html = request_les_seances.text


# with open("page.html", "w") as f:
#     f.write(chantecler_html)

# print('status code:', request.status_code)
# print('html content:', home_html)
# print('---')
# print('chantecler status code:', request_chantecler.status_code)
# print('chantecler html content:', chantecler_html)
# print('---')

# with open("page.html", "w") as f:
#     f.write(les_seances_html)

# print('status code:', request_les_seances.status_code)
# print('---')
# print('html content:', les_seances_html)
# print('---')
