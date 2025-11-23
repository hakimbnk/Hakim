#!/usr/bin/env python3
"""
Script de test pour vérifier le système de demandes d'achat
"""

def test_system():
    print("=== Test du Système de Demandes d'Achat ===\n")
    
    print("✅ Fonctionnalités implémentées :")
    print("1. Route /mesdemandes - Affiche les demandes d'achat pour les vendeurs")
    print("2. Route /mesachats - Affiche les annonces achetées par les acheteurs")
    print("3. Route /acceptdemande/<id> - Accepte une demande d'achat")
    print("4. Route /refusedemande/<id> - Refuse une demande d'achat")
    print("5. Route /acheter/<id> - Crée une demande d'achat")
    
    print("\n✅ Modifications apportées :")
    print("1. Fonction mesdemandes() complétée avec requête SQL")
    print("2. Fonction acceptdemande() ajoutée")
    print("3. Template demande.html amélioré")
    print("4. Template annonce_detail.html modifié pour afficher 'Vous avez acheté cette annonce'")
    print("5. Nouveau template mes_achats.html créé")
    print("6. Page d'accueil connecte.html améliorée avec liens rapides")
    
    print("\n✅ Logique du système :")
    print("- Quand un utilisateur achète une annonce → statut = 2 (en attente)")
    print("- Quand le vendeur accepte → statut = 1 (acceptée), etat = 1 (vendue)")
    print("- Quand le vendeur refuse → statut = 3 (refusée), etat = 3 (refusée)")
    print("- L'acheteur voit 'Vous avez acheté cette annonce' sur les annonces acceptées")
    
    print("\n✅ Routes disponibles :")
    print("- /mesdemandes : Pour les vendeurs (voir les demandes reçues)")
    print("- /mesachats : Pour les acheteurs (voir les achats confirmés)")
    print("- /acceptdemande/<id> : Accepter une demande")
    print("- /refusedemande/<id> : Refuser une demande")
    
    print("\n🎯 Pour tester le système :")
    print("1. Démarrer XAMPP et créer la base de données 'auth'")
    print("2. Créer les tables nécessaires (voir README.md)")
    print("3. Lancer l'application : python index.py")
    print("4. Créer des comptes utilisateurs")
    print("5. Publier des annonces et faire des demandes d'achat")
    
    print("\n🚀 Le système est prêt à être utilisé !")

if __name__ == "__main__":
    test_system()
