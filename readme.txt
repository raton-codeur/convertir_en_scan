installer opencv :
	brew install opencv

lancer le script :
	uv run main.py <chemin d'une image>

ça va créer une autre image "version scannée" à côté de l'image.
par exemple, pour "a.jpg", ça va crée "a_scan.jpg"

ajouter un raccourci avec automator
	dans automator
		nouveau projet,
		action rapide

		le processus reçoit "fichiers ou dossiers" dans "Finder"

		exécuter un script shell
			donnée en entrée comme arguments

			/Users/quentinhauuy/convertir_en_scan/.venv/bin/python /Users/quentinhauuy/code/convertir_en_scan/main.py "$@"

		enregistrer sous "convertir en scan"

	utilisation
		dans le finder
			sélectionner les images,
			clic droit,
			action rapide,
			convertir en scan
