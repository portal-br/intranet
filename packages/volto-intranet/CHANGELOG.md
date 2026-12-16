# Alterações

<!-- towncrier release notes start -->

## 2.0.0-alpha.6 (2026-12-16)

### Funcionalidade

- Documenta os blocos Áreas, Equipe e Gestor para o endpoint `@blocks-schema` do Volto, com os dados que cada bloco guarda e um exemplo completo em JSON, e move a configuração de cada bloco para o seu próprio `index.ts`. @ericof [#27](https://github.com/portal-br/intranet/issues/27)
- Atualiza `@simplesconsultoria/volto-light-theme` para 1.0.0-alpha.16, que aplica as cores dos ícones de redes sociais só no cabeçalho, no menu de ferramentas do celular e no rodapé, corrige a navegação por teclado nos carrosséis de listagem e os nomes acessíveis dos links de login, cadastro e saída, e eleva as dependências `@kitconcept/volto-button-block` e `@kitconcept/volto-heading-block`. @ericof [#29](https://github.com/portal-br/intranet/issues/29)
- Atualiza o Volto para 19.8.3. A configuração de testes do add-on passa a reutilizar as definições do projeto de testes do Volto, e o `vitest.config.mjs` resolve o Volto tanto no repositório quanto na imagem. @ericof [#35](https://github.com/portal-br/intranet/issues/35)

### Correção de Bug

- Os blocos Equipe e Gestor passam a mostrar no cabeçalho o título gravado no bloco, em vez de um nome fixo. @ericof [#27](https://github.com/portal-br/intranet/issues/27)

### Interno

- Move o add-on `@portalbrasil/intranet` para `packages/volto-intranet`, com `towncrier.toml`, changelog e `news/` próprios. O app `frontend` passa a instalá-lo pelo workspace do pnpm, e o lint e os testes do add-on passam a rodar a partir do app. @ericof [#33](https://github.com/portal-br/intranet/issues/33)

## 2.0.0-alpha.5 (2026-11-11)

### Funcionalidade

- Atualiza `@plonegovbr/volto-brwidgets` para 1.0.0-beta.1, que valida e formata CEP, CNPJ, CPF e telefone com `@brazilian-utils/brazilian-utils` e reescreve os widgets em TypeScript. @ericof [#20](https://github.com/portal-br/intranet/issues/20) [#20](https://github.com/portal-br/intranet/issues/20)
- Atualiza o Volto para 19.7.0 e o `@simplesconsultoria/volto-light-theme` para 1.0.0-alpha.15. O webpack fica fixado no catálogo do Volto, para que o Storybook use a mesma versão da aplicação. @ericof [#25](https://github.com/portal-br/intranet/issues/25) [#25](https://github.com/portal-br/intranet/issues/25)

## 2.0.0-alpha.4 (2026-10-21)

### Funcionalidade

- Atualiza `@simplesconsultoria/volto-light-theme` para 1.0.0-alpha.12, que traz `@kitconcept/volto-light-theme` 8.0.0, `@plonegovbr/volto-social-media` 3, o bloco Custom Grid, o segundo texto do colofão do rodapé e traduções em português do Brasil. @ericof [#16](https://github.com/portal-br/intranet/issues/16)
- Atualiza para Volto 19.5.1. @ericof [#17](https://github.com/portal-br/intranet/issues/17)

### Teste

- Adiciona os primeiros testes unitários do pacote, para a configuração (settings, blocos e views), os schemas dos blocos e os componentes Tags e Avatar, e ajusta o Vitest para resolver os add-ons e as dependências do Volto como o webpack faz. @ericof 

## 2.0.0-alpha.3 (2026-08-26)

### Funcionalidade

- Integra o add-on `@simplesconsultoria/volto-light-theme` no frontend, habilitando o layout customizado para a Intranet. @humanaice [#11](https://github.com/portal-br/intranet/issues/11)
- Atualiza `@simplesconsultoria/volto-light-theme` para 1.0.0-alpha.5 e remove os add-ons que passaram a ser fornecidos pelo próprio tema. @ericof [#13](https://github.com/portal-br/intranet/issues/13)

## 2.0.0-alpha.2 (2026-08-05)

## 2.0.0-alpha.1 (2026-07-27)

### Breaking

- Atualiza para Volto 19.3.0 e pnpm 10. @ericof 
- Remove a barra de acessibilidade e os estilos legados substituídos pelo Volto Light Theme. @ericof 

### Interno

- Migra todo o pacote frontend para TypeScript, removendo `PropTypes`, e substitui o Jest pelo Vitest. @ericof 
- Move as implementações dos componentes customizados (Avatar, Tags, Unauthorized) e da action de vocabulários para o add-on — deixando em `customizations/` apenas shims que reexportam via `@portalbrasil/intranet` — e registra o alias do add-on na configuração do Vitest. @ericof 
- Renderiza os retratos de colaboradores e os avatares com o componente `Image` do Volto no lugar da tag `img` crua. @ericof 

## 1.0.0 (2026-07-23)

### Interno

- Utiliza `uvx` no lugar de `pipx run` para executar o towncrier durante o processo de release. @ericof

## 1.0.0-beta.3 (2025-04-09)

### Funcionalidade

- Atualiza @portalbrasil/core para versão 1.0.0-alpha.5 @ericof [#1](https://github.com/portal-br/intranet/issue/1)

## 1.0.0-beta.2 (2025-04-09)

### Breaking

- Renomeia pacote para @portalbrasil/intranet @ericof

### Funcionalidade

- Dependência do @portalbrasil/core @ericof

### Interno

- Atualiza configuração do .release-it.json [@ericof] [#14](https://github.com/portal-br/intranet/issue/14)
- Atualiza versão do volto para 18.1.1 [@samoel-silva] [#16](https://github.com/portal-br/intranet/issue/16)
- Atualiza versão do volto para 18.11.0 [@ericof] [#23](https://github.com/portal-br/intranet/issue/23)

## 1.0.0-alpha.4 (2024-10-14)

### Documentação

- Altera a geração do label `org.label-schema.docker.cmd` para que ele utilize a tag gerada [@ericof] [#9](https://github.com/portal-br/intranet/issue/9)

## 1.0.0-alpha.3 (2024-09-27)

### Funcionalidade

- Atualizar Volto para 18.0.0-alpha.43 [@ericof] [#6](https://github.com/portal-br/intranet/issue/6)

## 1.0.0-alpha.2 (2024-07-24)

### Funcionalidade

- Habilita VLibras por padrão em todas as páginas da Intranet [@ericof] [#1](https://github.com/portal-br/intranet/issue/1)
- Suporte a exibição do mapa do site no rodapé [@ericof] [#2](https://github.com/portal-br/intranet/issue/2)
- Exibe data de aniversário de um colaborador [@ericof] [#3](https://github.com/portal-br/intranet/issue/3)

## 1.0.0-alpha.1 (2024-07-10)

### Funcionalidade

- Implementação inicial do PortalBrasil: Intranet [@ericof]
