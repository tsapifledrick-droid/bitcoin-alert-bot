"""
Bot de surveillance Bitcoin avec alertes par email
Auteur : [ton nom]
Description : Surveille le prix du Bitcoin en temps réel,
enregistre l'historique, et envoie une alerte par email
si le prix dépasse ou descend sous un seuil défini.
"""

import requests
import smtplib
from email.mime.text import MIMEText
from datetime import datetime

def recuperer_prix():
    """Récupère le prix actuel du Bitcoin en USD"""
    reponse = requests.get("https://api.coinbase.com/v2/prices/BTC-USD/spot")
    donnees = reponse.json()
    return float(donnees["data"]["amount"])

def enregistrer_historique(prix):
    """Sauvegarde le prix avec horodatage dans un fichier"""
    maintenant = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ligne = maintenant + " - Prix BTC : " + str(prix) + " USD\n"
    with open("historique_btc.txt", "a") as fichier:
        fichier.write(ligne)

def envoyer_email(message, mon_email, mon_mot_de_passe_app, destinataire):
    """Envoie une alerte par email"""
    msg = MIMEText(message)
    msg["Subject"] = "Alerte Bitcoin"
    msg["From"] = mon_email
    msg["To"] = destinataire

    serveur = smtplib.SMTP("smtp.gmail.com", 587)
    serveur.starttls()
    serveur.login(mon_email, mon_mot_de_passe_app)
    serveur.sendmail(mon_email, destinataire, msg.as_string())
    serveur.quit()

def verifier_et_alerter(seuil_haut, seuil_bas, mon_email, mon_mot_de_passe_app, destinataire):
    """Logique principale : vérifie le prix et déclenche une alerte si besoin"""
    prix = recuperer_prix()
    enregistrer_historique(prix)
    print("Prix actuel du Bitcoin :", prix, "USD")

    if prix > seuil_haut:
        envoyer_email("ALERTE haute : " + str(prix) + " USD", mon_email, mon_mot_de_passe_app, destinataire)
    elif prix < seuil_bas:
        envoyer_email("ALERTE basse : " + str(prix) + " USD", mon_email, mon_mot_de_passe_app, destinataire)
    else:
        print("Prix normal, pas d'alerte")

# Configuration
MON_EMAIL = "votre_email@gmail.com"
MON_MOT_DE_PASSE_APP = "votre_mot_de_passe_app"
DESTINATAIRE = "destinataire@gmail.com"

verifier_et_alerter(seuil_haut=70000, seuil_bas=60000,
                     mon_email=MON_EMAIL,
                     mon_mot_de_passe_app=MON_MOT_DE_PASSE_APP,
                     destinataire=DESTINATAIRE)
