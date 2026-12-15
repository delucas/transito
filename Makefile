.PHONY: serve deploy
serve:
	@echo "http://localhost:8000/"
	python3 -m http.server 8000

deploy:
	git push origin master
	@echo "GitHub Pages actualiza en 1-2 minutos: https://delucas.github.io/transito/"
