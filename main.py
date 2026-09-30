from noeud import Noeud 
# Creation de l'expression :
# 4. exp(2+y)
exp = Noeud("exp")
addition = Noeud("+")
deux= Noeud(2)
y = Noeud("y")
addition.ajouter_enfant(deux)
addition.ajouter_enfant(y)
exp.ajouter_enfant(addition)
# Affichage de l'expression polonaise 
print("Expresssion polonaise :",exp.afficher_polonaise())
# Évaluation pour y = 1
print("Évaluation pour y = 1 :",exp.evaluer({"y": 1}))
# Évaluation pour y = 2
print("Évaluation pour y = 2 :",exp.evaluer({"y": 2}))
# Test avec une variable manquante
try:
   print(exp.evaluer({}))
except ValueError as e:
   print("Erreur :", e)
# Tracé de exp(2+y)
valeurs = [i / 10 for i in range(-30, 31)]
exp.tracer("y", valeurs)
# Dérivée
derivee = exp.derivee("y")
print("Dérivée :")
print(derivee.afficher_polonaise())
# Simplification de la dérivée
derivee_simple = derivee.simplifiee()
print("Dérivée simplifiée :")
print(derivee_simple.afficher_polonaise())
# Évaluation de la dérivée pour y = 1
print("Évaluation de la dérivée pour y = 1 :",derivee_simple.evaluer({"y": 1}))
