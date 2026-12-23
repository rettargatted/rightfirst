"""What a person can say to taskoutfit itself, and how it is recognised. The same words work in every program."""
import re

import home

NAME = r"(?:taskoutfit|конвейер)"
TURN = r"(?:(?:turn|switch)\s+)?(?:on|off)|enable|disable|вкл\w*|выкл\w*|откл\w*"
SWITCH = re.compile(rf"^(?:{NAME}\s+(?:{TURN})|(?:{TURN})\s+{NAME}|(?:turn|switch)\s+{NAME}\s+(?:on|off))"
                    r"(?P<all>\s+(?:everywhere|in all chats|везде|во всех чатах))?[\s.!]*$", re.I)
INFO = re.compile(rf"^{NAME}(\s+(?:status|help|статус|помощь))?[\s.!?]*$", re.I)
SETUP = re.compile(rf"^(?:{NAME}\s+(?:setup|set up|настрой\w*)|(?:set\s*up|remove|uninstall|export|настро\w+|удали\w*|перенеси)\s+(?:the\s+)?(?:(?:skills|навыки)\s+)?{NAME})\b", re.I)
KEEP = re.compile(r"^(?:remember|запомни|запам['’ʼ]ятай|记住|記住|recuerda|lembre(?:-se)?|lembra|retiens|souviens-toi|merke?(?: dir)?|覚えて(?:おいて)?|기억해(?: ?줘)?|याद रख(?:ो|ें|ना)|ricorda)\s*[:：]\s*(\S.*)$", re.I | re.S)
FORCE = re.compile(rf"^{NAME}\s*([0-4])?\s*:\s*", re.I)
# Short words of the other languages of the documentation: Ukrainian, Chinese, Spanish, Portuguese, French, German, Japanese, Korean, Hindi, Italian.
# They count only as the whole message, so "sí, pero no lo borres" is never taken for a yes.
MORE_STOP = ("досить|скасуй|без перевірки|停|停止|取消|够了|不用检查|para|detente|basta|cancela|cancelar|sin comprobar|pare|chega|sem verificar|arrête|annule|assez|sans vérifier"
             "|halt|genug|abbrechen|ohne prüfung|止めて|やめて|中止|ストップ|キャンセル|그만|멈춰|취소|रुको|बस|रद्द करो|ferma|fermati|annulla|senza verifica")
MORE_YES = ("так|звісно|гаразд|згоден|згодна|підтверджую|дозволяю|видаляй|是|是的|好|好的|可以|确认|同意|sí|si|claro|de acuerdo|confirmo|adelante|hazlo|sim|pode|pode fazer"
            "|oui|d['’]accord|vas-y|allez-y|je confirme|ja|klar|einverstanden|ich bestätige|mach das|mach es|はい|お願いします|いいよ|実行して|네|예|응|좋아|좋아요|확인|진행해|해줘"
            "|हाँ|हां|जी हाँ|जी हां|ठीक है|कर दो|sì|va bene|confermo|procedi|fallo|d['’]accordo")
MORE_SHORT = ("ні|дякую|продовжуй|починай|роби|不|不是|不要|谢谢|继续|开始|gracias|continúa|sigue|empieza|não|obrigad[oa]|continua|começa|non|merci|commence|nein|danke|weiter|mach weiter|los"
              "|いいえ|ありがとう|ありがとうございます|続けて|始めて|아니|아니요|감사합니다|고마워|계속|계속해|시작해|नहीं|धन्यवाद|जारी रखो|शुरू करो|grazie|inizia")
END = r"[\s.!+。！।]*$"
STOP = re.compile(rf"^(stop|cancel|enough|no checks|стоп|хватит|отмена|достаточно|без проверки|{MORE_STOP}){END}", re.I)
SHORT_REPLY = re.compile(r"^(yes|no|ok|okay|go|go on|start|continue|thanks|thank you|да|нет|ок|окей|давай|делай|начинай|продолжай|спасибо"
                         rf"|{MORE_YES}|{MORE_SHORT}){END}", re.I)
# consent to a held command
YES = re.compile(r"^(?:yes|yep|sure|ok|okay|go ahead|do it|confirm\w*|agreed|да|ага|ок|давай|делай|удаляй|удали|подтверждаю|соглас\w+|разрешаю|можно)\b(?!.*\b(?:not|don'?t|no|не|нет|но|but)\b)"
                 rf"|^(?:{MORE_YES})(?:[\s,，、]+(?:{MORE_YES})){{0,2}}{END}", re.I | re.S)

ONLY = re.compile(rf"^{NAME}\s+(?:only|только)\s+(?:in\s+|в\s+)?(\S.*)$", re.I)
USAGE = re.compile(rf"^{NAME}\s+(?:usage|cost|расход\w*|стоимость)(?:\s+(\d+))?[\s.!?]*$", re.I)
RESUME = re.compile(r"^(?:(?:please\s+)?(?:continue|resume|pick up)\s+(?:from\s+)?(?:the\s+|my\s+)?(?:last|previous)\s+(?:chat|session|work|task)"
                    r"|(?:продолжи|продолжай|продолжим)\s+(?:с\s+)?(?:прошл|последн|предыдущ)\w+\s+(?:чат|сесси|разговор|работ|задач)\w*)\b"
                    r"|^(?:продовж(?:и|уй)?\s+(?:останн|попередн)\w+\s+(?:чат|розмов|робот)\w*|继续(?:上一个|上一次|上次)的?(?:聊天|对话|会话|任务)|(?:continúa|continua|sigue con)\s+(?:el\s+último\s+chat|la\s+última\s+conversación)"
                    r"|(?:continue|continua)\s+(?:o\s+último\s+chat|a\s+última\s+conversa)|(?:continue|reprends)\s+(?:le\s+dernier\s+chat|la\s+dernière\s+conversation)"
                    r"|(?:setze?\s+den\s+letzten\s+chat\s+fort|mach\s+mit\s+dem\s+letzten\s+chat\s+weiter)|(?:前回|前)の(?:チャット|会話)(?:の続き|を続けて)|(?:지난|이전|마지막)\s*(?:채팅|대화)(?:을|를)?\s*(?:계속|이어)"
                    r"|पिछली\s+(?:चैट|बातचीत)\s+जारी|continua\s+(?:l['’]ultima\s+chat|l['’]ultima\s+conversazione))", re.I)
SWAP = re.compile(rf"^(?:{NAME}\s+(?:switch|replace|перенос|замени\w*)[\s.!]*$|(?:switch|move|migrate|перейти|перейди|переход)\s+(?:from|с|со)\s+\S.*\s+(?:to|на)\s+{NAME}\b)", re.I)


def part_switch(msg):
    """"taskoutfit off memory", "turn off checks in taskoutfit", «выключи в taskoutfit память»: (part, on) or None."""
    if len(msg) > 90 or not re.search(rf"\b{NAME}\b", msg, re.I):
        return None
    turn = re.search(r"\b(?:(?:turn|switch)\s+)?(on|off)\b|\b(enable|disable|вкл\w*|выкл\w*|откл\w*|верни)\b", msg, re.I)
    if not turn:
        return None
    rest = re.sub(rf"\b{NAME}\b", " ", msg[:turn.start()] + " " + msg[turn.end():], flags=re.I)
    rest = re.sub(r"\b(?:turn|switch|the|in|for|please|part|в|из|для|часть|пожалуйста)\b|[.,!:«»\"'`]", " ", rest, flags=re.I)
    part = home.part_named(rest)
    return part and (part, not re.match(r"off|disable|выкл|откл", (turn[1] or turn[2]).lower()))


def asks_person(text):
    """The last line is a question: the person has to answer before the work can go on."""
    lines = (text or "").strip().splitlines()
    return bool(lines) and lines[-1].rstrip(" *_`\"»”)").endswith(("?", "？", "؟"))


ENGLISH = re.compile(r"\b(?:the|is|are|of|to|for|my|this|that|with|what|how|why|when|where|who|which|you|your|make|write|build|fix|create|add|explain|please|does|can|should|and)\b", re.I)


def other_language(text):
    """Neither English nor Russian: the lists of words here do not cover it, so the model has to choose the card and nothing is moved to a smaller model."""
    letters = [c for c in text if c.isalpha()]
    latin = sum(c < "\u0250" for c in letters)
    cyrillic = sum("\u0400" <= c <= "\u04ff" for c in letters)
    if latin + cyrillic < len(letters) / 2:
        return True
    if cyrillic > latin:
        return bool(re.search("[іїєґ]", text, re.I))
    return bool(letters) and not ENGLISH.search(text)
