import os
import django
import sys
from datetime import datetime, date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mairie_lubumbashi.settings')
django.setup()

from comptes.models import Agent
from citoyens.models import Citoyen
from parametres.models import Commune, Quartier, Avenue, Profession, Nationalite, ParametreMairie
from actes.models import ActeNaissance, ActeResidence, ActeDeces, ActeMariage

def seed():
    print("Initialisation du seeding...")
    
    # 1. Professions
    professions_noms = ["Enseignant", "Médecin", "Commerçant", "Agent de l'État", "Chauffeur", "Ingénieur", "Sans profession", "Étudiant"]
    professions = []
    for nom in professions_noms:
        p, _ = Profession.objects.get_or_create(nom=nom)
        professions.append(p)
    print(f"-> {len(professions)} professions créées.")

    # 2. Nationalités
    nationalites_noms = ["Congolaise", "Zambienne", "Angolaise", "Belge", "Française", "Américaine"]
    nationalites = []
    for nom in nationalites_noms:
        n, _ = Nationalite.objects.get_or_create(nom=nom)
        nationalites.append(n)
    print(f"-> {len(nationalites)} nationalités créées.")

    # 3. Paramètres Mairie
    params = [
        ("nom_mairie", "Hôtel de Ville de Lubumbashi", "Nom de la mairie"),
        ("ville", "Lubumbashi", "Ville principale"),
        ("province", "Haut-Katanga", "Province"),
        ("adresse", "Avenue Kimbangu, Lubumbashi, RDC", "Adresse physique"),
        ("telephone", "+243 812 345 678", "Numéro de téléphone de contact"),
        ("logo_mairie", "", "Logo officiel de la mairie"),
        ("signature_bourgmestre", "", "Signature numérisée du Bourgmestre"),
        ("tampon_mairie", "", "Tampon officiel numérisé")
    ]
    for cle, valeur, desc in params:
        p, created = ParametreMairie.objects.get_or_create(cle=cle)
        if created or not p.valeur:
            p.valeur = valeur
            p.description = desc
            p.save()
    print("-> Paramètres de la Mairie configurés.")

    # 4. Communes, Quartiers, Avenues de Lubumbashi
    structure = {
        "Lubumbashi": {
            "code": "LUB",
            "quartiers": {
                "Baudouin": ["Avenue Mwepu", "Avenue de la Libération", "Avenue Ndjamena"],
                "Lido": ["Avenue des Pins", "Avenue du Golf", "Avenue des Eucalyptus"],
                "Golf": ["Avenue de la Kasapa", "Avenue Tumbwe", "Avenue Munua"]
            }
        },
        "Kampemba": {
            "code": "KAM",
            "quartiers": {
                "Bel-Air": ["Avenue Kimbangu", "Avenue Upemba", "Avenue du Lualaba"],
                "Industriel": ["Avenue des Métaux", "Avenue du Rail", "Avenue de la Gecamines"]
            }
        },
        "Kenya": {
            "code": "KEN",
            "quartiers": {
                "Lualaba": ["Avenue 30 Juin", "Avenue Lumumba"],
                "Upemba": ["Avenue de la Kenya", "Avenue Katuba"]
            }
        },
        "Katuba": {
            "code": "KAT",
            "quartiers": {
                "Katuba I": ["Avenue Centrale", "Avenue du Marché"],
                "Katuba II": ["Avenue de la Mission", "Avenue Sandoa"]
            }
        },
        "Ruashi": {
            "code": "RUA",
            "quartiers": {
                "Ruashi": ["Avenue de la Ruashi", "Avenue Luapula"],
                "Kalukuluku": ["Avenue Congo", "Avenue Kilwa"]
            }
        },
        "Annexe": {
            "code": "ANN",
            "quartiers": {
                "Kasapa": ["Avenue Université", "Avenue de la Révolution"],
                "Kisanga": ["Avenue de la Route", "Avenue Kisanga"]
            }
        },
        "Kamalondo": {
            "code": "KML",
            "quartiers": {
                "Kamalondo": ["Avenue Mwamba", "Avenue Sendwe"],
                "Njanja": ["Avenue Njanja", "Avenue Kashobwe"]
            }
        }
    }

    communes_list = []
    quartiers_list = []
    avenues_list = []

    for c_nom, c_data in structure.items():
        commune, _ = Commune.objects.get_or_create(nom=c_nom, code=c_data["code"])
        communes_list.append(commune)
        
        for q_nom, av_noms in c_data["quartiers"].items():
            code_quartier = q_nom.replace(" ", "").replace("-", "").upper()[:10]
            quartier, _ = Quartier.objects.get_or_create(commune=commune, nom=q_nom, defaults={"code": code_quartier})
            quartiers_list.append(quartier)
            
            for av_nom in av_noms:
                avenue, _ = Avenue.objects.get_or_create(quartier=quartier, nom=av_nom)
                avenues_list.append(avenue)

    print(f"-> Géographie peuplée : {len(communes_list)} communes, {len(quartiers_list)} quartiers, {len(avenues_list)} avenues.")

    # 5. Récupérer ou créer un agent par défaut
    agent = Agent.objects.first()
    if not agent:
        agent = Agent.objects.create_superuser(
            username="admin", 
            email="admin@mairielubumbashi.cd", 
            password="adminpassword123",
            first_name="Admin",
            last_name="Lubumbashi"
        )
        print("-> Nouvel Agent Administrateur créé : admin / adminpassword123")
    else:
        print(f"-> Agent utilisé pour l'enregistrement : {agent.username}")

    # 6. Citoyens fictifs
    citoyens_infos = [
        {
            "nom": "KABULO", "postnom": "ILUNGA", "prenom": "Jean", "sexe": "M",
            "date_naissance": date(1990, 5, 15), "lieu_naissance": "Lubumbashi",
            "commune": communes_list[0], "quartier": quartiers_list[0], "avenue": avenues_list[0],
            "numero_maison": "14B", "nationalite": nationalites[0], "profession": professions[0],
            "etat_civil": "MARIE", "telephone": "+243811223344", "email": "jean.kabulo@gmail.com",
            "nom_pere": "Ilunga Kabulo", "nom_mere": "Marie Banze"
        },
        {
            "nom": "MWAZA", "postnom": "KAYEMBE", "prenom": "Marie", "sexe": "F",
            "date_naissance": date(1995, 10, 22), "lieu_naissance": "Likasi",
            "commune": communes_list[1], "quartier": quartiers_list[3], "avenue": avenues_list[6],
            "numero_maison": "205", "nationalite": nationalites[0], "profession": professions[1],
            "etat_civil": "MARIE", "telephone": "+243822334455", "email": "marie.mwaza@outlook.com",
            "nom_pere": "Kayembe Ngoy", "nom_mere": "Sarah Kabange"
        },
        {
            "nom": "NGOY", "postnom": "KASANJI", "prenom": "Prince", "sexe": "M",
            "date_naissance": date(2000, 1, 1), "lieu_naissance": "Lubumbashi",
            "commune": communes_list[2], "quartier": quartiers_list[5], "avenue": avenues_list[10],
            "numero_maison": "9", "nationalite": nationalites[0], "profession": professions[2],
            "etat_civil": "CELIBATAIRE", "telephone": "+243899887766", "email": "prince.ngoy@gmail.com",
            "nom_pere": "Kasanji Ngoy", "nom_mere": "Therese Mwamba"
        },
        {
            "nom": "KISIMBA", "postnom": "MUTAMBA", "prenom": "Sarah", "sexe": "F",
            "date_naissance": date(1988, 12, 12), "lieu_naissance": "Kolwezi",
            "commune": communes_list[0], "quartier": quartiers_list[1], "avenue": avenues_list[3],
            "numero_maison": "82", "nationalite": nationalites[0], "profession": professions[3],
            "etat_civil": "VEUF", "telephone": "+243813456789", "email": "sarah.kisimba@gmail.com",
            "nom_pere": "Mutamba Kisimba", "nom_mere": "Alice Masengo"
        }
    ]

    citoyens = []
    for c_info in citoyens_infos:
        citoyen, created = Citoyen.objects.get_or_create(
            nom=c_info["nom"],
            postnom=c_info["postnom"],
            prenom=c_info["prenom"],
            defaults={
                "sexe": c_info["sexe"],
                "date_naissance": c_info["date_naissance"],
                "lieu_naissance": c_info["lieu_naissance"],
                "commune": c_info["commune"],
                "quartier": c_info["quartier"],
                "avenue": c_info["avenue"],
                "numero_maison": c_info["numero_maison"],
                "nationalite": c_info["nationalite"],
                "profession": c_info["profession"],
                "etat_civil": c_info["etat_civil"],
                "telephone": c_info["telephone"],
                "email": c_info["email"],
                "nom_pere": c_info["nom_pere"],
                "nom_mere": c_info["nom_mere"],
                "agent_enregistrement": agent
            }
        )
        citoyens.append(citoyen)
    print(f"-> {len(citoyens)} Citoyens peuplés.")

    # 7. Actes fictifs (si aucun n'existe)
    if ActeNaissance.objects.count() == 0:
        a_nai = ActeNaissance.objects.create(
            citoyen=citoyens[2], # Prince Ngoy
            nom=citoyens[2].nom,
            postnom=citoyens[2].postnom,
            prenom=citoyens[2].prenom,
            sexe=citoyens[2].sexe,
            date_naissance=citoyens[2].date_naissance,
            heure_naissance="08:30:00",
            lieu_naissance=citoyens[2].lieu_naissance,
            commune_naissance=communes_list[0],
            nom_pere=citoyens[2].nom_pere,
            nom_mere=citoyens[2].nom_mere,
            declarant="Kasanji Ngoy",
            lien_declarant="Père",
            agent=agent
        )
        print(f"-> Acte de naissance créé : {a_nai.numero}")

    if ActeResidence.objects.count() == 0:
        a_res = ActeResidence.objects.create(
            citoyen=citoyens[3], # Sarah Kisimba
            nom=citoyens[3].nom,
            postnom=citoyens[3].postnom,
            prenom=citoyens[3].prenom,
            date_naissance=citoyens[3].date_naissance,
            lieu_naissance=citoyens[3].lieu_naissance,
            profession=citoyens[3].profession.nom,
            etat_civil=citoyens[3].etat_civil,
            commune=communes_list[0],
            quartier=quartiers_list[1],
            avenue=avenues_list[3],
            numero_maison=citoyens[3].numero_maison,
            duree_residence="5 ans",
            motif_delivrance="Création de compte bancaire",
            agent=agent
        )
        print(f"-> Attestation de résidence créée : {a_res.numero}")

    if ActeDeces.objects.count() == 0:
        # Création d'un citoyen défunt fictif
        defunt, _ = Citoyen.objects.get_or_create(
            nom="KALUNGA", postnom="KABILA", prenom="Joseph",
            defaults={
                "sexe": "M",
                "date_naissance": date(1945, 3, 10),
                "lieu_naissance": "Lubumbashi",
                "commune": communes_list[0],
                "nationalite": nationalites[0],
                "profession": professions[6],
                "etat_civil": "VEUF",
                "telephone": "+2430000000",
                "nom_pere": "Kabila Kalunga",
                "nom_mere": "Jeanne Mwenze",
                "agent_enregistrement": agent
            }
        )
        a_dec = ActeDeces.objects.create(
            citoyen=defunt,
            nom=defunt.nom,
            postnom=defunt.postnom,
            prenom=defunt.prenom,
            sexe=defunt.sexe,
            date_naissance=defunt.date_naissance,
            lieu_naissance=defunt.lieu_naissance,
            nom_pere=defunt.nom_pere,
            nom_mere=defunt.nom_mere,
            date_deces=date(2026, 6, 20),
            heure_deces="14:15:00",
            lieu_deces="Hôpital Sendwe, Lubumbashi",
            cause_deces="Vieillesse",
            declarant="Kalunga Joseph",
            lien_defunt="Fils",
            agent=agent
        )
        print(f"-> Acte de décès créé : {a_dec.numero}")

    if ActeMariage.objects.count() == 0:
        a_mar = ActeMariage.objects.create(
            date_mariage=date(2025, 12, 20),
            lieu_mariage="Lubumbashi",
            commune_mariage=communes_list[0],
            epoux=citoyens[0], # Jean Kabulo
            epoux_nom=citoyens[0].nom,
            epoux_postnom=citoyens[0].postnom,
            epoux_prenom=citoyens[0].prenom,
            epoux_date_naissance=citoyens[0].date_naissance,
            epoux_lieu_naissance=citoyens[0].lieu_naissance,
            epoux_adresse=citoyens[0].adresse_complete,
            epoux_nom_pere=citoyens[0].nom_pere,
            epoux_nom_mere=citoyens[0].nom_mere,
            epouse=citoyens[1], # Marie Mwaza
            epouse_nom=citoyens[1].nom,
            epouse_postnom=citoyens[1].postnom,
            epouse_prenom=citoyens[1].prenom,
            epouse_date_naissance=citoyens[1].date_naissance,
            epouse_lieu_naissance=citoyens[1].lieu_naissance,
            epouse_adresse=citoyens[1].adresse_complete,
            epouse_nom_pere=citoyens[1].nom_pere,
            epouse_nom_mere=citoyens[1].nom_mere,
            regime_matrimonial="COMMUNAUTE_REDUITE",
            temoin1_nom="Muteba", temoin1_prenom="Fiston",
            temoin2_nom="Kavula", temoin2_prenom="Grace",
            agent=agent
        )
        print(f"-> Acte de mariage créé : {a_mar.numero}")

    print("Seeding terminé avec succès !")

if __name__ == '__main__':
    seed()
