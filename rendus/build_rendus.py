"""Génère les 5 rendus PDF à partir des captures de rendus/captures.

Usage :  python build_rendus.py "Prénom Nom" "Classe" "https://github.com/<compte>/autoloc"
(nécessite : pip install playwright  — utilise Microsoft Edge déjà installé)
"""
import sys, html
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
CAP = HERE / "captures"
AUTEUR = sys.argv[1] if len(sys.argv) > 1 else "[Prénom Nom]"
CLASSE = sys.argv[2] if len(sys.argv) > 2 else "[Classe]"
GITHUB = sys.argv[3] if len(sys.argv) > 3 else "[lien du dépôt GitHub]"
E = html.escape

CSS = """
@page{size:A4;margin:16mm 15mm 16mm 15mm}
body{font-family:'Segoe UI',Calibri,sans-serif;color:#1d2433;font-size:11pt;line-height:1.45}
h1{font-size:22pt;text-align:center;margin:0 0 4px;color:#14325c}
.sub{text-align:center;color:#4a5568;margin:2px 0}
.band{text-align:center;font-size:9pt;letter-spacing:1px;color:#6b7280;text-transform:uppercase;margin-bottom:10px}
.meta{text-align:center;margin:10px 0 18px;padding:8px;border-top:2px solid #14325c;border-bottom:2px solid #14325c;color:#14325c;font-weight:600}
h2{font-size:15pt;color:#14325c;border-bottom:1px solid #cbd5e1;padding-bottom:3px;margin-top:22px}
h3{font-size:12.5pt;color:#1f4e8c;margin:16px 0 6px}
p{margin:6px 0}
.url{font-family:Consolas,monospace;font-size:9.5pt;background:#f1f5f9;border-left:3px solid #1f4e8c;padding:4px 8px;margin:6px 0}
figure{margin:10px 0 14px;text-align:center;page-break-inside:avoid}
figure img{max-width:100%;max-height:235mm;border:1px solid #cbd5e1}
figure.sm img{max-width:75%}
figcaption{font-size:9.5pt;color:#4a5568;font-style:italic;margin-top:4px}
.note{background:#fff8e1;border:1px solid #f0c36d;padding:8px 10px;font-size:10pt;margin:10px 0}
.todo{background:#fdecea;border:1px dashed #d9534f;padding:10px;font-size:10pt;margin:10px 0;text-align:center}
.pb{page-break-before:always}
table{border-collapse:collapse;width:100%;font-size:10pt;margin:8px 0}td,th{border:1px solid #cbd5e1;padding:4px 6px;text-align:left}th{background:#eef2f7}
"""


def fig(name, caption, cls=""):
    src = (CAP / f"{name}.png").as_uri()
    return f"<figure class='{cls}'><img src='{src}'><figcaption>{E(caption)}</figcaption></figure>"


def doc(title, body):
    return f"<html><head><meta charset='utf-8'><title>{E(title)}</title><style>{CSS}</style></head><body>{body}</body></html>"


# ---------------------------------------------------------------- Atelier 1
def atelier1():
    enums = ["CategorieVehicule", "ModePaiement", "Role", "StatutReservation", "StatutVehicule"]
    ents = ["Agence", "Client", "Contrat", "Employe", "Equipement", "Maintenance", "Paiement", "Reservation", "Vehicule"]
    b = f"<h1>Atelier 1 : SpringBoot et 1ère entité</h1><p class='meta'>{E(AUTEUR)} — {E(CLASSE)}</p>"
    b += "<h2>Structure du projet</h2>" + fig("a1_arborescence", "Arborescence du projet", "sm")
    b += "<h2 class='pb'>Les enums</h2>" + "".join(fig(f"code_{e}", f"{e}.java", "sm") for e in enums)
    b += "<h2 class='pb'>Les classes (entités)</h2>" + "".join(fig(f"code_{e}", f"{e}.java") for e in ents)
    b += "<h2 class='pb'>Génération de la base de données</h2>" + fig("a1_db_autoloc", "Base de données autoloc_db (phpMyAdmin)")
    b += "<h2>Configuration et envoi vers GitHub</h2>"
    b += fig("a1_git_init_add_commit", "Terminal : git init, add, commit")
    b += fig("a1_git_branch", "Terminal : git branch")
    push = CAP / "a1_git_push.png"
    if push.exists():
        b += fig("a1_git_push", "Terminal : git remote add, push (succès)")
    else:
        b += "<div class='todo'>À compléter : capture du <b>git remote add origin … / git push -u origin main</b> (rendus/captures/a1_git_push.png)</div>"
    gh = CAP / "a1_github.png"
    b += fig("a1_github", f"Dépôt GitHub {GITHUB}") if gh.exists() else f"<div class='todo'>À compléter : capture du dépôt GitHub {E(GITHUB)} (rendus/captures/a1_github.png)</div>"
    return doc("Atelier 1 - SpringBoot", b)


# ---------------------------------------------------------------- Workshop relations
def workshop():
    items = [("Agence", "Classe Agence : relations @OneToMany avec Employe et Vehicule"),
             ("Client", "Classe Client : relation @OneToMany avec Reservation"),
             ("Contrat", "Classe Contrat : relations @OneToOne avec Reservation et @OneToMany avec Paiement"),
             ("Employe", "Classe Employe : relation @ManyToOne avec Agence"),
             ("Equipement", "Classe Equipement : relation @ManyToMany avec Vehicule"),
             ("Maintenance", "Classe Maintenance : relation @ManyToOne avec Vehicule"),
             ("Paiement", "Classe Paiement"),
             ("Reservation", "Classe Reservation : relations @OneToOne avec Contrat, @ManyToOne avec Vehicule et Client"),
             ("Vehicule", "Classe Vehicule : relations @ManyToMany avec Equipement, @ManyToOne avec Agence, @OneToMany avec Reservation")]
    b = f"<h1>Workshop Relations entre classes</h1><p class='meta'>{E(AUTEUR)} — {E(CLASSE)}</p>"
    b += "".join(fig(f"code_{n}", f"Figure {i} : {c}") for i, (n, c) in enumerate(items, 1))
    return doc("Workshop Relations entre classes", b)


# ---------------------------------------------------------------- Atelier relations
def relations():
    b = ("<h1>Atelier : Relations @ManyToOne et @ManyToMany</h1>"
         "<p class='sub'>Étude de cas : AutoLoc | Spring Boot &amp; Spring Data JPA</p>"
         f"<p class='meta'>{E(AUTEUR)} — {E(CLASSE)}<br><span style='font-weight:400'>GitHub : {E(GITHUB)}</span></p>")
    b += ("<h2>Scénario 1 : Mutation d'un employé de Sfax vers Tunis (@ManyToOne)</h2>"
          "<p>Deux agences (Tunis et Sfax) et un employé existent dans la base. L'employé, affecté à l'agence de Sfax, est "
          "d'abord désaffecté de son agence actuelle, puis affecté à l'agence de Tunis. <b>Employe</b> est le propriétaire de "
          "la relation (colonne <code>agence_id</code>).</p><h3>1. Implémentation du code</h3>"
          + fig("code_EmployeServiceImp_mutation", "EmployeServiceImp.java — desaffecterEmploye() et affecterEmploye()")
          + "<h3 class='pb'>2. Test via Swagger</h3>"
          + fig("r1_get_employe_1", "GET /employes/1 — état initial : l'employé est affecté à l'agence de Sfax (id 4)")
          + fig("r1_put_desaffecter", "PUT /employes/desaffecter/1 — l'employé est désaffecté (\"agence\": null)")
          + fig("r1_put_affecter", "PUT /employes/affecter/1/2 — l'employé est affecté à l'agence de Tunis (id 2)")
          + "<h3>3. Résultat dans la base de données</h3>"
          + fig("r1_db_employe", "Table employe — agence_id = 2 (agence de Tunis)"))
    b += ("<h2 class='pb'>Scénario 2 : Ajout d'une agence avec deux véhicules</h2>"
          "<p>Une nouvelle agence à Sousse est créée avec deux nouveaux véhicules. L'agence et les véhicules sont enregistrés, "
          "puis chaque véhicule est affecté à l'agence (<b>Vehicule</b> porte la clé étrangère <code>agence_id</code>).</p>"
          "<h3>1. Implémentation du code</h3>"
          + fig("code_AgenceServiceImp_ajouterAvecVehicules", "AgenceServiceImp.java — ajouterAgenceEtAffecterVehicules()")
          + "<h3>2. Test via Swagger</h3>"
          + fig("r2_post_agence_vehicules", "POST /agences/ajouter-avec-vehicules — agence de Sousse (id 5) créée avec ses deux véhicules (id 2 et 3)")
          + "<h3>3. Résultat dans la base de données</h3>"
          + fig("r2_db_agence", "Table agence — nouvelle agence AutoLoc Sousse (id 5)")
          + fig("r2_db_vehicule", "Table vehicule — les véhicules 2 et 3 ont agence_id = 5 (Sousse)"))
    b += ("<h2 class='pb'>Scénario 3 : Affectation et désaffectation d'un équipement à un véhicule (@ManyToMany)</h2>"
          "<p>Un véhicule et un équipement (siège bébé) existent dans la base. L'agent affecte le siège bébé au véhicule au départ, "
          "puis le désaffecte au retour. Le propriétaire de la relation est <b>Vehicule</b> (attribut <code>equipements</code>, sans "
          "<code>mappedBy</code>) ; <b>Equipement</b> est le côté inverse (<code>mappedBy = \"equipements\"</code>). L'ajout et le retrait "
          "se font donc sur <code>vehicule.getEquipements()</code>.</p><h3>1. Implémentation du code</h3>"
          + fig("code_IVehiculeServiceImp_equipement", "IVehiculeServiceImp.java — affecterEquipement() et desaffecterEquipement()")
          + "<h3 class='pb'>2. Test via Swagger — affectation (départ)</h3>"
          + fig("r3_post_equipement", "POST /equipements/ajouter — création de l'équipement « Siège bébé » (id 1)")
          + fig("r3_put_affecter_equipement", "PUT /vehicules/affecter-equipement/1/1 — equipements contient « Siège bébé »")
          + "<h3>3. Résultat dans la base de données — après l'affectation</h3>"
          + fig("r3_db_jointure_apres_affectation", "Table de jointure vehicule_equipements après l'affectation (vehicules_id = 1, equipements_id = 1)")
          + "<h3>4. Test via Swagger — désaffectation (retour)</h3>"
          + fig("r3_put_desaffecter_equipement", "PUT /vehicules/desaffecter-equipement/1/1 — equipements : []")
          + "<h3>5. Résultat dans la base de données — après la désaffectation</h3>"
          + fig("r3_db_jointure_apres_desaffectation", "Table vehicule_equipements après la désaffectation — résultat vide"))
    return doc("Atelier Relations", b)


# ---------------------------------------------------------------- Atelier Swagger
def swagger():
    def item(titre, url, statut, name, figcap):
        return f"<p>• <b>{E(titre)}</b></p><div class='url'>URL : {E(url)} | Statut HTTP : {E(statut)}</div>" + fig(name, figcap)
    n = iter(range(1, 20))
    def F(t): return f"Figure {next(n)} : {t}"
    b = ("<div class='band'>ESPRIT — Module Spring Boot &amp; Spring Data JPA</div><h1>Atelier Swagger et API</h1>"
         "<p class='sub'>Validation des Contrôleurs : AgenceController, ClientController, VehiculeController, ContratController</p>"
         "<p class='sub'>Étude de cas : AutoLoc | Documentation &amp; Tests : Swagger UI OpenApi | Statut : 200 OK</p>"
         f"<p class='meta'>Fait par : {E(AUTEUR)} | {E(CLASSE)}</p>"
         "<h2>1. Exécution des Tests Swagger UI &amp; Captures d'écran</h2>")
    U = "http://localhost:8082"
    b += "<h3>1.1 Contrôleur : AgenceController</h3><p>Gestion des agences physiques de location du réseau AutoLoc (adresse, ville, coordonnées téléphoniques).</p>"
    b += item("Ajout d'une agence (POST /agences/ajouter)", f"{U}/agences/ajouter", "200 OK (id: 2)", "sw01_post_agence", F("Test réussi du POST /agences/ajouter dans Swagger UI (Statut 200 OK)"))
    b += item("Consultation de toutes les agences (GET /agences/all)", f"{U}/agences/all", "200 OK", "sw02_get_agences_all", F("Test réussi du GET /agences/all dans Swagger UI (Statut 200 OK)"))
    b += item("Recherche d'une agence par son identifiant (GET /agences/{id})", f"{U}/agences/1", "200 OK (id: 1)", "sw03_get_agence_1", F("Test réussi du GET /agences/1 dans Swagger UI (Statut 200 OK)"))
    b += "<h3 class='pb'>1.2 Contrôleur : ClientController</h3><p>Gestion des comptes clients (nom, prénom, numéro de permis de conduire, coordonnées et date d'inscription).</p>"
    b += item("Ajout d'un nouveau client (POST /clients/ajouter)", f"{U}/clients/ajouter", "200 OK (id: 1)", "sw04_post_client", F("Test réussi du POST /clients/ajouter dans Swagger UI (Statut 200 OK)"))
    b += item("Affichage de la liste de tous les clients (GET /clients/all)", f"{U}/clients/all", "200 OK", "sw05_get_clients_all", F("Test réussi du GET /clients/all dans Swagger UI (Statut 200 OK)"))
    b += "<h3 class='pb'>1.3 Contrôleur : VehiculeController</h3><p>Gestion de la flotte de véhicules (immatriculation, marque, modèle, catégorie, tarif journalier et disponibilité).</p>"
    b += item("Ajout d'un véhicule (POST /vehicules/ajouter)", f"{U}/vehicules/ajouter", "200 OK (id: 1)", "sw06_post_vehicule", F("Test réussi du POST /vehicules/ajouter dans Swagger UI (Statut 200 OK)"))
    b += item("Consultation de tous les véhicules (GET /vehicules/all)", f"{U}/vehicules/all", "200 OK", "sw07_get_vehicules_all", F("Test réussi du GET /vehicules/all dans Swagger UI (Statut 200 OK)"))
    b += item("Consultation d'un véhicule spécifique par ID (GET /vehicules/{id})", f"{U}/vehicules/1", "200 OK (id: 1)", "sw08_get_vehicule_1", F("Test réussi du GET /vehicules/1 dans Swagger UI (Statut 200 OK)"))
    b += item("Modification des informations d'un véhicule (PUT /vehicules/modifier)", f"{U}/vehicules/modifier", "200 OK (Tarif mis à jour à 135 TND, statut LOUE)", "sw09_put_vehicule", F("Test réussi du PUT /vehicules/modifier dans Swagger UI (Statut 200 OK)"))
    b += "<h3 class='pb'>1.4 Contrôleur : ContratController</h3><p>Gestion des contrats de location liant les réservations aux modalités contractuelles (dates, montant total, validation).</p>"
    b += item("Création d'un contrat de location (POST /contrats/ajouter)", f"{U}/contrats/ajouter", "200 OK (id: 1)", "sw10_post_contrat", F("Test réussi du POST /contrats/ajouter dans Swagger UI (Statut 200 OK)"))
    b += item("Liste de tous les contrats de location (GET /contrats/all)", f"{U}/contrats/all", "200 OK", "sw11_get_contrats_all", F("Test réussi du GET /contrats/all dans Swagger UI (Statut 200 OK)"))
    b += item("Recherche d'un contrat spécifique par son ID (GET /contrats/{id})", f"{U}/contrats/1", "200 OK (id: 1)", "sw12_get_contrat_1", F("Test réussi du GET /contrats/1 dans Swagger UI (Statut 200 OK)"))
    return doc("Atelier Swagger et API", b)


# ---------------------------------------------------------------- Postman
def postman():
    b = f"<h1>Tests Postman pour VehiculeController</h1><p class='meta'>{E(AUTEUR)} — {E(CLASSE)}</p>"
    b += ("<div class='note'>Collection : <code>postman/VehiculeController.postman_collection.json</code> (importable dans Postman). "
          "Les captures ci-dessous proviennent de son exécution par <b>Newman</b>, le runner en ligne de commande de Postman.</div>")
    steps = [("1. Ajouter un véhicule (POST)", "Requête POST sur /vehicules/ajouter avec le JSON du véhicule. Résultat : 200 OK, le véhicule est créé avec l'id 1."),
             ("2. Modifier un véhicule (PUT)", "Requête PUT sur /vehicules/modifier avec l'id 1 : le tarif journalier passe de 80 à 90. Résultat : 200 OK."),
             ("3. Afficher tous les véhicules (GET)", "Requête GET sur /vehicules/all. Résultat : 200 OK, la liste contient le véhicule avec le tarif modifié (90)."),
             ("4. Afficher un véhicule par id (GET)", "Requête GET sur /vehicules/1. Résultat : 200 OK, le véhicule d'id 1 est renvoyé."),
             ("5. Supprimer un véhicule (DELETE)", "Requête DELETE sur /vehicules/supprimer/1. Résultat : 200 OK, le véhicule est supprimé (réponse vide).")]
    for k, (t, d) in enumerate(steps, 1):
        b += f"<h2>{E(t)}</h2><p>{E(d)}</p>"
        b += fig(f"pm{k}_postman", t) if (CAP / f"pm{k}_postman.png").exists() else fig(f"pm{k}", t)
    b += "<h2>Résumé de l'exécution</h2>" + fig("pm_resume", "5 requêtes, 10 assertions, 0 échec", "sm")
    return doc("Tests Postman VehiculeController", b)


OUTS = {"Atelier1_SpringBoot.pdf": atelier1, "Workshop_Relations_entre_classes.pdf": workshop,
        "Atelier_Relations.pdf": relations, "Atelier_Swagger_API.pdf": swagger,
        "Tests_Postman_VehiculeController.pdf": postman}

with sync_playwright() as p:
    br = p.chromium.launch(channel="msedge")
    pg = br.new_page()
    for fname, fn in OUTS.items():
        tmp = HERE / f"_{fname}.html"
        tmp.write_text(fn(), encoding="utf-8")
        pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle")
        pg.pdf(path=str(HERE / fname), format="A4", print_background=True,
               display_header_footer=True, header_template="<span></span>",
               footer_template="<div style='font-size:8px;width:100%;text-align:center;color:#888'><span class='pageNumber'></span></div>",
               margin={"top": "14mm", "bottom": "16mm", "left": "14mm", "right": "14mm"})
        tmp.unlink()
        print("OK", fname)
    br.close()
