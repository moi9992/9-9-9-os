from flask import Flask, send_from_directory, Response, abort
import urllib.request
import urllib.error

app = Flask(__name__)


@app.route("/")
def accueil():
    return send_from_directory("../os", "index.html")


@app.route("/<path:fichier>")
def fichier_os(fichier):
    return send_from_directory("../os", fichier)


@app.route("/arcade/<path:fichier>")
def fichiers_arcade(fichier):
    return send_from_directory("../arcade", fichier)


@app.route("/cdn/<path:fichier>")
def cdn_pybag(fichier):
    fichier = fichier.replace("//", "/")
    adresse = f"https://pygame-web.github.io/cdn/{fichier}"
    try:
        reponse = urllib.request.urlopen(adresse)
    except urllib.error.HTTPError:
        abort(404)
    donnees = reponse.read()
    type_contenu = reponse.headers.get("Content-Type")
    return Response(donnees, content_type=type_contenu)


if __name__ == "__main__":
    app.run(debug=True, port=8000)
