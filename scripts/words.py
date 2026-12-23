"""What a person can say to taskoutfit itself, and how it is recognised. The same words work in every program."""
import re

import home

NAME = r"(?:taskoutfit|конвейер)"
TURN = r"(?:(?:turn|switch)\s+)?(?:on|off)|enable|disable|вкл\w*|выкл\w*|откл\w*"
SWITCH = re.compile(rf"^(?:{NAME}\s+(?:{TURN})|(?:{TURN})\s+{NAME}|(?:turn|switch)\s+{NAME}\s+(?:on|off))"
                    r"(?P<all>\s+(?:everywhere|in all chats|везде|во всех чатах))?[\s.!]*$", re.I)
INFO = re.compile(rf"^{NAME}(\s+(?:status|help|статус|помощь))?[\s.!?]*$", re.I)
SETUP = re.compile(rf"^(?:{NAME}\s+(?:setup|set up|настрой\w*)|(?:set\s*up|remove|uninstall|export|настро\w+|удали\w*|перенеси)\s+(?:the\s+)?(?:(?:skills|навыки)\s+)?{NAME})\b", re.I)
KEEP = re.compile(r"^(?:remember|запомни)\s*:\s*(\S.*)$", re.I | re.S)
FORCE = re.compile(rf"^{NAME}\s*([0-4])?\s*:\s*", re.I)
STOP = re.compile(r"^(stop|cancel|enough|no checks|стоп|хватит|отмена|достаточно|без проверки)[\s.!]*$", re.I)
SHORT_REPLY = re.compile(r"^(yes|no|ok|okay|go|go on|start|continue|thanks|thank you|да|нет|ок|окей|давай|делай|начинай|продолжай|спасибо)[\s!.+]*$", re.I)

ONLY = re.compile(rf"^{NAME}\s+(?:only|только)\s+(?:in\s+|в\s+)?(\S.*)$", re.I)
USAGE = re.compile(rf"^{NAME}\s+(?:usage|cost|расход\w*|стоимость)(?:\s+(\d+))?[\s.!?]*$", re.I)
RESUME = re.compile(r"^(?:(?:please\s+)?(?:continue|resume|pick up)\s+(?:from\s+)?(?:the\s+|my\s+)?(?:last|previous)\s+(?:chat|session|work|task)"
                    r"|(?:продолжи|продолжай|продолжим)\s+(?:с\s+)?(?:прошл|последн|предыдущ)\w+\s+(?:чат|сесси|разговор|работ|задач)\w*)\b", re.I)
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
