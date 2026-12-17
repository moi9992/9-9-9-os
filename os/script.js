const affichageHeure = document.getElementById("affichage-heure")
const affichageDate = document.getElementById("affichage-date")

function mettreAJoursHorloge(){
    const maintenant = new Date();
    const heure = maintenant.toLocaleTimeString("fr-FR", {hour: "2-digit", minute: "2-digit"}); 
    const date = maintenant.toLocaleDateString("fr-FR");
    affichageHeure.textContent = `${heure}`;
    affichageDate.textContent = `${date}`
}

mettreAJoursHorloge()
setInterval(mettreAJoursHorloge, 1000)