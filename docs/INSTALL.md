![Retomar](brand/banner.png)

# Instalar e usar `@@@`

Baixe `retomar-skill-VERSÃO.zip` na [última versão publicada](https://github.com/Uppercut-Studio/retomar/releases/latest). Os prints abaixo são capturas reais de 29/11/2026; nomes de menus podem mudar conforme conta e aplicativo.

## Claude

1. Abra **Plugins → Add → Upload plugin**. Em interfaces anteriores, procure **Customize → Skills**.

![Claude: menu de upload](images/claude-01-upload.jpg)

2. Escolha o ZIP da skill em **browse** e depois **Upload**. O formulário aceita skills além de plugins.

![Claude: escolher o arquivo](images/claude-02-file.jpg)

3. Confira Retomar na lista de instalados e habilitada. Abra uma conversa nova, informe uma tarefa e digite `@@@`.

## ChatGPT / Work mode

1. Abra **Plugins → Skills → Add → Upload from your computer**.

![ChatGPT: adicionar skill](images/codex-01-skills.jpg)

2. Selecione o mesmo ZIP da skill e conclua a importação. Confira o item instalado. A disponibilidade varia por conta; esta captura é do ChatGPT, não do terminal Codex.

![ChatGPT: formulário de importação](images/codex-02-upload.jpg)

Os prints registram o caminho até o upload; não comprovam uma instalação concluída nesta conta.

## Codex no terminal ou IDE

Extraia a pasta `retomar` do ZIP em `.agents/skills/retomar` dentro do projeto (o arquivo final será `.agents/skills/retomar/SKILL.md`). Abra uma sessão nesse projeto e invoque `$retomar` uma vez para conferir que foi descoberta. Essa instalação local é separada do upload no ChatGPT.

## Fixar o comando curto

Copie o bloco de [Fixar o @@@](SHORTCUT.md) para as instruções persistentes do aplicativo. Ele conecta o comando à skill e oferece uma retomada básica caso a descoberta falhe. Preserve suas demais instruções e substitua regras antigas conflitantes do mesmo comando.

Teste numa conversa nova: informe uma tarefa simples e uma decisão já tomada, depois mande `@@@`. O assistente deve reutilizar a decisão e avançar. `@@@ ajustar o próximo passo` também deve funcionar; citar o comando num texto não deve ativá-lo.

O comando depende das instruções carregadas pelo aplicativo; não é um atalho universal de teclado. Os 30 segundos são a meta de esforço de leitura/resposta, sem garantia sobre tempo do modelo ou das ferramentas.

## Atualizar

No GitHub, **Watch → Custom → Releases** ativa os avisos opcionais. Baixe a nova versão e use o fluxo de atualização/substituição do aplicativo; na instalação local, substitua só a pasta Retomar. Preserve as instruções persistentes e confira as [notas de mudança](../CHANGELOG.md). Os ZIPs não se atualizam sozinhos.

Fontes: [Claude Skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude), [OpenAI Skills](https://developers.openai.com/plugins/build/skills), [Codex instructions](https://developers.openai.com/codex/guides/agents-md).
