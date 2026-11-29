# Retomar

Retome de onde parou.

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

A skill acompanha o idioma da conversa. Não inclui servidor, conta adicional, chave de API ou integração paga. O plano, as ferramentas e os custos do aplicativo continuam valendo.

## Instalação

Baixe a [versão 1.0.0](https://github.com/Uppercut-Studio/retomar/releases/tag/v1.0.0). Para importar a skill, escolha `retomar-skill-1.0.0.zip`. O ZIP de plugin é o pacote preparado para o portal da OpenAI; o ZIP de código-fonte contém o projeto editável.

O plugin portátil fica em `plugin/`; a skill avulsa, em `plugin/skills/retomar/`. Em contas com upload de skills, o caminho é Plugins → Skills → Add → Upload from your computer. Os ZIPs são gerados pelo comando `python scripts/build_release.py`.

**Status:** preparada para envio; ainda não enviada, aprovada ou publicada no diretório oficial. O portal exige verificar a identidade do publicador antes do upload.

## Limites e suporte

Não oferece memória permanente, trabalho em segundo plano, tratamento médico nem garantia de produtividade. O comportamento depende do contexto, do modelo e das ferramentas disponíveis. Consulte [Privacidade](PRIVACY.md).

Suporte: rodrigo@uppercut.studio. Envie apenas exemplos mínimos, sem dados privados.

Licença [MIT](LICENSE): pode reutilizar e modificar, mantendo os avisos de autoria e licença da Uppercut Studio. Sugestões e correções podem entrar pelas issues e pull requests deste repositório.
