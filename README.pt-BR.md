![Retomar — retome de onde parou](docs/brand/banner.png)

# Retomar

Retome de onde parou.

[Baixar](https://github.com/Uppercut-Studio/retomar/releases/latest) · [Instalar com prints](docs/INSTALL.md) · [Fixar o @@@](docs/SHORTCUT.md) · [Novidades](CHANGELOG.md)

Uma skill da **Uppercut Studio** para voltar a uma tarefa interrompida: recupera o contexto disponível, preserva decisões confirmadas e direciona para um próximo passo útil.

## Como usar

Selecione Retomar no aplicativo ou use `$retomar` onde esse comando for aceito. Peça: "Me ajuda a retomar de onde parei."

O texto `@@@` funciona quando o aplicativo carregou ou consegue encontrar estas instruções. Não é um atalho universal de teclado. Se não for reconhecido, acione Retomar pelo nome primeiro.

## O que muda

- Contexto breve para voltar sem reler tudo.
- Uma pergunta por vez, no máximo três por rodada.
- Widgets de perguntas quando disponíveis; texto simples como alternativa.
- Explicação curta de um termo na primeira pergunta que dependa de entendê-lo.
- Um ponto de retomada concreto após interrupções.
- Primeira interação pensada para cerca de 30 segundos de leitura e resposta, geralmente com zero ou uma pergunta.
- Uma escolha real para aplicar um conceito já explicado, quando útil ao projeto; sem prova separada nem bloqueio para avançar.

A skill acompanha o idioma da conversa. Não inclui servidor, conta adicional, chave de API ou integração paga. O plano, as ferramentas e os custos do aplicativo continuam valendo.

## Instalação

Baixe a [última versão publicada](https://github.com/Uppercut-Studio/retomar/releases/latest). Para importar a skill, escolha `retomar-skill-VERSÃO.zip`. O ZIP de plugin é preparado para o portal da OpenAI; o ZIP de código-fonte contém o projeto editável. O código em desenvolvimento pode estar à frente do download publicado.

O plugin portátil fica em `plugin/`; a skill avulsa, em `plugin/skills/retomar/`. Em contas com upload de skills, o caminho é Plugins → Skills → Add → Upload from your computer. Os ZIPs são gerados pelo comando `python scripts/build_release.py`.

**Status:** preparada para envio; ainda não enviada, aprovada ou publicada no diretório oficial. O portal exige verificar a identidade do publicador antes do upload.

## Atualizações

Para receber avisos, neste repositório escolha **Watch → Custom → Releases** e salve. O GitHub envia conforme suas preferências de notificação. A inscrição é opcional; instalar a skill não inscreve ninguém.

Quando sair uma versão, baixe o novo ZIP e use a opção de atualizar/substituir do aplicativo. Importações manuais não se atualizam sozinhas. Se a conversa mantiver as instruções antigas, abra uma nova. Veja as mudanças no [histórico de versões](CHANGELOG.md); as versões anteriores continuam disponíveis.

Para manter: alterar a skill, aumentar a versão em `plugin/plugin.json`, registrar a mudança no histórico e validar. Depois de salvar na branch main, use **Actions → Publish release → Run workflow** para gerar e publicar os pacotes. É possível repetir pelo botão **Actions → Publish release → Run workflow**. Confira o resultado antes de anunciar. Isso não substitui o envio e a revisão de cada atualização no diretório da OpenAI.

## Limites e suporte

Não oferece memória permanente, trabalho em segundo plano, tratamento médico nem garantia de produtividade. O comportamento depende do contexto, do modelo e das ferramentas disponíveis. Consulte [Privacidade](PRIVACY.md).

Suporte: rodrigo@uppercut.studio. Envie apenas exemplos mínimos, sem dados privados.

Licença [MIT](LICENSE): pode reutilizar e modificar, mantendo os avisos de autoria e licença da Uppercut Studio. Sugestões e correções podem entrar pelas issues e pull requests deste repositório.
