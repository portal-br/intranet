# Alterações

<!-- towncrier release notes start -->
## 2.0.0a6 (2026-12-16)

### portalbrasil.intranet


#### Funcionalidade

- Atualiza `sc-voltolighttheme` para 1.0.0a16. Esta versão só muda o frontend, então o backend não ganha código novo: o perfil do tema continua na versão 1001 e nenhum passo de upgrade é necessário. @ericof [#29](https://github.com/portal-br/intranet/issues/29)
- Atualiza o Plone para 6.2.4, uma versão de segurança da série 6.2, e adiciona o passo de atualização `20261215001`. Nos sites existentes, o passo executa os passos pendentes do `Products.CMFPlone:plone` (que no 6.2.4 é um passo nulo) e depois os perfis da lista de atualização dos add-ons. @ericof [#34](https://github.com/portal-br/intranet/issues/34)


#### Correção de Bug

- Desabilita a validação de `FileTooLargeToVersionError`, que impedia editar Files e Images com mais de 25 MiB, inclusive só renomeá-los, quando o versionamento está ativo. Sites novos recebem a mudança na instalação, e os sites existentes, no passo de atualização `20261202001`. @ericof [#31](https://github.com/portal-br/intranet/issues/31)


#### Interno

- Move o pacote `portalbrasil.intranet` para `packages/portalbrasil.intranet`, com `pyproject.toml`, testes, changelog e `news/` próprios. O projeto `backend` passa a instalá-lo pelo caminho do repositório, com as constraints do Plone no `pyproject.toml` do projeto. @ericof [#33](https://github.com/portal-br/intranet/issues/33)

### @portalbrasil/intranet

#### Funcionalidade

- Documenta os blocos Áreas, Equipe e Gestor para o endpoint `@blocks-schema` do Volto, com os dados que cada bloco guarda e um exemplo completo em JSON, e move a configuração de cada bloco para o seu próprio `index.ts`. @ericof [#27](https://github.com/portal-br/intranet/issues/27)
- Atualiza `@simplesconsultoria/volto-light-theme` para 1.0.0-alpha.16, que aplica as cores dos ícones de redes sociais só no cabeçalho, no menu de ferramentas do celular e no rodapé, corrige a navegação por teclado nos carrosséis de listagem e os nomes acessíveis dos links de login, cadastro e saída, e eleva as dependências `@kitconcept/volto-button-block` e `@kitconcept/volto-heading-block`. @ericof [#29](https://github.com/portal-br/intranet/issues/29)
- Atualiza o Volto para 19.8.3. A configuração de testes do add-on passa a reutilizar as definições do projeto de testes do Volto, e o `vitest.config.mjs` resolve o Volto tanto no repositório quanto na imagem. @ericof [#35](https://github.com/portal-br/intranet/issues/35)

#### Correção de Bug

- Os blocos Equipe e Gestor passam a mostrar no cabeçalho o título gravado no bloco, em vez de um nome fixo. @ericof [#27](https://github.com/portal-br/intranet/issues/27)

#### Interno

- Move o add-on `@portalbrasil/intranet` para `packages/volto-intranet`, com `towncrier.toml`, changelog e `news/` próprios. O app `frontend` passa a instalá-lo pelo workspace do pnpm, e o lint e os testes do add-on passam a rodar a partir do app. @ericof [#33](https://github.com/portal-br/intranet/issues/33)

### Project


#### Correção de Bug

- Remove o `corepack use` do `Dockerfile` do frontend: ele rodava `pnpm install` de novo na imagem final e quase dobrava o tamanho da imagem. @ericof [#37](https://github.com/portal-br/intranet/issues/37)


#### Interno

- Alinha o repositório ao layout do repoplone 2.x: os pacotes `portalbrasil.intranet` e `@portalbrasil/intranet` passam a viver em `packages/`, e `backend` e `frontend` viram as aplicações que os instalam e constroem as imagens, com `repository.toml` na especificação 2. Os testes de aceitação passam de Cypress para Playwright, e a publicação dos pacotes passa a ser feita por trusted publishing. @ericof [#33](https://github.com/portal-br/intranet/issues/33)
- A documentação passa a usar o ambiente virtual na raiz do repositório: suas dependências viram o grupo `docs` do `backend/pyproject.toml`, instalado por padrão, e `docs/pyproject.toml` e `docs/uv.lock` são removidos. @ericof
## 2.0.0a5 (2026-11-11)

### portalbrasil.intranet


#### Funcionalidade

- Atualiza `plonegovbr.brfields` para 1.0.0b1, que valida CEP, CNPJ, CPF e telefone com a biblioteca `brutils` e corrige o tipo de conteúdo de demonstração. @ericof [#20](https://github.com/portal-br/intranet/issues/20) [#20](https://github.com/portal-br/intranet/issues/20)
- Atualiza `plonegovbr.socialmedia` para 3.1.0, que mantém a dependência em dia; esta versão não traz mudanças no backend. @ericof [#22](https://github.com/portal-br/intranet/issues/22) [#22](https://github.com/portal-br/intranet/issues/22)
- Atualiza o Plone para 6.2.3 e o `sc-voltolighttheme` para 1.0.0a15. O `kitconcept.voltolighttheme` deixa de ser dependência direta e passa a vir pelo `sc-voltolighttheme`. Adiciona o passo de upgrade `20261111001`, que atualiza os sites existentes: aplica os passos do CMFPlone 6.2.3, do `plone.app.querystring` (operação `currentUID` e campo de caminho ordenável) e do `plone.volto` (ações da barra pessoal), além dos passos pendentes do `sc-voltolighttheme`. Troca `pkg_resources` por `importlib.metadata` para obter as versões dos pacotes. @ericof [#25](https://github.com/portal-br/intranet/issues/25) [#25](https://github.com/portal-br/intranet/issues/25)



### @portalbrasil/intranet

#### Funcionalidade

- Atualiza `@plonegovbr/volto-brwidgets` para 1.0.0-beta.1, que valida e formata CEP, CNPJ, CPF e telefone com `@brazilian-utils/brazilian-utils` e reescreve os widgets em TypeScript. @ericof [#20](https://github.com/portal-br/intranet/issues/20) [#20](https://github.com/portal-br/intranet/issues/20)
- Atualiza o Volto para 19.7.0 e o `@simplesconsultoria/volto-light-theme` para 1.0.0-alpha.15. O webpack fica fixado no catálogo do Volto, para que o Storybook use a mesma versão da aplicação. @ericof [#25](https://github.com/portal-br/intranet/issues/25) [#25](https://github.com/portal-br/intranet/issues/25)



### Project


#### Funcionalidade

- Atualiza o Plone para 6.2.3, o Volto para 19.7.0 e o `sc-voltolighttheme` para 1.0.0a15, no backend e no frontend. @ericof [#25](https://github.com/portal-br/intranet/issues/25) [#25](https://github.com/portal-br/intranet/issue/25)



## 2.0.0a4 (2026-10-21)

### portalbrasil.intranet


#### Funcionalidade

- Atualiza `sc-voltolighttheme` para 1.0.0a12, junto com `kitconcept.voltolighttheme` 8.0.0 e `plonegovbr.socialmedia` 3.0.0, e adiciona o passo de upgrade `20261021001`, que leva os sites existentes às novas versões. @ericof [#16](https://github.com/portal-br/intranet/issues/16)
- Atualiza para Plone 6.2.2 (Zope 6.2 e plone.restapi 10.0.4). @ericof [#18](https://github.com/portal-br/intranet/issues/18)


#### Interno

- O passo de upgrade `20261021001` aplica a atualização dos registros `IImagingSchema` do Plone 6.2.2 (atributo `sizes` nas variantes de imagem), que o `plone.app.upgrade` não executa em sites criados a partir do perfil `base` da intranet. @ericof [#18](https://github.com/portal-br/intranet/issues/18)


#### Teste

- Corrige o teste de perfis instalados, que comparava com `None` e passava mesmo para perfis ausentes, e adiciona testes para os behaviors e os campos de rodapé do Plone Site. @ericof



### @portalbrasil/intranet

#### Funcionalidade

- Atualiza `@simplesconsultoria/volto-light-theme` para 1.0.0-alpha.12, que traz `@kitconcept/volto-light-theme` 8.0.0, `@plonegovbr/volto-social-media` 3, o bloco Custom Grid, o segundo texto do colofão do rodapé e traduções em português do Brasil. @ericof [#16](https://github.com/portal-br/intranet/issues/16)
- Atualiza para Volto 19.5.1. @ericof [#17](https://github.com/portal-br/intranet/issues/17)

#### Teste

- Adiciona os primeiros testes unitários do pacote, para a configuração (settings, blocos e views), os schemas dos blocos e os componentes Tags e Avatar, e ajusta o Vitest para resolver os add-ons e as dependências do Volto como o webpack faz. @ericof



### Project

No significant changes.




## 2.0.0a3 (2026-08-26)

### portalbrasil.intranet


#### Funcionalidade

- Adiciona `sc.voltolighttheme` como dependência no backend da Intranet, permitindo o carregamento dos estilos e customizações no Plone. @humanaice [#11](https://github.com/portal-br/intranet/issues/11)
- Atualiza `sc-voltolighttheme` para 1.0.0a5, substituindo `kitconcept.voltolighttheme` por `sc.voltolighttheme` nas dependências do site, adotando os perfis `default` e `intranet`, revisando os behaviors do Plone Site e adicionando o passo de upgrade `20260824001`. @ericof [#13](https://github.com/portal-br/intranet/issues/13)



### @portalbrasil/intranet

#### Funcionalidade

- Integra o add-on `@simplesconsultoria/volto-light-theme` no frontend, habilitando o layout customizado para a Intranet. @humanaice [#11](https://github.com/portal-br/intranet/issues/11)
- Atualiza `@simplesconsultoria/volto-light-theme` para 1.0.0-alpha.5 e remove os add-ons que passaram a ser fornecidos pelo próprio tema. @ericof [#13](https://github.com/portal-br/intranet/issues/13)



### Project

No significant changes.




## 2.0.0a2 (2026-08-05)

### portalbrasil.intranet


#### Funcionalidade

- Simplifica a rotina `utils.scripts.create_site`: a distribuição e o mapeamento de campos passam a ser resolvidos internamente, dispensando os argumentos `distribution` e `env_options`, agora obsoletos e a serem removidos na versão 2.0.0a3. @ericof [#5](https://github.com/portal-br/intranet/issues/5)



### @portalbrasil/intranet

No significant changes.


### Project


#### Correção de Bug

- Move o `dependabot.yml` para `.github/`, onde o Dependabot efetivamente lê a configuração: na raiz o arquivo era inerte e as atualizações semanais das GitHub Actions nunca eram executadas. @ericof [#8](https://github.com/portal-br/intranet/issue/8)


#### Interno

- Simplifica o workflow de verificação do changelog: reutiliza o `config.yml` para calcular os escopos afetados, reduz os quatro jobs a um, reporta todos os escopos pendentes numa única execução e normaliza os caminhos expostos pelo `repoplone` para relativos à raiz do repositório. @ericof [#6](https://github.com/portal-br/intranet/issue/6)
- Corrige a versão do Node usada na geração do Storybook e habilita a publicação no GitHub Pages a partir da `main`, em repositórios públicos. @ericof [#7](https://github.com/portal-br/intranet/issue/7)
- Recomendar o uso da extensão ms-python.vscode-python-envs. @ericof



## 2.0.0a1 (2026-07-27)

### portalbrasil.intranet


#### Breaking

- Atualiza para Plone 6.2.1 e Python 3.14. @ericof
- Internaliza o `portalbrasil.core` no pacote: criação de site, distribuições, patches de schema, perfis base e utilitários passam a ser mantidos aqui. @ericof


#### Interno

- Corrige a criação de site e a instalação de dependências após a internalização do core: aponta a distribuição usada nos testes para `portalbrasil-intranet`, move `HiddenProfiles` para `factory.py`, coage `demo_content` via variável de ambiente e ajusta os behaviors dos tipos Person e News Item. @ericof
- Reorganiza os perfis GenericSetup e o conteúdo de exemplo da distribuição. @ericof


#### Teste

- Reescreve a suíte de testes do backend para a estrutura internalizada, cobrindo criação de site, autenticação (Authomatic, Keycloak, OIDC), tipos de conteúdo, serviços REST e utilitários, com fixtures anotadas e documentadas. @ericof



### @portalbrasil/intranet

#### Breaking

- Atualiza para Volto 19.3.0 e pnpm 10. @ericof
- Remove a barra de acessibilidade e os estilos legados substituídos pelo Volto Light Theme. @ericof

#### Interno

- Migra todo o pacote frontend para TypeScript, removendo `PropTypes`, e substitui o Jest pelo Vitest. @ericof
- Move as implementações dos componentes customizados (Avatar, Tags, Unauthorized) e da action de vocabulários para o add-on — deixando em `customizations/` apenas shims que reexportam via `@portalbrasil/intranet` — e registra o alias do add-on na configuração do Vitest. @ericof
- Renderiza os retratos de colaboradores e os avatares com o componente `Image` do Volto no lugar da tag `img` crua. @ericof



### Project


#### Interno

- Moderniza os workflows de CI, delegando os jobs comuns para `plone/meta@2.x` e removendo a automação local de release. @ericof
- Regenera a estrutura do projeto a partir do template `project` do cookieplone. @ericof


#### Documentação

- Ajusta a configuração da documentação: usa a versão de `portalbrasil.intranet`, declara o backend como dependência via `tool.uv.sources` e remove as extensões Sphinx do plone.restapi (httpdomain/httpexample). @ericof
- Migra a documentação para `docs/docs/` e adiciona verificação de estilo com Vale. @ericof




## 1.0.0 (2026-07-23)

### portalbrasil.intranet


#### Interno

- Fixa o suporte ao Python 3.12 (`requires-python = "==3.12.*"`) e regenera o `uv.lock` com a versão atual do uv. @ericof



### @portalbrasil/intranet

#### Interno

- Utiliza `uvx` no lugar de `pipx run` para executar o towncrier durante o processo de release. @ericof



### Projeto


#### Interno

- Atualiza `repository.toml` para o novo formato esperado pelas ferramentas de release e corrige os metadados de `docs/pyproject.toml`, que ainda referenciavam o Volto Light Theme. @ericof



## 1.0.0b3 (2025-04-09)

### portalbrasil.intranet


#### Funcionalidade

- Atualiza portalbrasil.core para versão 1.0.0a5 @ericof [#1](https://github.com/portal-br/intranet/issues/1)



### @portalbrasil/intranet

#### Funcionalidade

- Atualiza @portalbrasil/core para versão 1.0.0-alpha.5 @ericof [#1](https://github.com/portal-br/intranet/issue/1)



### Projeto

No significant changes.




## 1.0.0b2 (2025-04-09)

### portalbrasil.intranet


#### Breaking

- Renomeia pacote para portalbrasil.intranet @ericof


#### Funcionalidade

- Adiciona dependência do portabrasil.core @ericof


#### Interno

- Atualiza versão do Plone para 6.1.1 [@ericof] [#22](https://github.com/portal-br/intranet/issues/22)
- Utiliza versão 1.0.0a4 do portabrasil.core @ericof



### @portalbrasil/intranet

#### Breaking

- Renomeia pacote para @portalbrasil/intranet @ericof

#### Funcionalidade

- Dependência do @portalbrasil/core @ericof

#### Interno

- Atualiza configuração do .release-it.json [@ericof] [#14](https://github.com/portal-br/intranet/issue/14)
- Atualiza versão do volto para 18.1.1 [@samoel-silva] [#16](https://github.com/portal-br/intranet/issue/16)
- Atualiza versão do volto para 18.11.0 [@ericof] [#23](https://github.com/portal-br/intranet/issue/23)



### Projeto


#### Interno

- GHA: Adiciona novos templates para issues @ericof
- GHA: Adiciona validação de fragmentos de changelog em cada Pull Request @ericof
- Move o repositório de github.com/plonegovbr/portalbrasil-intranet para github.com/portal-br/intranet @ericof
- Reorganiza o repositório seguindo as melhores práticas da comunidade Plone @ericof




## 1.0.0a4 (2024-10-14)

### portalbrasil.intranet

#### Interno

- Atualiza plone.volto (4.4.3) e plone.exportimport(1.0.0a8) [@ericof] #10


#### Documentação

- Altera a geração do label `org.label-schema.docker.cmd` para que ele utilize a tag gerada [@ericof] #9

### @portalbrasil/intranet

#### Documentação

- Altera a geração do label `org.label-schema.docker.cmd` para que ele utilize a tag gerada [@ericof] [#9](https://github.com/portal-br/intranet/issue/9)


### @portalbrasil/intranet

## 1.0.0a3 (2024-09-27)

### portalbrasil.intranet

#### Funcionalidade

- Atualizar Plone para versão 6.0.13 [@ericof] #5

### @portalbrasil/intranet
#### Funcionalidade

- Atualizar Volto para 18.0.0-alpha.43 [@ericof] [#6](https://github.com/portal-br/intranet/issue/6)

## 1.0.0a2 (2024-07-24)

### portalbrasil.intranet

#### Funcionalidade

- Serializar data de aniversário completa apenas para quem pode editar o conteúdo [@ericof] [#3](https://github.com/portal-br/intranet/issues/3)

### @portalbrasil/intranet

#### Funcionalidade

- Habilita VLibras por padrão em todas as páginas da Intranet [@ericof] [#1](https://github.com/portal-br/intranet/issue/1)
- Suporte a exibição do mapa do site no rodapé [@ericof] [#2](https://github.com/portal-br/intranet/issue/2)
- Exibe data de aniversário de um colaborador [@ericof] [#3](https://github.com/portal-br/intranet/issue/3)

## 1.0.0a1 (2024-07-10)

### portalbrasil.intranet

#### Funcionalidade

- Implementação inicial do PortalBrasil: Intranet [@ericof]

### @portalbrasil/intranet

#### Funcionalidade

- Implementação inicial do PortalBrasil: Intranet [@ericof]
