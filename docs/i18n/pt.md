<!-- Made by scripts/build.py from packaging/i18n/pt.txt: edit that file -->
<p align="center"><img src="../../assets/cover-en.png" alt="taskoutfit" width="100%"></p>

<h1 align="center">taskoutfit</h1>

<p align="center"><b>Uma camada de qualidade para assistentes de IA. Define a tarefa, aplica as regras da profissão correspondente e verifica o resultado antes de informá-lo como concluído.</b></p>

<p align="center" id="languages">
<a href="../../README.md">English</a> · <a href="../../docs/i18n/uk.md">Українська</a> · <a href="../../README.ru.md">Русский</a> · <a href="../../docs/i18n/zh.md">简体中文</a> · <a href="../../docs/i18n/es.md">Español</a> · <b>Português (Brasil)</b> · <a href="../../docs/i18n/fr.md">Français</a> · <a href="../../docs/i18n/de.md">Deutsch</a> · <a href="../../docs/i18n/ja.md">日本語</a> · <a href="../../docs/i18n/ko.md">한국어</a> · <a href="../../docs/i18n/hi.md">हिन्दी</a> · <a href="../../docs/i18n/it.md">Italiano</a>
</p>

<p align="center"><sub>Tradução do essencial. A versão completa e mais recente: <a href="../../README.md">English</a></sub></p>

## Instalação

**Uma única mensagem para a sua IA.** Copie este texto e envie-o ao programa de IA que você utiliza. Ele identifica em qual programa funciona, instala o plugin e faz a configuração. O programa pode pedir que você aprove os comandos.

```text
Instale e configure o taskoutfit para mim: https://github.com/rettargatted/taskoutfit
Leia https://raw.githubusercontent.com/rettargatted/taskoutfit/main/INSTALL.md e siga a parte referente ao programa em que você funciona.
Execute todas as etapas por conta própria, escolha as configurações recomendadas e verifique o resultado. Recorra a mim apenas para o que não puder fazer sem mim.
Mantenha minhas configurações, meus arquivos e os outros plugins como estão.
Se você não tiver acesso ao meu computador, nada pode ser instalado. Diga isso em uma frase, cite Claude Code, Codex e Gemini CLI como programas em que esta mensagem instala tudo e, a partir de agora, siga neste chat as regras dessa página.
Se a página também não abrir, siga a partir de agora neste chat estas regras: avalie o pedido pelo objetivo, verifique os fatos, calcule os números, compare o resultado com o pedido e informe o que não foi verificado.
```

Um chat em um site não pode instalar programas. Nele, o mesmo texto aplica as regras ao chat atual.

## Instalação manual

Para instalar por conta própria, abra a seção adequada. Depois, abra um novo chat.

<details>
<summary><b>Claude Code</b></summary>

Execute o comando em um terminal e abra um novo chat. Uma breve configuração começa com a primeira mensagem.

```bash
claude plugin install taskoutfit --marketplace rettargatted/taskoutfit
```

</details>

<details>
<summary><b>GitHub Copilot CLI</b></summary>

Execute em um terminal:

```bash
copilot plugin marketplace add rettargatted/taskoutfit
copilot plugin install taskoutfit@taskoutfit
```

</details>

<details>
<summary><b>VS Code</b></summary>

Abra a Paleta de Comandos, escolha **Chat: Install Plugin from Source** e insira este endereço:

```
https://github.com/rettargatted/taskoutfit
```

</details>

<details>
<summary><b>Codex</b></summary>

Execute em um terminal; depois digite `/hooks` no Codex e aprove os hooks do taskoutfit:

```bash
codex plugin marketplace add rettargatted/taskoutfit
codex plugin add taskoutfit@taskoutfit
```

</details>

<details>
<summary><b>Gemini CLI</b></summary>

Execute em um terminal e confirme a instalação quando o programa perguntar:

```bash
gemini extensions install https://github.com/rettargatted/taskoutfit --ref gemini
```

</details>

<details>
<summary><b>Cursor</b></summary>

Execute em um terminal e reinicie o Cursor:

```bash
git clone https://github.com/rettargatted/taskoutfit ~/taskoutfit
mkdir -p ~/.cursor/plugins/local
cp -R ~/taskoutfit/plugin ~/.cursor/plugins/local/taskoutfit
```

</details>

<details>
<summary><b>OpenCode</b></summary>

Execute em um terminal:

```bash
opencode plugin add 'github:rettargatted/taskoutfit::path:plugin'
```

</details>

<details>
<summary><b>Qwen Code</b></summary>

Execute em um terminal e confirme a instalação quando o programa perguntar:

```bash
git clone -b qwen https://github.com/rettargatted/taskoutfit ~/taskoutfit-qwen
qwen extensions install ~/taskoutfit-qwen
```

</details>

<details>
<summary><b>Factory Droid</b></summary>

Execute em um terminal:

```bash
droid plugin marketplace add https://github.com/rettargatted/taskoutfit
droid plugin install taskoutfit@taskoutfit --scope user
```

</details>

<details>
<summary><b>Google Antigravity</b></summary>

Execute em um terminal e confirme a instalação quando o programa perguntar:

```bash
git clone -b antigravity https://github.com/rettargatted/taskoutfit ~/taskoutfit-antigravity
agy plugin install ~/taskoutfit-antigravity
```

</details>

<details>
<summary><b>Vários programas ao mesmo tempo, somente como texto</b></summary>

O instalador adiciona as regras e habilidades aos programas que encontra, sem código que funcione por conta própria. Ele mostra todas as alterações previstas e só prossegue após a sua confirmação.

```bash
git clone https://github.com/rettargatted/taskoutfit ~/taskoutfit
python3 ~/taskoutfit/install.py
```

</details>

<details>
<summary><b>Chats em sites: ChatGPT, Gemini, Claude</b></summary>

Os comandos criam a pasta `taskoutfit-for-chats` com regras concisas para as configurações do chat e habilidades para enviar onde o serviço permitir.

```bash
git clone https://github.com/rettargatted/taskoutfit ~/taskoutfit
python3 ~/taskoutfit/scripts/setup.py chat ~
```

</details>

Alcance e situação de cada plugin: [PLUGINS](../PLUGINS.md)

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
