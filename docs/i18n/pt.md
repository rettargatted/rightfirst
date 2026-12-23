<!-- Made by scripts/build.py from packaging/i18n/pt.txt: edit that file -->
<p align="center"><img src="../../assets/cover-en.png" alt="taskoutfit" width="100%"></p>

<h1 align="center">taskoutfit</h1>

<p align="center"><b>Uma camada de qualidade para assistentes de IA. Define a tarefa, aplica as regras da profissão correspondente e verifica o resultado antes de informá-lo como concluído.</b></p>

<p align="center" id="languages">
<a href="../../README.md">English</a> · <a href="../../docs/i18n/uk.md">Українська</a> · <a href="../../README.ru.md">Русский</a> · <a href="../../docs/i18n/zh.md">简体中文</a> · <a href="../../docs/i18n/es.md">Español</a> · <b>Português (Brasil)</b> · <a href="../../docs/i18n/fr.md">Français</a> · <a href="../../docs/i18n/de.md">Deutsch</a> · <a href="../../docs/i18n/ja.md">日本語</a> · <a href="../../docs/i18n/ko.md">한국어</a> · <a href="../../docs/i18n/hi.md">हिन्दी</a> · <a href="../../docs/i18n/it.md">Italiano</a>
</p>

<p align="center"><sub>Tradução do essencial. A versão completa e mais recente: <a href="../../README.md">English</a></sub></p>

## Instalação

**Claude Code.** Execute o comando em um terminal e abra um novo chat. Uma breve configuração começa com a primeira mensagem.

```bash
claude plugin install taskoutfit --marketplace rettargatted/taskoutfit
```

**Outros programas. Cada um tem seu próprio plugin:**

| Programa | Instalação |
|---|---|
| GitHub Copilot CLI | `copilot plugin marketplace add rettargatted/taskoutfit`<br>`copilot plugin install taskoutfit@taskoutfit` |
| VS Code | Command Palette, **Chat: Install Plugin from Source**, `https://github.com/rettargatted/taskoutfit` |
| Codex | `codex plugin marketplace add rettargatted/taskoutfit`<br>`/plugins`, `/hooks` |
| Gemini CLI | `gemini extensions install https://github.com/rettargatted/taskoutfit --ref gemini` |
| Factory Droid | `droid plugin marketplace add https://github.com/rettargatted/taskoutfit`<br>`droid plugin install taskoutfit@taskoutfit --scope user` |
| OpenCode | `opencode plugin add 'github:rettargatted/taskoutfit::path:plugin'` |
| Cursor, Qwen Code, Google Antigravity | [dois ou três comandos, listados aqui](../PLUGINS.md#installation) |

Requisito: Python 3.9 ou posterior. Sem outras dependências.

## A diferença na prática

| Solicitação | Resultado frequente sem regras | Com taskoutfit |
|---|---|---|
| “Faça uma página para a nossa cafeteria” | A página é criada na hora, com preços inventados e sem verificação no celular | Primeiro são definidos o público, o conteúdo e os critérios de aceitação. A página é conferida na largura de celular e de computador, e os dados que faltam são listados |
| “Continua sem funcionar” | Tenta-se outra suposição | A falha é reproduzida, a causa é identificada e corrigida, e o cenário original é repetido |
| “Preços em euros, eu já disse” | A instrução se perde no chat seguinte | A instrução é salva e aplicada nos chats seguintes |
| “Qual é a diferença entre TCP e UDP?” | Uma resposta | Uma resposta, sem etapas adicionais |

## Como funciona

<p align="center"><img src="../../assets/demo-en.gif" alt="Como funciona" width="100%"></p>

Cada solicitação recebe um de cinco níveis, conforme a quantidade de trabalho e o custo de um erro. A seleção é automática e não exige comandos. Uma pergunta não recebe etapas adicionais; uma tarefa importante recebe regras profissionais e uma verificação independente; um projeto crítico recebe uma especificação, agentes separados para o trabalho, a revisão e os testes, e um conselho de três.

<p align="center"><img src="../../assets/levels-en.png" alt="Cinco níveis, de uma pergunta a um projeto crítico" width="100%"></p>

No Claude Code, o programa devolve o trabalho enquanto faltar uma verificação obrigatória. O número de devoluções é limitado, e as verificações não concluídas são indicadas na resposta. [HOW-IT-WORKS](../HOW-IT-WORKS.md)

## Profissões e tarefas

Regras para 142 profissões e tarefas, 426 métodos de trabalho e 13 padrões detalhados. As regras aplicáveis são selecionadas para cada solicitação, e só elas são carregadas; as demais não ocupam espaço no chat.

<p align="center"><a href="../PROFESSIONS.md"><img src="../../assets/professions-en.png" alt="Profissões e tarefas" width="100%"></a></p>

As fichas de saúde, direito, finanças e construção contêm regras gerais de trabalho. Elas não substituem um profissional habilitado.

## Componentes

| Componente | Função |
|---|---|
| **checks** | Determina a profundidade da verificação de cada solicitação |
| **briefs** | Transforma uma solicitação curta em uma especificação |
| **professional rules** | Aplica os padrões da profissão correspondente |
| **corrections** | Guarda as correções do usuário e as aplica depois |
| **working rules** | Exige verificar em vez de supor e não fazer mudanças além do pedido |
| **planner** | Gerencia projetos grandes ao longo de vários chats |
| **prompt writer** | Prepara prompts para outras ferramentas de IA: imagens, vídeo, voz e código |
| **strict check** | Revisão ampliada para saúde, dinheiro, direito e exclusão irreversível |
| **tool offers** | Recomenda uma ferramenta de uma lista revisada. A instalação exige aprovação |
| **my skills** | Leva em conta as habilidades já instaladas |
| **model choice** | No Claude Code, atribui a cada solicitação um modelo adequado, nunca acima do escolhido para o chat |
| **command guard** | Retém um comando que destruiria trabalho até você concordar |
| **short output** | Encurta saídas longas de testes e compilações. Os erros ficam inteiros, e o texto completo é guardado em um arquivo |
| **continuation** | Anota onde um chat parou, para que o próximo na mesma pasta possa continuar |
| **backups** | Cria toda semana uma cópia local das configurações do Claude |

Escreva suas solicitações em português; as respostas também virão em português. Os comandos são iguais em todos os idiomas:

| Mensagem | Efeito |
|---|---|
| `taskoutfit off briefs` / `taskoutfit on briefs` | Desativa ou ativa um componente |
| `taskoutfit off` / `taskoutfit off everywhere` | Suspende o taskoutfit neste chat ou em todos |
| `taskoutfit 1: …` | Define o nível manualmente, de 0 a 4 |
| `remember: …` | Guarda uma regra para todos os chats seguintes |
| `continue the last chat` | Continua de onde parou o chat anterior desta pasta |
| `taskoutfit usage` | Mostra o uso dos últimos dias por modelo e projeto |
| `taskoutfit status` | Executa uma autoverificação, sem chamadas ao modelo |

## Configuração existente

O taskoutfit funciona com a configuração já existente. Quando solicitado, revisa CLAUDE.md, regras e habilidades e propõe melhorias. Cada mudança é mostrada por inteiro e feita somente após aprovação; as versões anteriores são mantidas e podem ser restauradas.

Se você vem de outro projeto, uma tabela de doze projetos conhecidos mostra o que substitui o quê. [SWITCHING](../SWITCHING.md)

## Compatibilidade

| Programa | Estado | Modelo |
|---|---|---|
| Claude Code | **verificado** | o taskoutfit escolhe para cada solicitação |
| Gemini CLI | **verificado** | o taskoutfit passa perguntas simples do Pro para o Flash (experimental) |
| OpenCode | **verificado** | o taskoutfit passa perguntas simples para um modelo mais barato do mesmo provedor (experimental) |
| GitHub Copilot CLI, Codex | **verificado** | o modelo que você escolheu |
| VS Code, Cursor, Qwen Code, Google Antigravity, Factory Droid | experimental | o modelo que você escolheu |

*Verificado*: instalado, com o carregamento confirmado pelo programa. *Experimental*: feito conforme a documentação oficial do programa e ainda não confirmado nele. Quando um programa não permite que um plugin troque o modelo, falta apenas essa função.

## Segurança e privacidade

- Sem servidor, conta, telemetria ou serviço em segundo plano
- Nenhuma senha ou chave é solicitada
- Todos os dados ficam no computador e podem ser removidos por completo

[SECURITY](../../SECURITY.md)

## Quanto custa?

O taskoutfit é gratuito. Em um chat do Claude Code com Opus, uma solicitação comum consumiu de 45 a 61% menos do que sem o taskoutfit, porque o Sonnet responde; uma importante consumiu de 10 a 14% mais, porque há uma verificação depois. Em um chat com Sonnet, uma pergunta simples consumiu de 82 a 88% menos, porque o Haiku responde; as demais solicitações não ficam mais baratas ali. [MEASUREMENTS](../MEASUREMENTS.md#cost-since-080)

## Atualização e remoção

| | Claude Code | Outros programas |
|---|---|---|
| Atualizar | `claude plugin update taskoutfit@taskoutfit` | [PLUGINS](../PLUGINS.md) |
| Remover | `remove taskoutfit completely`, `claude plugin uninstall taskoutfit@taskoutfit` | [PLUGINS](../PLUGINS.md) |

<sub>Projeto independente, sem ligação com a Anthropic nem com os fabricantes dos outros programas. [MIT](../../LICENSE)</sub>
