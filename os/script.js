const affichageHeure = document.getElementById("affichage-heure")
const affichageDate = document.getElementById("affichage-date")
const iconeSnake = document.getElementById("icone-snake")
const bureau = document.getElementById("bureau")

function mettreAJoursHorloge(){
    const maintenant = new Date();
    const heure = maintenant.toLocaleTimeString("fr-FR", {hour: "2-digit", minute: "2-digit"}); 
    const date = maintenant.toLocaleDateString("fr-FR");
    affichageHeure.textContent = `${heure}`;
    affichageDate.textContent = `${date}`
}

function ouvrirSnake(){
    const fenetre = document.createElement("div")
    fenetre.classList.add("fenetre")
    bureau.appendChild(fenetre)
    const barreTitre = document.createElement("div")
    barreTitre.classList.add("barre-titre")
    fenetre.appendChild(barreTitre)
    const titre = document.createElement("span")
    titre.classList.add("titre-fenetre")
    titre.textContent = "Snake"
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
    jeu.src = "http://localhost:8000/"
}

iconeSnake.addEventListener("dblclick", ouvrirSnake)

mettreAJoursHorloge()
setInterval(mettreAJoursHorloge, 1000)