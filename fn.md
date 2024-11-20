# Programmation fonctionnelle en Python : Les itérateurs, générateurs et expressions

# **Itérateurs**

Un **itérateur** est un objet qui représente un flux de données, délivrant un élément à la fois.
#### Méthodes d’un itérateur :

-   `__next__()`: retourne le prochain élément.
-   Si le flux est épuisé, `__next__()` lève l’exception `StopIteration`.

Exemple :

    L = [1, 2, 3]
    it = iter(L)
    print(next(it))  # 1
    print(next(it))  # 2


Un **itérable** est un objet pour lequel Python peut créer un itérateur à l’aide de `iter()`.

# **Listes en compréhension et générateurs**
Deux opérations courantes :

1.  Appliquer une transformation sur chaque élément.
2.  Filtrer certains éléments.

#### Liste en compréhension : **Retourne une liste** 
    nombres = [x**2 for x in range(10) if x % 2 == 0]
#### Générateur :  **Retourne un itérateur** 


     gen = (x**2 for x in range(10) if x % 2 == 0)
Différence : Les **générateurs** ne calculent les éléments qu’à la demande. Ils sont préférés pour les flux de données très grands ou infinis.

# **Générateurs**
Un **générateur** est une fonction spéciale qui retourne un itérateur avec le mot-clé `yield`.

    def compte(n):
        for i in range(n):
            yield i
    
    gen = compte(3)
    print(next(gen))  # 0
    print(next(gen))  # 1
## Passer des valeurs à un générateur
On peut utiliser la méthode `send()` pour envoyer une valeur à l’intérieur du générateur.

    def compteur(maximum):
        i = 0
        while i < maximum:
            val = (yield i)
            if val:
                i = val
            else:
                i += 1
    
    gen = compteur(10)
    print(next(gen))  # 0
    print(gen.send(5))  # 5

## Fonctions intégrées pour itérateurs

`map(f, iterable)`: Applique une fonction à chaque élément.

    print(list(map(str.upper, ['bonjour', 'le monde'])))
    # ['BONJOUR', 'LE MONDE']
    
`filter(predicate, iterable):` Filtre les éléments selon une condition.

    print(list(filter(lambda x: x % 2 == 0, range(10))))
    # [0, 2, 4, 6, 8]
    
`enumerate(iterable, start=0)`: Associe un index à chaque élément.
    
    for i, val in enumerate(['a', 'b']):
	    print(i, val)
    # 0 a
    # 1 b

    
`zip(iterA, iterB)`: Associe des éléments de plusieurs itérables.

    print(list(zip(['a', 'b'], [1, 2])))
    # [('a', 1), ('b', 2)]

# Module itertools
Le module itertools fournit des outils avancés pour travailler avec les itérateurs.
**Flux infini** :

    import itertools
    print(list(itertools.islice(itertools.count(0, 2), 5)))
    # [0, 2, 4, 6, 8]

**Combinaisons** :

    print(list(itertools.combinations([1, 2, 3], 2)))
    # [(1, 2), (1, 3), (2, 3)]

**Cycle** :

    for i, val in zip(range(5), itertools.cycle(['a', 'b'])):
        print(val)
    # a, b, a, b, a

# **Expressions lambda**
Les **expressions lambda** permettent de définir des fonctions anonymes :

    carre = lambda x: x**2
    print(carre(4))  # 16

Utilisation dans `map` ou `filter` :

    nombres = [1, 2, 3, 4]
    carres = map(lambda x: x**2, nombres)
    print(list(carres))  # [1, 4, 9, 16]

# Exemples
## Map
**Exemple simple avec une fonction :**

    def double(x):
       return x * 2
   
	   nombres = [1, 2, 3, 4]
	   resultat = map(double, nombres)  # double sera appliqué à chaque élément
	   print(list(resultat))
	   # [2, 4, 6, 8]

Exemple avec une fonction lambda :

    nombres = [1, 2, 3, 4]
    resultat = map(lambda x: x**2, nombres)  # Élévation au carré
    print(list(resultat))
    # [1, 4, 9, 16]

Exemple avec plusieurs itérables :

    a = [1, 2, 3]
    b = [4, 5, 6]
    resultat = map(lambda x, y: x + y, a, b)
    print(list(resultat))
    # [5, 7, 9]

## Reduce
La fonction reduce() de la bibliothèque functools applique une fonction cumulativement à un itérable pour réduire celui-ci à une seule valeur.
**Syntaxe:**

    from functools import reduce
    reduce(function, iterable[, initial_value])

#### Exemple simple :
Additionner tous les éléments d'une liste :
	from functools import reduce

	nombres = [1, 2, 3, 4]
	somme = reduce(lambda x, y: x + y, nombres)
	print(somme)
	# 10
	
**Exemple avec un accumulateur** :  Multiplie tous les éléments :

	produit = reduce(lambda x, y: x * y, [1, 2, 3, 4], 1)  # Initial = 1
	print(produit)
	# 24

## **Filter**
La fonction filter() retourne un itérateur contenant uniquement les éléments d’un itérable qui remplissent une condition.

	nombres = [1, 2, 3, 4, 5, 6]
	pairs = filter(lambda x: x % 2 == 0, nombres)
	print(list(pairs))
	# [2, 4, 6]

