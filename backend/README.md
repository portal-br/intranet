# Backend: Intranet PortalBrasil

Projeto backend do site de desenvolvimento da Intranet PortalBrasil. Ele
instala o pacote `portalbrasil.intranet`, que fica em
`packages/portalbrasil.intranet`, e fixa a versão do Plone e as constraints
do lado Python.

Os comandos são executados a partir da raiz do repositório, pelo `Makefile`
de `backend/`:

```shell
make -C backend install       # cria o ambiente virtual (.venv, na raiz) e a instância
make -C backend create-site   # cria o site de desenvolvimento
make -C backend start         # inicia o Plone em http://localhost:8080
make -C backend test          # testa o pacote e o projeto
```

As imagens de contêiner são construídas a partir da raiz do repositório, que
contém os dois: `backend/Dockerfile` (a imagem da aplicação) e
`backend/Dockerfile.acceptance` (a imagem dos testes de aceitação).
