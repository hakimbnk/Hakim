# Système de Gestion des Annonces avec Demandes d'Achat

## Description
Ce projet est une application web Flask qui permet aux utilisateurs de publier des annonces et de gérer les demandes d'achat de leurs annonces.

## Fonctionnalités

### Pour les Vendeurs
- **Publier des annonces** : Ajouter des annonces avec titre, prix, description et image
- **Gérer les demandes** : Voir toutes les demandes d'achat pour leurs annonces
- **Accepter/Refuser** : Accepter ou refuser les demandes d'achat
- **Suivi des statuts** : Voir le statut de chaque annonce (disponible, en attente, vendue, refusée)

### Pour les Acheteurs
- **Parcourir les annonces** : Voir toutes les annonces disponibles
- **Faire des demandes** : Demander à acheter une annonce
- **Gérer les favoris** : Ajouter/supprimer des annonces aux favoris

## Structure de la Base de Données

### Table `annonce`
- `id` : Identifiant unique de l'annonce
- `titre` : Titre de l'annonce
- `prix` : Prix de l'annonce
- `description` : Description détaillée
- `image` : Chemin vers l'image
- `user_id` : ID du vendeur
- `username` : Nom du vendeur
- `etat` : Statut de l'annonce (0=disponible, 1=vendue, 2=en attente, 3=refusée)

### Table `demandes_achat`
- `id` : Identifiant unique de la demande
- `annonce_id` : ID de l'annonce demandée
- `user_id` : ID du vendeur
- `acheteur_id` : ID de l'acheteur
- `acheteur_nom` : Nom de l'acheteur
- `statut` : Statut de la demande (1=acceptée, 2=en attente, 3=refusée)
- `date_demande` : Date de la demande

## Installation et Configuration

1. **Prérequis**
   - Python 3.7+
   - MySQL/MariaDB
   - XAMPP (recommandé pour Windows)

2. **Installation des dépendances**
   ```bash
   pip install flask mysql-connector-python werkzeug
   ```

3. **Configuration de la base de données**
   - Créer une base de données nommée `auth`
   - Exécuter le script `test_db.py` pour créer les tables nécessaires

4. **Lancement de l'application**
   ```bash
   python index.py
   ```

## Utilisation

### Connexion
- Accéder à `/login` pour se connecter
- Créer un compte via `/register` si nécessaire

### Gestion des Annonces
- **Ajouter une annonce** : `/pageannonce`
- **Voir toutes les annonces** : `/annonce`
- **Modifier une annonce** : `/pagemodif`
- **Supprimer une annonce** : `/suppannonce?id=<id>`

### Gestion des Demandes
- **Voir mes demandes** : `/mesdemandes` (pour les vendeurs)
- **Accepter une demande** : `/acceptdemande/<annonce_id>`
- **Refuser une demande** : `/refusedemande/<annonce_id>`

### Favoris
- **Ajouter aux favoris** : `/favoris/<annonce_id>`
- **Voir mes favoris** : `/pagefav`
- **Supprimer des favoris** : `/removefav/<annonce_id>`

## Statuts des Annonces

- **0** : Disponible (pas de demande)
- **1** : Vendue (demande acceptée)
- **2** : En attente (demande en cours)
- **3** : Refusée (demande refusée)

## Statuts des Demandes

- **1** : Acceptée
- **2** : En attente
- **3** : Refusée

## Sécurité
- Vérification des sessions utilisateur
- Protection contre l'accès non autorisé aux annonces
- Validation des données d'entrée

## Support
Pour toute question ou problème, vérifiez que :
1. La base de données est correctement configurée
2. Toutes les tables existent
3. Les permissions MySQL sont correctes
4. Le serveur XAMPP est démarré
