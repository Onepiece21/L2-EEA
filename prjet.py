import math
#FONCTION SAISIR DU RAYON 
def saisir_rayon():
    r=float(input("entrer le rayon: "))
    while r<0:
        print("veuillez entrer un réel positif")
        r=float(intput("entrer le rayon: "))
    return r
def paramètre(r)
    return 2*math.pi*r
#FONCTION AFFICHER
def afficher(r,p,s):
    print("le rayon est:" ,r)
    print("la surface est:" ,s)
    print("le périmètre est:" ,p)
 
#FONCTION PRINCIPALE
def main():
    rayon=saisir_rayon()
    perimètre(rayon)
    surface (rayon)
    afficher(rayon,p,s)
main()
