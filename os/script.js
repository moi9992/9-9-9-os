const affichageHeure = document.getElementById("affichage-heure")
const affichageDate = document.getElementById("affichage-date")
const iconeSnake = document.getElementById("icone-snake")
const iconePong = document.getElementById("icone-pong")
const bureau = document.getElementById("bureau")

function mettreAJoursHorloge(){
    const maintenant = new Date();
    const heure = maintenant.toLocaleTimeString("fr-FR", {hour: "2-digit", minute: "2-digit"}); 
    const date = maintenant.toLocaleDateString("fr-FR");
    affichageHeure.textContent = `${heure}`;
    affichageDate.textContent = `${date}`
}

function ouvrirFenetre(nomFenetre, adresse){
    const fenetre = document.createElement("div")
    fenetre.classList.add("fenetre")
    bureau.appendChild(fenetre)
    const barreTitre = document.createElement("div")
    barreTitre.classList.add("barre-titre")
    fenetre.appendChild(barreTitre)
    const titre = document.createElement("span")
    titre.classList.add("titre-fenetre")
    titre.textContent = nomFenetre
    barreTitre.appendChild(titre)
    const boutonFermer = document.createElement("button")
    boutonFermer.classList.add("bouton-fermer")
    boutonFermer.textContent = "X"
    barreTitre.appendChild(boutonFermer)
    const contenu = document.createElement("div")
    contenu.classList.add("contenu-fenetre")
    fenetre.appendChild(contenu)
    function fermerFenetre(){
        fenetre.remove()
    }
    boutonFermer.addEventListener("click", fermerFenetre)
    const jeu = document.createElement("iframe")
    jeu.classList.add("jeu-fenetre")
    contenu.appendChild(jeu)
    jeu.src = adresse
}

function ouvrirSnake(){
    ouvrirFenetre("Snake", "http://localhost:8000/")
}

function ouvrirPong(){
    ouvrirFenetre("Pong", "http://localhost:8001/")
}

iconeSnake.addEventListener("dblclick", ouvrirSnake)
iconePong.addEventListener("dblclick", ouvrirPong)

mettreAJoursHorloge()
setInterval(mettreAJoursHorloge, 1000)