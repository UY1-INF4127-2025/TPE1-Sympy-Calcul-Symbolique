# -*- coding: utf-8 -*-

"""
TPE : Calcul Symbolique et Utilisation avec Sympy pour l'Optimisation
Objectif : Trouver et classifier les points critiques d'une fonction multivariée.
"""

import sympy as sp

def analyser_fonction(fonction, variables):
    """
    Analyse une fonction donnée pour trouver et classifier ses points critiques.

    Args:
        fonction (sympy.Expr): L'expression de la fonction à analyser.
        variables (list): La liste des variables symboliques de la fonction (ex: [x, y]).
    """
    
    print("="*50)
    print(f"Analyse de la fonction : f({', '.join(map(str, variables))}) = {fonction}")
    print("="*50)

    # 1. Calcul du Gradient
    gradient = [sp.diff(fonction, var) for var in variables]
    print(f"1. Calcul du Gradient (∇f) :\n{gradient}\n")

    # 2. Recherche des Points Critiques
    # 'dict=True' renvoie les solutions sous forme de dictionnaire {variable: valeur}.
    points_critiques = sp.solve(gradient, variables, dict=True)
    print(f"2. Recherche des Points Critiques (∇f = 0) :\n{points_critiques}\n")

    if not points_critiques:
        print("Aucun point critique trouvé.")
        return

    # 3. Calcul de la Matrice Hessienne
    hessienne = sp.Matrix([[sp.diff(fonction, v1, v2) for v1 in variables] for v2 in variables])
    print(f"3. Calcul de la Matrice Hessienne (H) :\n{hessienne}\n")
    
    # Déterminant de la Hessienne
    det_hessienne = hessienne.det()
    print(f"   - Déterminant de la Hessienne : det(H) = {det_hessienne}\n")

    # 4. Classification des Points Critiques
    print("4. Classification des Points Critiques :")
    
    # Le terme f_xx correspond à H[0,0]
    f_xx = hessienne[0, 0]

    for i, point in enumerate(points_critiques):
        print(f"\n--- Analyse du point critique n°{i+1}: {point} ---")
        
        # On évalue le déterminant et f_xx en substituant les valeurs du point critique
        # .subs(point) remplace les symboles (x, y) par leurs valeurs dans le dictionnaire 'point'.
        val_det = det_hessienne.subs(point)
        val_fxx = f_xx.subs(point)
        
        print(f"   - Valeur du déterminant en ce point : {val_det}")
        print(f"   - Valeur de ∂²f/∂x² en ce point : {val_fxx}")

        # Application du test des dérivées secondes
        if val_det > 0:
            if val_fxx > 0:
                print("   => Conclusion : C'est un MINIMUM LOCAL.")
            elif val_fxx < 0:
                print("   => Conclusion : C'est un MAXIMUM LOCAL.")
            else: # val_fxx == 0
                print("   => Conclusion : Le test n'est pas concluant (f_xx = 0).")
        elif val_det < 0:
            print("   => Conclusion : C'est un POINT SELLE.")
        else: # val_det == 0
            print("   => Conclusion : Le test n'est pas concluant (Déterminant nul).")


if __name__ == "__main__":
    # Définition des symboles (variables)
    x, y = sp.symbols('x y')

    # Choix de la fonction à optimiser
    # Exemple 1 : Une fonction simple avec un minimum clair
    # f = (x - 2)**2 + (y - 3)**2
    
    # Exemple 2 : Une fonction avec plusieurs points critiques (minimum et point selle)
    f = x**4 + y**4 - 4*x*y + 1

    # Lancer l'analyse
    analyser_fonction(fonction=f, variables=[x, y])