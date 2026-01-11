============================================================
           SYSTEME DE SCORING CREDIT BANCAIRE
============================================================

1. DESCRIPTION DU PROJET
------------------------
Ce projet est une solution de Machine Learning permettant 
d'evaluer le risque de credit d'un client. Le modele utilise 
l'algorithme XGBoost et atteint une precision de 80.43%.

2. PERFORMANCES DU MODELE
-------------------------
- Precision globale (Accuracy) : 80.43%
- Seuil de decision optimal : 0.499
- Modele enregistre : final_scoring_model.pkl

3. STRUCTURE DES FICHIERS
-------------------------
- app.py                  : Interface utilisateur (Streamlit)
- final_scoring_model.pkl : Modele entraine
- requirements.txt        : Liste des dependances Python
- Dockerfile              : Configuration pour conteneur Docker
- readme.txt              : Guide d'utilisation (ce fichier)

4. EXECUTION AVEC STREAMLIT (MODE LOCAL)
----------------------------------------
Etape 1 : Installer les bibliotheques necessaires
   Command : pip install -r requirements.txt

Etape 2 : Lancer l'application
   Command : streamlit run app.py

Etape 3 : Acceder a l'interface
   Ouvrez votre navigateur a l'adresse : http://localhost:8501

5. EXECUTION AVEC DOCKER (MODE CONTENEUR)
-----------------------------------------
Etape 1 : Construire l'image Docker
   Command : docker build -t bank-scoring .

Etape 2 : Lancer le conteneur
   Command : docker run -p 8501:8501 bank-scoring

Etape 3 : Acceder a l'interface
   Ouvrez votre navigateur a l'adresse : http://localhost:8501

6. FONCTIONNALITES CLES
-----------------------
- Saisie securisee des variables numeriques (A1 a A4).
- Selection des variables categorielles (A5 a A7).
- Calcul automatique de l'Indice de Confiance de l'IA.
- Verdict immediat : CREDIT ACCORDE ou CREDIT REFUSE.

7. NOTES TECHNIQUES
-------------------
L'indice de confiance indique la certitude du modele. 
Si l'indice est inferieur a 30%, il est recommande de 
proceder a une expertise humaine du dossier client.

------------------------------------------------------------
PROJET DE DEPLOIEMENT ML - 2026           TAOUFIQ BOUNOUS
------------------------------------------------------------
		GITHUB : @TAW-FI9