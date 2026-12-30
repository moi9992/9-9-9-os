const affichageHeure = document.getElementById("affichage-heure")
const affichageDate = document.getElementById("affichage-date")
const iconeSnake = document.getElementById("icone-snake")
const iconePong = document.getElementById("icone-pong")
const iconeMdp = document.getElementById("icone-mdp")
const bureau = document.getElementById("bureau")
const horloge = document.getElementById("horloge")
const panneauDate = document.getElementById("panneau-date")
const inputHeure = document.getElementById("input-heure")
const inputMinute = document.getElementById("input-minute")
const formulaireHeure = document.getElementById("formulaire-heure")
const messageHeure = document.getElementById("message-heure")
let zIndexMax = 1
let decalage = 0
let horlogeEnPause = false

function mettreAJoursHorloge(){
    if(horlogeEnPause){
        return
    }
    const maintenant = new Date(Date.now()+ decalage);
    const heure = maintenant.toLocaleTimeString("fr-FR", {hour: "2-digit", minute: "2-digit"}); 
    const date = maintenant.toLocaleDateString("fr-FR");
    affichageHeure.textContent = `${heure}`;
    affichageDate.textContent = `${date}`
}

function ouvrirFenetre(nomFenetre){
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
    let enDeplacement = false
    let decalageX = 0
    let decalageY = 0
    function  commencerDeplacement(evenement){
        enDeplacement = true
        decalageX = evenement.clientX - fenetre.offsetLeft
        decalageY = evenement.clientY - fenetre.offsetTop
        contenu.style.pointerEvents = "none"
    }
    barreTitre.addEventListener("mousedown", commencerDeplacement)
    function deplacer(evenement){
        if (!enDeplacement){
            return
        }
        fenetre.style.left = `${evenement.clientX - decalageX}px`
        fenetre.style.top = `${evenement.clientY - decalageY}px`
    }
    function arreterDeplacement(){
        enDeplacement = false
        contenu.style.pointerEvents = ""
    }
    function mettreAuPremierPlan(){
        zIndexMax += 1
        fenetre.style.zIndex = zIndexMax
        let anciennePremiere = document.querySelector(".au-premier-plan")
        if(anciennePremiere){
            anciennePremiere.classList.remove("au-premier-plan")
        }
        fenetre.classList.add("au-premier-plan")
    }
    document.addEventListener("mousemove", deplacer)
    document.addEventListener("mouseup", arreterDeplacement)
    fenetre.addEventListener("mousedown", mettreAuPremierPlan)
    mettreAuPremierPlan()
    const cache = document.createElement("div")
    cache.classList.add("cache-fenetre")
    contenu.appendChild(cache)
    return contenu
}

function ouvrirSnake(){
    ouvrirJeu("Snake", "http://localhost:8000/")
}

function ouvrirPong(){
    ouvrirJeu("Pong", "http://localhost:8001/")
}

function ouvrirJeu(nomFenetre, adresse){
    let contenu = ouvrirFenetre(nomFenetre)
    const jeu = document.createElement("iframe")
    jeu.classList.add("jeu-fenetre")
    contenu.appendChild(jeu)
    jeu.src = adresse
}

function ouvrirMdp(){
    let contenu = ouvrirFenetre("NE_PAS_CLIQUER_MDP.txt")
    const texte = document.createElement("p")
    texte.classList.add("texte-fenetre")
    texte.textContent = "Mon trésor ? Si vous le voulez, il est à vous ! Cherchez-le ! J'ai tout laissé là-bas… dans F12 ! Six secrets vous séparent de lui."
    contenu.appendChild(texte)
}

function basculerPanneauDate(){
    panneauDate.classList.toggle("ouvert")
}

function reglerHeure(evenement){
    evenement.preventDefault()
    let heure = Number(inputHeure.value)
    let minute = Number(inputMinute.value)
    if(heure === 9 && minute === 99){
        horlogeEnPause = true
        messageHeure.textContent = ""
        affichageHeure.textContent = "09:99"
        panneauDate.classList.remove("ouvert")
        setTimeout(reprendreHorloge, 5000)
        document.body.classList.add("glitch")
        setTimeout(arreterGlitch, 800)
        setTimeout(ouvrirSecretHeure, 800)
    }
    else if(heure >= 0 && heure <= 23 && minute >= 0 && minute <= 59){
        let cible = new Date()
        cible.setHours(heure, minute, 0)
        decalage = cible.getTime() - Date.now()
        mettreAJoursHorloge()
        panneauDate.classList.remove("ouvert")
        messageHeure.textContent = ""
    }
    else{
        messageHeure.textContent = "Heure invalide"
    }
}

function reprendreHorloge(){
    horlogeEnPause = false
    mettreAJoursHorloge()
}

function arreterGlitch(){
    document.body.classList.remove("glitch")
}

function ouvrirSecretHeure(){
    let contenu = ouvrirFenetre("9:99")
    const texte = document.createElement("p")
    texte.classList.add("texte-fenetre")
    texte.textContent = "Il est l'heure de 9.9.9.OS. Fragment 3 : ???"
    contenu.appendChild(texte)
}

iconeSnake.addEventListener("dblclick", ouvrirSnake)
iconePong.addEventListener("dblclick", ouvrirPong)
iconeMdp.addEventListener("dblclick", ouvrirMdp)
horloge.addEventListener("click", basculerPanneauDate)
formulaireHeure.addEventListener("submit", reglerHeure)

mettreAJoursHorloge()
setInterval(mettreAJoursHorloge, 1000)