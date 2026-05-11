use alimentation_senegal

db.restaurants.drop()
db.plats.drop()
db.clients.drop()
db.livreurs.drop()
db.commandes.drop()

db.restaurants.insertMany([
  { "nom": "Chez Fatou - Thiéboudienne", "adresse": { "rue": "Rue 10", "ville": "Dakar", "quartier": "Ouakam", "coordinates": { "type": "Point", "coordinates": [-17.476, 14.716] } }, "telephone": "77 123 45 01", "specialites": ["Thiéboudienne", "Yassa Poulet"], "note_moyenne": 4.5, "zone_livraison": ["Dakar", "Pikine", "Guédiawaye"], "ouvert": true },
  { "nom": "La Marmite de Mame Diarra", "adresse": { "ville": "Dakar", "quartier": "Mermoz", "coordinates": { "type": "Point", "coordinates": [-17.472, 14.710] } }, "specialites": ["Mafé", "Soupe Kandia", "Thiéboudienne"], "note_moyenne": 4.8, "zone_livraison": ["Dakar", "Almadies"], "ouvert": true },
  { "nom": "Dibi Star Thiès", "adresse": { "ville": "Thiès", "quartier": "Centre", "coordinates": { "type": "Point", "coordinates": [-16.924, 14.802] } }, "specialites": ["Dibi", "Yassa Poisson"], "note_moyenne": 4.2, "zone_livraison": ["Thiès", "Tivaouane"], "ouvert": true },
  { "nom": "Saint-Louis Plateau", "adresse": { "ville": "Saint-Louis", "quartier": "Île", "coordinates": { "type": "Point", "coordinates": [-16.503, 16.025] } }, "specialites": ["Caldou", "Soupe Kandia", "Thiéboudienne"], "note_moyenne": 4.6, "zone_livraison": ["Saint-Louis", "Ndiareme"], "ouvert": false }
])

db.plats.insertMany([
  { "nom": "Thiéboudienne Poisson", "categorie": "plat_principal", "prix": 3500, "ingredients": ["riz", "poisson", "légumes", "tomate", "oignon"], "regime": ["sans lactose"], "preparation_minutes": 45, "calories": 850 },
  { "nom": "Yassa Poulet", "categorie": "plat_principal", "prix": 3000, "ingredients": ["poulet", "oignon", "citron", "moutarde"], "regime": [], "preparation_minutes": 30, "calories": 720 },
  { "nom": "Mafé Tofu", "categorie": "plat_principal", "prix": 2800, "ingredients": ["tofu", "pâte arachide", "légumes"], "regime": ["vegetarien", "vegan"], "preparation_minutes": 40, "calories": 680 },
  { "nom": "Dibi Mouton", "categorie": "grillade", "prix": 4500, "ingredients": ["mouton", "moutarde", "oignon"], "regime": ["sans gluten"], "preparation_minutes": 25, "calories": 950 },
  { "nom": "Caldou (Poisson)", "categorie": "plat_principal", "prix": 4000, "ingredients": ["poisson", "légumes", "plantain"], "regime": [], "preparation_minutes": 50, "calories": 800 }
])

db.clients.insertMany([
  { "prenom": "Ousmane", "nom": "Sarr", "email": "ousmane.sarr@example.sn", "telephone": "77 111 22 33", "ville": "Dakar", "adresse_coord": { "type": "Point", "coordinates": [-17.480, 14.720] }, "points_fidelite": 150, "date_inscription": new Date("2024-01-15") },
  { "prenom": "Aïssatou", "nom": "Ndiaye", "email": "aissatou.ndiaye@example.sn", "telephone": "78 222 33 44", "ville": "Dakar", "adresse_coord": { "type": "Point", "coordinates": [-17.465, 14.708] }, "points_fidelite": 320, "date_inscription": new Date("2023-09-10") },
  { "prenom": "Ibrahima", "nom": "Fall", "telephone": "70 333 44 55", "ville": "Thiès", "adresse_coord": { "type": "Point", "coordinates": [-16.924, 14.802] }, "points_fidelite": 45, "date_inscription": new Date("2024-06-20") },
  { "prenom": "Fatou", "nom": "Diop", "ville": "Saint-Louis", "adresse_coord": { "type": "Point", "coordinates": [-16.503, 16.025] }, "points_fidelite": 210, "date_inscription": new Date("2023-12-01") }
])

db.livreurs.insertMany([
  { "nom": "Moussa Diagne", "telephone": "70 111 22 33", "zone": "Dakar", "nb_livraisons": 128, "note_moyenne": 4.9, "disponible": true },
  { "nom": "Ndeye Diallo", "telephone": "78 222 33 44", "zone": "Dakar", "nb_livraisons": 94, "note_moyenne": 4.7, "disponible": true },
  { "nom": "Aliou Sene", "telephone": "76 333 44 55", "zone": "Thiès", "nb_livraisons": 45, "note_moyenne": 4.5, "disponible": false }
])

let p = db.plats.find().toArray()
let c = db.clients.find().toArray()
let l = db.livreurs.find().toArray()

db.commandes.insertMany([
  { "client_id": c[0]._id, "date_commande": new Date("2025-06-10T12:30:00Z"), "statut": "livrée", "mode_paiement": "Mobile Money", "total": 6500, "articles": [ { "plat_id": p[0]._id, "quantite": 1, "prix_unitaire": 3500, "nom_plat": "Thiéboudienne Poisson" }, { "plat_id": p[1]._id, "quantite": 1, "prix_unitaire": 3000, "nom_plat": "Yassa Poulet" } ], "livreur_id": l[0]._id, "delai_livraison_minutes": 35 },
  { "client_id": c[1]._id, "date_commande": new Date("2025-06-11T19:15:00Z"), "statut": "en_cours", "mode_paiement": "Carte", "total": 2800, "articles": [ { "plat_id": p[2]._id, "quantite": 1, "prix_unitaire": 2800, "nom_plat": "Mafé Tofu" } ], "livreur_id": l[1]._id, "delai_livraison_minutes": null },
  { "client_id": c[1]._id, "date_commande": new Date("2025-06-05T13:00:00Z"), "statut": "livrée", "mode_paiement": "Mobile Money", "total": 4500, "articles": [ { "plat_id": p[3]._id, "quantite": 1, "prix_unitaire": 4500, "nom_plat": "Dibi Mouton" } ], "livreur_id": l[0]._id, "delai_livraison_minutes": 28 },
  { "client_id": c[2]._id, "date_commande": new Date("2025-06-12T20:00:00Z"), "statut": "annulée", "mode_paiement": "Espèces", "total": 4000, "articles": [ { "plat_id": p[4]._id, "quantite": 1, "prix_unitaire": 4000, "nom_plat": "Caldou" } ], "livreur_id": null, "delai_livraison_minutes": null }
])

db.restaurants.createIndex({ "adresse.coordinates": "2dsphere" })

print("Import terminé !")
print("restaurants :", db.restaurants.countDocuments())
print("plats       :", db.plats.countDocuments())
print("clients     :", db.clients.countDocuments())
print("livreurs    :", db.livreurs.countDocuments())
print("commandes   :", db.commandes.countDocuments())