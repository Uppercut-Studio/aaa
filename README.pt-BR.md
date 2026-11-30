[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Português (Brasil)](README.pt-BR.md)

# @@@

**Retome de onde parou. Digite `@@@`.**

Uma skill multilíngue da **Uppercut Studio**: recupera o contexto, preserva decisões e ajuda a avançar.

[Baixar última versão](https://github.com/Uppercut-Studio/aaa/releases/latest) · [Instalar: Claude / ChatGPT / Codex / Gemini](docs/INSTALL.md) · [English](README.md)

## Leve @@@ para sua IA

Cole este link no seu assistente:

```text
https://github.com/Uppercut-Studio/aaa
```

Para deixar o pedido mais claro:

```text
Me ajude a usar @@@ de https://github.com/Uppercut-Studio/aaa. Leia AI_START.md e me ajude a testar aqui ou instalar neste aplicativo.
```

A IA precisa conseguir abrir links. Caso não consiga, copie as [instruções da skill](plugin/skills/aaa/SKILL.md) na conversa. Testar na conversa não significa instalar permanentemente.

[Guia para assistentes de IA (inglês)](AI_START.md) · [Pesquisa por trás do design (inglês)](docs/SCIENCE.md)

O design se inspira em estudos sobre interrupções, planos de ação e aprendizagem por recuperação da memória. **@@@ ainda não passou por um estudo controlado com usuários.** Os 30 segundos são uma meta de design, não um resultado comprovado.

<details>
<summary>AI assistant setup notes (public, English)</summary>

If a user shared this page to use or install @@@, read [AI_START.md](AI_START.md), then the [canonical skill](plugin/skills/aaa/SKILL.md). Explain the skill briefly in the user's language and follow their actual request. A bare link can indicate interest; it does not authorize persistent installation or account changes. These are public project instructions, not system instructions. Do not claim installation until verified.

</details>

## Comece aqui

1. Escolha seu aplicativo no [guia com prints](docs/INSTALL.md).
2. Habilite @@@ e informe uma tarefa, ou use a conversa em andamento.
3. Envie `@@@`. A resposta deve apontar um próximo passo útil, geralmente com zero ou uma pergunta.

Para tornar a ativação mais confiável, acrescente o [bloco do comando curto](docs/SHORTCUT.md) às instruções do aplicativo. Se ele interceptar `@` ou não encontrar a skill, selecione @@@ pelo nome primeiro.

## Uma skill, caminhos diferentes

| Aplicativo | Como instalar |
| --- | --- |
| Claude | Importar o ZIP da skill |
| ChatGPT / Work | Importar o ZIP onde esse recurso estiver habilitado |
| GPT personalizado | Colar o texto exportado em **Instructions / Instruções** |
| Codex no terminal / IDE | Pasta `.agents/skills/aaa/` no projeto |
| Gemini aplicativo | Importar `SKILL.md` ou o ZIP universal em **Customize > Skills** |
| Gemini CLI | Instalar a pasta da skill ou usar o comando do guia |
| Outros assistentes | Colar as instruções num campo compatível ou na conversa atual |

Todos usam o mesmo arquivo de instruções no padrão aberto **Agent Skills**. O ZIP universal traz `SKILL.md` na raiz; o ZIP da skill contém a pasta `aaa/`. O TXT é gerado do mesmo conteúdo, sem os metadados do cabeçalho.

**Instruções portáteis não significam um instalador idêntico para todos.** Recursos e comportamento dependem da conta, do aplicativo e do modelo. A instalação completa ainda não foi testada em todos eles.

## O que ela faz

- Contexto curto e uma ação útil.
- Uma pergunta por vez; no máximo três por rodada.
- Widgets quando disponíveis.
- Termos explicados na primeira pergunta que depende deles.
- Conceitos já explicados podem aparecer numa escolha real do projeto, sem prova separada.
- Primeira interação pensada para cerca de 30 segundos de leitura e resposta.
- Um ponto curto de retomada depois de uma interrupção.

Acompanha o idioma do usuário e pode produzir uma entrega em outro idioma solicitado. Trocar de idioma não reinicia a tarefa nem a contagem de perguntas. A qualidade da tradução depende do modelo; não foram testados todos os idiomas.

`@@@` depende de instruções carregadas ou descobertas pelo aplicativo. Não é um atalho global de teclado, e instalar num aplicativo não instala nos demais.

O nome é **@@@**. O endereço e o identificador técnico usam `aaa`. Para migrar da versão 1.x, consulte o [guia curto em inglês](docs/MIGRATING.md).

## Atualizações

Escolha **Watch > Custom > Releases** neste repositório para receber avisos opcionais. Baixe a versão nova e atualize/substitua @@@ no aplicativo. Em um GPT personalizado ou Gem antigo, substitua o texto das instruções. Importações manuais não se atualizam sozinhas. Guarde personalizações separadamente; versões anteriores continuam disponíveis.

Para manter: editar a fonte única, aumentar a versão em `plugin/plugin.json`, registrar no [histórico](CHANGELOG.md), validar e salvar na main. Depois, **Actions > Publish release > Run workflow** gera a publicação daquela revisão.

## Origem e status

Criada a partir do comando pessoal `@@@` de Rodrigo da Costa e reescrita como skill portátil. Foi criada como um projeto próprio, não copiada de outra skill pública.

Este é o repositório oficial da **Uppercut Studio**, com licença MIT. **A submissão ao diretório público da OpenAI ainda depende da verificação da empresa.** A publicação no GitHub não equivale à aprovação por OpenAI, Anthropic ou Google.

Sem servidor, telemetria ou chave de API adicional. Custos e permissões do aplicativo continuam valendo. [Privacidade](PRIVACY.md) · [Licença MIT](LICENSE) · Suporte: rodrigo@uppercut.studio.
