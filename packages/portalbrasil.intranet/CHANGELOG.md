# Alterações

<!-- towncrier release notes start -->

## 2.0.0a6 (2026-12-16)


### Funcionalidade

- Atualiza `sc-voltolighttheme` para 1.0.0a16. Esta versão só muda o frontend, então o backend não ganha código novo: o perfil do tema continua na versão 1001 e nenhum passo de upgrade é necessário. @ericof [#29](https://github.com/portal-br/intranet/issues/29)
- Atualiza o Plone para 6.2.4, uma versão de segurança da série 6.2, e adiciona o passo de atualização `20261215001`. Nos sites existentes, o passo executa os passos pendentes do `Products.CMFPlone:plone` (que no 6.2.4 é um passo nulo) e depois os perfis da lista de atualização dos add-ons. @ericof [#34](https://github.com/portal-br/intranet/issues/34)


### Correção de Bug

- Desabilita a validação de `FileTooLargeToVersionError`, que impedia editar Files e Images com mais de 25 MiB, inclusive só renomeá-los, quando o versionamento está ativo. Sites novos recebem a mudança na instalação, e os sites existentes, no passo de atualização `20261202001`. @ericof [#31](https://github.com/portal-br/intranet/issues/31)


### Interno

- Move o pacote `portalbrasil.intranet` para `packages/portalbrasil.intranet`, com `pyproject.toml`, testes, changelog e `news/` próprios. O projeto `backend` passa a instalá-lo pelo caminho do repositório, com as constraints do Plone no `pyproject.toml` do projeto. @ericof [#33](https://github.com/portal-br/intranet/issues/33)

## 2.0.0a5 (2026-11-11)


### Funcionalidade

- Atualiza `plonegovbr.brfields` para 1.0.0b1, que valida CEP, CNPJ, CPF e telefone com a biblioteca `brutils` e corrige o tipo de conteúdo de demonstração. @ericof [#20](https://github.com/portal-br/intranet/issues/20) [#20](https://github.com/portal-br/intranet/issues/20)
- Atualiza `plonegovbr.socialmedia` para 3.1.0, que mantém a dependência em dia; esta versão não traz mudanças no backend. @ericof [#22](https://github.com/portal-br/intranet/issues/22) [#22](https://github.com/portal-br/intranet/issues/22)
- Atualiza o Plone para 6.2.3 e o `sc-voltolighttheme` para 1.0.0a15. O `kitconcept.voltolighttheme` deixa de ser dependência direta e passa a vir pelo `sc-voltolighttheme`. Adiciona o passo de upgrade `20261111001`, que atualiza os sites existentes: aplica os passos do CMFPlone 6.2.3, do `plone.app.querystring` (operação `currentUID` e campo de caminho ordenável) e do `plone.volto` (ações da barra pessoal), além dos passos pendentes do `sc-voltolighttheme`. Troca `pkg_resources` por `importlib.metadata` para obter as versões dos pacotes. @ericof [#25](https://github.com/portal-br/intranet/issues/25) [#25](https://github.com/portal-br/intranet/issues/25)

## 2.0.0a4 (2026-10-21)


### Funcionalidade

- Atualiza `sc-voltolighttheme` para 1.0.0a12, junto com `kitconcept.voltolighttheme` 8.0.0 e `plonegovbr.socialmedia` 3.0.0, e adiciona o passo de upgrade `20261021001`, que leva os sites existentes às novas versões. @ericof [#16](https://github.com/portal-br/intranet/issues/16)
- Atualiza para Plone 6.2.2 (Zope 6.2 e plone.restapi 10.0.4). @ericof [#18](https://github.com/portal-br/intranet/issues/18)


### Interno

- O passo de upgrade `20261021001` aplica a atualização dos registros `IImagingSchema` do Plone 6.2.2 (atributo `sizes` nas variantes de imagem), que o `plone.app.upgrade` não executa em sites criados a partir do perfil `base` da intranet. @ericof [#18](https://github.com/portal-br/intranet/issues/18)


### Teste

- Corrige o teste de perfis instalados, que comparava com `None` e passava mesmo para perfis ausentes, e adiciona testes para os behaviors e os campos de rodapé do Plone Site. @ericof 

## 2.0.0a3 (2026-08-26)


### Funcionalidade

- Adiciona `sc.voltolighttheme` como dependência no backend da Intranet, permitindo o carregamento dos estilos e customizações no Plone. @humanaice [#11](https://github.com/portal-br/intranet/issues/11)
- Atualiza `sc-voltolighttheme` para 1.0.0a5, substituindo `kitconcept.voltolighttheme` por `sc.voltolighttheme` nas dependências do site, adotando os perfis `default` e `intranet`, revisando os behaviors do Plone Site e adicionando o passo de upgrade `20260824001`. @ericof [#13](https://github.com/portal-br/intranet/issues/13)

## 2.0.0a2 (2026-08-05)


### Funcionalidade

- Simplifica a rotina `utils.scripts.create_site`: a distribuição e o mapeamento de campos passam a ser resolvidos internamente, dispensando os argumentos `distribution` e `env_options`, agora obsoletos e a serem removidos na versão 2.0.0a3. @ericof [#5](https://github.com/portal-br/intranet/issues/5)

## 2.0.0a1 (2026-07-27)


### Breaking

- Atualiza para Plone 6.2.1 e Python 3.14. @ericof 
- Internaliza o `portalbrasil.core` no pacote: criação de site, distribuições, patches de schema, perfis base e utilitários passam a ser mantidos aqui. @ericof 


### Interno

- Corrige a criação de site e a instalação de dependências após a internalização do core: aponta a distribuição usada nos testes para `portalbrasil-intranet`, move `HiddenProfiles` para `factory.py`, coage `demo_content` via variável de ambiente e ajusta os behaviors dos tipos Person e News Item. @ericof 
- Reorganiza os perfis GenericSetup e o conteúdo de exemplo da distribuição. @ericof 


### Teste

- Reescreve a suíte de testes do backend para a estrutura internalizada, cobrindo criação de site, autenticação (Authomatic, Keycloak, OIDC), tipos de conteúdo, serviços REST e utilitários, com fixtures anotadas e documentadas. @ericof 

## 1.0.0 (2026-07-23)


### Interno

- Fixa o suporte ao Python 3.12 (`requires-python = "==3.12.*"`) e regenera o `uv.lock` com a versão atual do uv. @ericof

## 1.0.0b3 (2025-04-09)


### Funcionalidade

- Atualiza portalbrasil.core para versão 1.0.0a5 @ericof [#1](https://github.com/portal-br/intranet/issues/1)

## 1.0.0b2 (2025-04-09)


### Breaking

- Renomeia pacote para portalbrasil.intranet @ericof


### Funcionalidade

- Adiciona dependência do portabrasil.core @ericof


### Interno

- Atualiza versão do Plone para 6.1.1 [@ericof] [#22](https://github.com/portal-br/intranet/issues/22)
- Utiliza versão 1.0.0a4 do portabrasil.core @ericof

## 1.0.0a4 (2024-10-14)


### Interno

- Atualiza plone.volto (4.4.3) e plone.exportimport(1.0.0a8) [@ericof] #10


### Documentação

- Altera a geração do label `org.label-schema.docker.cmd` para que ele utilize a tag gerada [@ericof] #9

## 1.0.0a3 (2024-09-27)


### Funcionalidade

- Atualizar Plone para versão 6.0.13 [@ericof] #5

## 1.0.0a2 (2024-07-24)

### Features

- Serializar data de aniversário completa apenas para quem pode editar o conteúdo [@ericof] [#3](https://github.com/portal-br/intranet/issues/3)


## 1.0.0a1 (2024-07-10)

- Implementação inicial do PortalBrasil: Intranet [@ericof]
