import math 
import matplotlib.pyplot as plt
class Noeud :
    # 1. définition la classe Noeud
    def __init__(self,valeur):
        self.valeur=valeur 
        self.enfants=[]
    # 2. Ajouter un noeud à la liste des noeuds enfants
    def ajouter_enfant(self,noeud):
        self.enfants.append(noeud)
    # 3. aﬀicher l’expression mathématique polonaise
    def afficher_polonaise(self):
        if not self.enfants:
            return str(self.valeur)
        resultat=str(self.valeur)
        for enfant in self.enfants:
            resultat = resultat+ " "+ enfant.afficher_polonaise()
        return resultat
    # 5. Evaluer l’expression pour des variables de l’expression
    def evaluer(self,variables):
        # Constante
        if isinstance(self.valeur,(int,float)):
            return float(self.valeur)
        # Variables 
        if self.valeur not in ["+","-","*","/","exp","log","sin","cos"]:
            if self.valeur not in variables :
                raise  ValueError(f"la valeur de la variable '{self.valeur}' n'est pas fournie")
            return float(variables[self.valeur])
        # Opérateurs binaires
        if self.valeur=="+":
            return self.enfants[0].evaluer(variables)+self.enfants[1].evaluer(variables)
        if self.valeur=="-":
            return self.enfants[0].evaluer(variables)-self.enfants[1].evaluer(variables)
        if self.valeur=="*":
            return self.enfants[0].evaluer(variables)*self.enfants[1].evaluer(variables)
        if self.valeur=="/":
            return self.enfants[0].evaluer(variables)/self.enfants[1].evaluer(variables)
        # Opérateurs generales :
        if self.valeur=="exp":
             return math.exp(self.enfants[0].evaluer(variables))
        if self.valeur=="log":
            return math.log(self.enfants[0].evaluer(variables))
        if self.valeur=="sin":
            return math.sin(self.enfants[0].evaluer(variables))
        if self.valeur=="cos":
            return math.cos(self.enfants[0].evaluer(variables))
        raise ValueError(f"Operation innconu :{self.valeur}")
    # 6. Tracer l'expression en fonction de la variable donnée
    def tracer(self,variable,valeurs):
        resultats=[]
        for valeur in valeurs:
            resultats.append(self.evaluer({variable :valeur}))
        plt.plot(valeurs,resultats)
        plt.xlabel(variable)
        plt.ylabel("f("+ variable +")")
        plt.grid()
        plt.show()
    # 7. Simplifie l'arbre d'expression
    def simplifiee(self): 
        # Copier les feuilles
        if len(self.enfants) == 0:
            return Noeud(self.valeur)
        # Simplifier les enfants
        enfants = [enfant.simplifiee()for enfant in self.enfants]
        resultat = Noeud(self.valeur)
        for enfant in enfants:
            resultat.ajouter_enfant(enfant)
            # Simplifications de l'addition
        if self.valeur == "+":
            a, b = enfants
            if isinstance(a.valeur, (int, float)) and a.valeur == 0:
                return b
            if isinstance(b.valeur, (int, float)) and b.valeur == 0:
                return a
        # Simplifications de la multiplication
        if self.valeur == "*":
            a, b = enfants
            if isinstance(a.valeur, (int, float)) and a.valeur == 0:
                return Noeud(0)
            if isinstance(b.valeur, (int, float)) and b.valeur == 0:
                return Noeud(0)
            if isinstance(a.valeur, (int, float)) and a.valeur == 1:
                return b
            if isinstance(b.valeur, (int, float)) and b.valeur == 1:
                return a
        # Calculer les opérations constantes
        if all( isinstance(enfant.valeur, (int, float))
            and len(enfant.enfants) == 0
            for enfant in enfants):
            try:
                return Noeud(resultat.evaluer({}))
            except (ValueError, ZeroDivisionError):
                pass
        return resultat
    # 8.Dérivé
    def derivee(self, variable):
        # Constante
        if isinstance(self.valeur, (int, float)):
            return Noeud(0)
        # Variable
        if self.valeur not in ["+", "-", "*", "/", "exp", "log", "sin", "cos"]:
            if self.valeur == variable:
                return Noeud(1)
            return Noeud(0)
        # Dérivée des enfants
        if self.valeur == "+":
            resultat = Noeud("+")
            resultat.ajouter_enfant(self.enfants[0].derivee(variable))
            resultat.ajouter_enfant(self.enfants[1].derivee(variable))
            return resultat
        elif self.valeur == "-":
            resultat = Noeud("-")
            resultat.ajouter_enfant(self.enfants[0].derivee(variable))
            resultat.ajouter_enfant(self.enfants[1].derivee(variable))
            return resultat
        elif self.valeur == "*":
            # (u*v)' = u'*v + u*v'
            u = self.enfants[0]
            v = self.enfants[1]
            gauche = Noeud("*")
            gauche.ajouter_enfant(u.derivee(variable))
            gauche.ajouter_enfant(v)
            droite = Noeud("*")
            droite.ajouter_enfant(u)
            droite.ajouter_enfant(v.derivee(variable))
            resultat = Noeud("+")
            resultat.ajouter_enfant(gauche)
            resultat.ajouter_enfant(droite)
            return resultat
        elif self.valeur == "exp":
            # (exp(u))' = u' * exp(u)
            u = self.enfants[0]
            resultat = Noeud("*")
            resultat.ajouter_enfant(u.derivee(variable))
            resultat.ajouter_enfant(self)
            return resultat
        elif self.valeur == "log":
            # (log(u))' = u' / u
            u = self.enfants[0]
            resultat = Noeud("/")
            resultat.ajouter_enfant(u.derivee(variable))
            resultat.ajouter_enfant(u)
            return resultat
        elif self.valeur == "sin":
            # (sin(u))' = u' * cos(u)
            u = self.enfants[0]
            cos_u = Noeud("cos")
            cos_u.ajouter_enfant(u)
            resultat = Noeud("*")
            resultat.ajouter_enfant(u.derivee(variable))
            resultat.ajouter_enfant(cos_u)
            return resultat
        elif self.valeur == "cos":
            # (cos(u))' = -u' * sin(u)
            u = self.enfants[0]
            sin_u = Noeud("sin")
            sin_u.ajouter_enfant(u)
            moins_un = Noeud(-1)
            resultat = Noeud("*")
            resultat.ajouter_enfant(moins_un)
            produit = Noeud("*")
            produit.ajouter_enfant(u.derivee(variable))
            produit.ajouter_enfant(sin_u)
            resultat.ajouter_enfant(produit)
            return resultat


