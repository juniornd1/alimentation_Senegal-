from flask import Flask, render_template, jsonify
from pymongo import MongoClient
from bson import json_util
import json

app = Flask(__name__)

client = MongoClient("mongodb://localhost:27017/")
db = client["alimentation_senegal"]

def parse(data):
    return json.loads(json_util.dumps(data))

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/q1")
def q1():
    pipeline = [
        { "$match": { "adresse.ville": "Dakar" } },
        { "$lookup": { "from": "plats", "localField": "_id", "foreignField": "restaurant_id", "as": "plats" } },
        { "$project": { "_id": 0, "nom": 1, "note_moyenne": 1, "plats": { "$map": { "input": "$plats", "as": "p", "in": { "nom": "$$p.nom", "prix": "$$p.prix" } } } } },
        { "$sort": { "note_moyenne": -1 } }
    ]
    return jsonify(parse(list(db.restaurants.aggregate(pipeline))))

@app.route("/api/q2")
def q2():
    pipeline = [
        { "$match": { "statut": "livrée" } },
        { "$group": { "_id": "$client_id", "total_depense": { "$sum": "$total" }, "nb_commandes": { "$sum": 1 }, "moyenne_par_commande": { "$avg": "$total" } } },
        { "$lookup": { "from": "clients", "localField": "_id", "foreignField": "_id", "as": "client" } },
        { "$unwind": "$client" },
        { "$project": { "_id": 0, "client": { "$concat": ["$client.prenom", " ", "$client.nom"] }, "total_depense": 1, "nb_commandes": 1, "moyenne_par_commande": { "$round": ["$moyenne_par_commande", 0] } } },
        { "$sort": { "total_depense": -1 } }
    ]
    return jsonify(parse(list(db.commandes.aggregate(pipeline))))

@app.route("/api/q3")
def q3():
    pipeline = [
        { "$unwind": "$articles" },
        { "$group": { "_id": "$articles.plat_id", "nom_plat": { "$first": "$articles.nom_plat" }, "quantite_totale": { "$sum": "$articles.quantite" }, "prix_moyen": { "$avg": "$articles.prix_unitaire" } } },
        { "$lookup": { "from": "plats", "localField": "_id", "foreignField": "_id", "as": "plat_info" } },
        { "$unwind": "$plat_info" },
        { "$lookup": { "from": "restaurants", "localField": "plat_info.restaurant_id", "foreignField": "_id", "as": "restaurant" } },
        { "$unwind": { "path": "$restaurant", "preserveNullAndEmptyArrays": True } },
        { "$project": { "_id": 0, "nom_plat": 1, "quantite_totale": 1, "prix_moyen": { "$round": ["$prix_moyen", 0] }, "restaurant": { "$ifNull": ["$restaurant.nom", "Non assigné"] } } },
        { "$sort": { "quantite_totale": -1 } },
        { "$limit": 3 }
    ]
    return jsonify(parse(list(db.commandes.aggregate(pipeline))))

@app.route("/api/q4")
def q4():
    pipeline = [
        { "$match": { "statut": "livrée" } },
        { "$group": { "_id": "$mode_paiement", "total_mode": { "$sum": "$total" } } },
        { "$group": { "_id": None, "modes": { "$push": { "mode": "$_id", "total": "$total_mode" } }, "total_general": { "$sum": "$total_mode" } } },
        { "$unwind": "$modes" },
        { "$project": { "_id": 0, "mode_paiement": "$modes.mode", "total": "$modes.total", "pourcentage": { "$round": [{ "$multiply": [{ "$divide": ["$modes.total", "$total_general"] }, 100] }, 1] } } },
        { "$sort": { "total": -1 } }
    ]
    return jsonify(parse(list(db.commandes.aggregate(pipeline))))

@app.route("/api/q5")
def q5():
    pipeline = [
        { "$unwind": "$articles" },
        { "$lookup": { "from": "plats", "localField": "articles.plat_id", "foreignField": "_id", "as": "plat_info" } },
        { "$unwind": "$plat_info" },
        { "$group": { "_id": "$client_id", "tous_ingredients": { "$addToSet": "$plat_info.ingredients" } } },
        { "$match": { "$and": [ { "tous_ingredients": { "$elemMatch": { "$elemMatch": { "$eq": "tofu" } } } }, { "tous_ingredients": { "$elemMatch": { "$elemMatch": { "$eq": "poisson" } } } } ] } },
        { "$lookup": { "from": "clients", "localField": "_id", "foreignField": "_id", "as": "client" } },
        { "$unwind": "$client" },
        { "$project": { "_id": 0, "client": { "$concat": ["$client.prenom", " ", "$client.nom"] }, "ville": "$client.ville" } }
    ]
    return jsonify(parse(list(db.commandes.aggregate(pipeline))))

@app.route("/api/q6")
def q6():
    pipeline = [
        { "$facet": {
            "repartition_statuts": [ { "$group": { "_id": "$statut", "nombre": { "$sum": 1 } } }, { "$sort": { "nombre": -1 } } ],
            "revenus_par_mois": [ { "$match": { "statut": "livrée" } }, { "$group": { "_id": { "mois": { "$month": "$date_commande" }, "annee": { "$year": "$date_commande" } }, "total_mensuel": { "$sum": "$total" } } }, { "$sort": { "_id.annee": 1, "_id.mois": 1 } } ],
            "top3_clients": [ { "$lookup": { "from": "clients", "localField": "client_id", "foreignField": "_id", "as": "client" } }, { "$unwind": "$client" }, { "$group": { "_id": "$client_id", "nom_client": { "$first": { "$concat": ["$client.prenom", " ", "$client.nom"] } }, "points_fidelite": { "$first": "$client.points_fidelite" } } }, { "$sort": { "points_fidelite": -1 } }, { "$limit": 3 } ]
        }}
    ]
    return jsonify(parse(list(db.commandes.aggregate(pipeline))))

@app.route("/api/q7")
def q7():
    pipeline = [
        { "$geoNear": { "near": { "type": "Point", "coordinates": [-17.480, 14.720] }, "distanceField": "distance_metres", "spherical": True } },
        { "$project": { "_id": 0, "nom": 1, "ville": "$adresse.ville", "distance_metres": { "$round": ["$distance_metres", 0] } } },
        { "$limit": 2 }
    ]
    return jsonify(parse(list(db.restaurants.aggregate(pipeline))))

@app.route("/api/q8")
def q8():
    pipeline = [
        { "$match": { "statut": "livrée", "livreur_id": { "$ne": None } } },
        { "$group": { "_id": "$livreur_id", "nb_livraisons": { "$sum": 1 }, "temps_moyen": { "$avg": "$delai_livraison_minutes" } } },
        { "$lookup": { "from": "livreurs", "localField": "_id", "foreignField": "_id", "as": "livreur" } },
        { "$unwind": "$livreur" },
        { "$project": { "_id": 0, "nom": "$livreur.nom", "nb_livraisons": 1, "temps_moyen": { "$round": ["$temps_moyen", 0] }, "note_moyenne": "$livreur.note_moyenne" } },
        { "$sort": { "nb_livraisons": -1 } }
    ]
    return jsonify(parse(list(db.commandes.aggregate(pipeline))))

@app.route("/api/q9")
def q9():
    pipeline = [
        { "$unwind": "$articles" },
        { "$lookup": { "from": "plats", "localField": "articles.plat_id", "foreignField": "_id", "as": "plat_info" } },
        { "$unwind": "$plat_info" },
        { "$match": { "plat_info.regime": { "$in": ["vegetarien", "vegan"] } } },
        { "$group": { "_id": "$_id" } },
        { "$count": "nb_commandes_veg" }
    ]
    return jsonify(parse(list(db.commandes.aggregate(pipeline))))

@app.route("/api/q10")
def q10():
    client_cible = db.clients.find_one({ "nom": "Sarr", "prenom": "Ousmane" })
    plats_client = []
    for cmd in db.commandes.find({ "client_id": client_cible["_id"] }):
        for art in cmd["articles"]:
            plats_client.append(art["plat_id"])

    pipeline = [
        { "$unwind": "$articles" },
        { "$lookup": { "from": "clients", "localField": "client_id", "foreignField": "_id", "as": "client" } },
        { "$unwind": "$client" },
        { "$match": { "client.ville": client_cible["ville"], "client_id": { "$ne": client_cible["_id"] } } },
        { "$group": { "_id": None, "plats_similaires": { "$addToSet": "$articles.plat_id" } } },
        { "$project": { "_id": 0, "recommandations": { "$setDifference": ["$plats_similaires", plats_client] } } },
        { "$lookup": { "from": "plats", "localField": "recommandations", "foreignField": "_id", "as": "plats_recommandes" } },
        { "$project": { "plats_recommandes": { "$map": { "input": "$plats_recommandes", "as": "p", "in": { "nom": "$$p.nom", "prix": "$$p.prix", "categorie": "$$p.categorie" } } } } }
    ]
    return jsonify(parse(list(db.commandes.aggregate(pipeline))))

if __name__ == "__main__":
    app.run(debug=True)