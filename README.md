# Comprendre l'architecture d'un backend

## Important

Ce projet n'est PAS un modele a reproduire obligatoirement pour votre projet de
fin de preformation.

Le but est simplement de comprendre comment un backend peut etre organise
lorsque l'application devient plus grande.

Pour votre mini-projet, une structure beaucoup plus simple est souvent
suffisante. Si votre projet fait quelques centaines de lignes, vous n'avez pas
forcement besoin de creer :

- `routers/`
- `controllers/`
- `services/`
- `repositories/`
- `models/`

Sinon on tombe vite dans le piege du sur-decoupage : un petit gestionnaire de
films ou de taches avec 14 dossiers, alors que 3 fichiers auraient suffi.

Ici, on decoupe volontairement le code en plusieurs couches pour comprendre le
role de chacune :

- Router
- Controller
- Service
- Repository
- Model

Cette separation est tres frequente dans les applications professionnelles, que
ce soit avec FastAPI, Flask, Django, Spring, ASP.NET ou d'autres frameworks.

Donc retenez bien l'idee :

```text
ce projet sert a comprendre les concepts, pas a imposer une structure
```

## Le but du projet

Ce projet montre une petite API de reservation de cours.

On a :

- des utilisateurs
- des cours
- une action de reservation

L'action principale ressemble a :

```text
POST /reservations
```

Il n'y a pas de vrai serveur HTTP ici. Le terminal sert juste a simuler des
appels API pour qu'on voie clairement par quelles couches le code passe.

L'architecture, par contre, est inspiree de ce qu'on retrouve dans de vraies
applications web.

Le point important, c'est celui-ci :

```text
chaque partie du code a une responsabilite claire
```

Si tout le monde fait tout, le projet devient vite illisible. Si chaque couche
a son job, le code est plus simple a comprendre, modifier et tester.

## Lancer le projet

Depuis le dossier du projet :

```powershell
python main.py
```

Le programme affiche un menu :

```text
=== Simulation API ===
1. GET /courses
2. POST /reservations
3. GET /users
0. Quitter
```

Chaque choix simule une route :

```text
1 -> GET /courses
2 -> POST /reservations
3 -> GET /users
```

Dans un vrai projet FastAPI ou Flask, le fichier `main.py` serait souvent le
point d'entree de l'application. Par exemple, dans FastAPI, c'est souvent dans
`main.py` qu'on retrouve l'instance de l'application et les routes principales.

Ici, `main.py` ne lance pas un serveur web. Il sert a montrer le meme genre de
flow, mais dans le terminal.

## Structure du projet

```text
example_project/
  controllers/
    course_controller.py
    user_controller.py

  models/
    course.py
    user.py

  repositories/
    course_repository.py
    user_repository.py

  routers/
    course_router.py
    user_router.py

  services/
    course_service.py
    user_service.py

  main.py
```

Pour un petit projet perso, cette structure est peut-etre trop lourde.

Pour un cours sur l'architecture backend, elle est utile parce qu'elle permet
de voir clairement ou chaque responsabilite doit aller.

## Le flow complet d'une reservation

Quand on choisit l'option :

```text
2. POST /reservations
```

Le programme demande :

```text
user_id:
course_id:
```

Puis il construit une sorte de body de requete :

```python
request_body = {
    "user_id": ask_user_id(user_router),
    "course_id": ask_course_id(course_router),
}
```

Ensuite, le flow est :

```text
main.py
  -> CourseRouter.post_reservation(request_body)
  -> CourseController.reserve_course(request_body)
  -> CourseService.reserve_course(user_id, course_id)
  -> UserRepository.get_by_id(user_id)
  -> CourseRepository.get_by_id(course_id)
  -> User / Course
```

Ca ressemble plus a un vrai backend que de passer directement un objet Python
partout.

Une API ne recoit normalement pas directement un objet `User`. Elle recoit des
donnees simples : un id, un body JSON, des parametres, etc.

## Pourquoi separer les responsabilites ?

Parce que sinon le code devient vite un gros bloc impossible a maintenir.

Imagine si `main.py` faisait tout :

- afficher le menu
- lire les choix utilisateur
- chercher les users
- chercher les cours
- verifier si le user est actif
- verifier si le cours est complet
- ajouter la reservation
- gerer les erreurs
- afficher les reponses

Au debut, ca passe.

Apres quelques features, c'est deja embetant.

Apres un vrai projet, plus personne ne sait ou toucher sans casser autre chose.

Donc on partage le travail.

Chaque couche a son role.

## `main.py` : le point d'entree

`main.py`, c'est le fichier qui demarre l'application.

Son job :

- creer les repositories
- creer les services
- creer les controllers
- creer les routers
- ajouter quelques donnees de demo
- lancer la boucle dans le terminal

Exemple :

```python
course_repository = CourseRepository()
user_repository = UserRepository()

course_service = CourseService(course_repository, user_repository)
user_service = UserService(user_repository)

course_controller = CourseController(course_service)
user_controller = UserController(user_service)

course_router = CourseRouter(course_controller)
user_router = UserRouter(user_controller)
```

Le mot important ici, c'est le cablage.

`main.py` assemble les morceaux. Il ne doit pas contenir les grosses regles de
reservation.

Dans un vrai projet FastAPI ou Flask, ce fichier serait l'endroit ou on
configure l'application et ou on branche les routes.

## Les routers : l'entree de l'API

Les routers representent les routes.

Exemple :

```python
def get_courses(self):
    print("GET COURSES")
    self.course_controller.list_courses()

def post_reservation(self, request_body):
    print("POST RESERVATION")
    self.course_controller.reserve_course(request_body)
```

Le router ne fait pas la logique metier.

Il ne verifie pas si l'utilisateur est actif. Il ne regarde pas si le cours est
complet. Il ne modifie pas les donnees directement.

Son role est juste :

```text
une route arrive -> il appelle le bon controller
```

Dans un vrai framework, ce lien est souvent gere par le framework lui-meme.

## Les controllers : lire la demande et preparer la reponse

Le controller est entre le router et le service.

Son job :

- recevoir la demande du router
- lire les informations de la requete
- faire les petites conversions necessaires
- appeler le bon service
- afficher une reponse simple

Exemple :

```python
def reserve_course(self, request_body):
    try:
        user_id = int(request_body["user_id"])
        course_id = int(request_body["course_id"])

        self.course_service.reserve_course(user_id, course_id)
        print("STATUS(201) - Reservation validee")
    except KeyError as error:
        print(f"STATUS(400) - Champ manquant: {error}")
    except ValueError as error:
        print(f"STATUS(400) - {error}")
```

Dans ce projet, le controller fait lui-meme certaines conversions parce qu'on
n'utilise aucun framework.

Dans FastAPI, une partie de ce travail est automatisee grace aux types Python
et aux schemas Pydantic. Par exemple, FastAPI peut convertir et valider des ids
pour nous si on les declare correctement.

Ici, on le fait a la main pour comprendre ce qui se passe.

Mais attention : le controller ne doit pas devenir l'endroit ou on met toutes
les regles du projet.

Ces regles-la ne doivent pas vivre dans le controller :

```text
est-ce que le cours existe ?
est-ce que l'utilisateur est actif ?
est-ce que le cours est complet ?
est-ce que l'utilisateur est deja inscrit ?
```

Ca, c'est le job du service.

## Les services : la logique metier

C'est probablement la partie la plus importante du projet.

Le service contient les regles metier.

Dans ce projet, `CourseService` verifie :

- l'utilisateur existe
- le cours existe
- l'utilisateur est actif
- le cours a encore de la place
- l'utilisateur n'est pas deja inscrit

Exemple :

```python
if user is None:
    raise ValueError("Cet utilisateur n'existe pas")

if course is None:
    raise ValueError("Ce cours n'existe pas")

if not user.active:
    raise ValueError("L'utilisateur n'a pas d'abonement")

if len(course.reservations) >= course.max_slots:
    raise ValueError("Nombre max de resevations atteint")

if user in course.reservations:
    raise ValueError("L'utilisateur ne peut pas s'inscrire plus d'une fois")
```

Phrase a retenir :

```text
les regles metier vivent dans le service
```

C'est important parce que le service ne depend pas du terminal.

Demain, si on remplace le terminal par une vraie API HTTP, le service peut
rester presque pareil.

Demain, si on ajoute une interface graphique, le service peut encore rester le
meme.

C'est ca l'interet de bien separer les responsabilites.

## Les repositories : l'acces aux donnees

Les repositories sont responsables de l'acces aux donnees.

Dans ce projet, il n'y a pas de base de donnees. Les donnees sont gardees en
memoire.

Le repository sert a eviter que le service aille chercher les donnees n'importe
comment.

Exemple :

```python
def get_by_id(self, course_id):
    for course in Course.allCourses:
        if course.id == course_id:
            return course
    return None
```

Pour un vrai projet, ou meme pour une version plus propre de cet exemple, on
prefererait souvent mettre les listes directement dans les repositories :

```python
class CourseRepository:
    def __init__(self):
        self.courses = []
```

et :

```python
class UserRepository:
    def __init__(self):
        self.users = []
```

Ca evite de s'appuyer sur des variables globales de classe comme
`Course.allCourses` ou `User.allUsers`.

Mais pour comprendre le principe, l'idee reste la meme :

```text
le service demande les donnees au repository
```

Aujourd'hui, le repository cherche dans une liste.

Demain, il pourrait chercher dans une base SQL, un fichier JSON, une API
externe ou un ORM.

Le service n'a pas besoin de connaitre tous ces details.

## Les models : les objets du domaine

Les models representent les objets importants du projet.

Ici :

- `User`
- `Course`

Un `User` a :

- un id
- un username
- un email
- un statut actif/inactif

Un `Course` a :

- un id
- un nom
- un nombre maximum de places
- une liste de reservations

Les models representent les donnees principales.

Dans ce projet, les grosses regles ne sont pas dans les models. Elles sont dans
le service.

## Pourquoi pas directement une base de donnees ?

Parce qu'au debut, une base de donnees rajoute beaucoup de bruit.

Il faut parler de :

- connexion
- tables
- SQL
- migrations
- credentials
- ORM
- erreurs de requetes

Tout ca est utile, mais ce n'est pas le sujet principal ici.

Ici, le sujet principal c'est :

```text
quand une requete arrive, par ou elle passe ?
qui fait quoi ?
ou mettre la logique ?
ou mettre l'acces aux donnees ?
```

Une fois que ca est clair, ajouter une vraie base de donnees devient beaucoup
plus simple a comprendre.

## Pourquoi pas directement un framework ?

Meme raison.

Un framework comme FastAPI, Flask ou Django fait beaucoup de choses pour nous.

C'est pratique, mais si on commence directement par ca, on peut avoir
l'impression que tout est magique.

Ce projet montre une version faite a la main :

```text
router -> controller -> service -> repository -> model
```

Apres, quand vous verrez un framework, vous pourrez mieux comprendre ce qu'il
automatise :

```text
le routing
la validation de certaines donnees
la conversion de types
les reponses HTTP
la connexion avec une base de donnees
```

Et la, le framework devient moins flou.

## Comment monter un projet petit a petit

L'historique Git de ce projet montre une progression possible.

Mais attention : dans un petit projet personnel, on peut tres bien commencer
avec un seul fichier, puis decouper progressivement quand le projet grandit.

Il ne faut pas creer 6 dossiers avant d'avoir ecrit la moindre logique juste
pour faire "propre".

Une progression raisonnable peut etre :

### 1. Commencer par les models

On definit les objets principaux.

Dans ce projet :

```text
User
Course
```

Questions a se poser :

```text
c'est quoi un utilisateur ?
c'est quoi un cours ?
quelles infos je dois garder ?
```

### 2. Ajouter les repositories

Ensuite, on ajoute une couche pour creer et retrouver les donnees.

Exemples :

```text
create_user
get_all
create course
get_by_id
```

Le but, c'est de ne pas eparpiller l'acces aux donnees partout dans le projet.

### 3. Ajouter les services

Une fois qu'on sait creer et retrouver les donnees, on ajoute les regles
metier.

Exemple :

```text
reserve_course
```

C'est la qu'on met les conditions importantes.

Pas dans le router.

Pas dans le main.

Pas directement dans le repository.

### 4. Ajouter les controllers

Le controller fait le lien entre une demande et le service.

Il lit la demande, appelle le service, puis prepare une reponse.

Dans une vraie API, il renverrait plutot une reponse HTTP ou du JSON.

Ici, il affiche simplement dans le terminal.

### 5. Ajouter les routers

Le router represente l'action API.

Exemples :

```text
GET /courses
POST /reservations
GET /users
```

Son role :

```text
cette route -> ce controller
```

### 6. Ajouter le main

`main.py` assemble tout.

Il branche :

```text
repository -> service -> controller -> router
```

Puis il lance la simulation dans le terminal.

### 7. Rendre le flow plus realiste

Au debut, on peut passer des objets directement :

```python
post_reservation(user, course_name)
```

Mais pour se rapprocher d'une API, c'est mieux de passer un body :

```python
post_reservation({
    "user_id": 1,
    "course_id": 2,
})
```

Comme ca, le controller doit lire la demande, puis le service doit retrouver les
objets via les repositories.

C'est plus proche de ce qui se passe dans une vraie application web.

## Ce qu'il faut vraiment retenir

Le but n'est pas de memoriser les noms des dossiers.

Le but est de comprendre cette idee :

```text
chaque couche a une responsabilite
```

Resume simple :

```text
main.py      -> demarre l'app et simule le client
router       -> recoit une route
controller   -> lit la requete et prepare la reponse
service      -> applique les regles metier
repository   -> recupere ou modifie les donnees
model        -> represente les objets du domaine
```

Une fois que vous comprenez ca, vous pouvez retrouver cette logique dans plein
de frameworks differents.

Les noms changent parfois, mais l'idee reste la meme.

## Les erreurs sont importantes aussi

Un backend ne doit pas seulement gerer le cas ou tout va bien.

Dans ce projet, on gere aussi :

- utilisateur inexistant
- cours inexistant
- utilisateur inactif
- cours complet
- utilisateur deja inscrit
- champ manquant dans la requete

C'est important parce que le backend doit proteger les regles.

Meme si le client envoie n'importe quoi, le backend doit rester coherent.

## Ce qu'on pourrait ajouter apres

Pour continuer le projet, on pourrait ajouter :

- une vraie couche `views/` pour separer l'affichage
- des repositories qui stockent leurs listes dans `self.users` et `self.courses`
- une vraie base de donnees
- des tests unitaires sur les services
- une route pour creer un cours
- une route pour creer un utilisateur
- une route pour annuler une reservation
- un vrai serveur HTTP avec FastAPI ou Flask
- des reponses JSON au lieu des `print`

Mais pas besoin de tout ajouter directement.

La bonne progression, c'est :

```text
comprendre d'abord
decouper quand c'est utile
automatiser apres
framework encore apres
```

Sinon on apprend juste a copier une architecture sans comprendre pourquoi elle
existe.

## Conclusion

L'objectif de ce projet n'est pas de vous faire reproduire cette architecture a
l'identique.

L'objectif est de comprendre comment un backend peut etre decoupe lorsque le
projet devient plus important.

Vos projets de preformation peuvent rester beaucoup plus simples. C'est normal.
Ce n'est pas un probleme.

Mais comprendre ces couches vous aidera a mieux lire et comprendre FastAPI,
Django, Flask ou n'importe quel autre framework que vous rencontrerez plus
tard.

Le message principal :

```text
si chacun fait son job, le projet reste lisible
```
