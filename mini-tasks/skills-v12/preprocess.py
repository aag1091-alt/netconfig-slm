"""Extra input features for v12. Preserve the old symbol numbers and label vocabulary."""
import re

# Lexical evidence only. Keep a port mention distinct from the noun 'target'.
SYMBOLS = ("context subject verified check wait deferred rest scope datafield voicefield "
           "requester proceed first history").split()
EXTEND = {
    "subject":"target port interface destination number",
    "verified":"verified validated approved confirmed right correct fine valid good certain written authorized",
    "check":"confirm verify validate check ask checking confirmation approval review consult double-check",
    "maybe":"debatable disputed questionable undecided dubious doubtful ambiguous unsure clarify uncertain unclear unspecified unknown confused unconfirmed",
    "wait":"wait await pending until awaiting",
    "deferred":"pause suspend postpone defer freeze halt",
    "rest":"rest remainder others remaining",
    "scope":"strictly solely exclusively",
    "requester":"me us customer operator owner",
    "proceed":"proceed continue implement run go apply",
    "first":"first before",
    "history":"old prior earlier previous outdated notes documentation comments superseded",
    "request":"task ticket batch proposal instruction project procedure activity",
    "keep":"maintain safeguard save",
    "protect":"fixed unmodified unchanged forbidden excluded exempt safe isolated unaltered",
    "leave":"omit ignore bypass exclude avoid spare",
    "stop":"cancel retract annul terminate scrap void quash abandon revoke rescind discontinue",
    "datafield":"data access",
    "voicefield":"voice",
}
EXTRA = {w:k for k,words in EXTEND.items() for w in words.split()}


def symbols(text, target, port, short, table, encode):
    def alias(m):
        return " boundtarget " if short(m[1]) == short(target) else " boundother "
    text=port.sub(alias,text.lower().replace("’","'"))
    text=re.sub(r"\b(?:hands?[- ]off|out of bounds|off limits|out of scope|no[- ]touch|do not use)\b","protected",text)
    text=re.sub(r"\b(?:hold off|put on hold|stand down|call off)\b","pause",text)
    text=re.sub(r"\b(?:as is|the same|as they are|as it is)\b","unchanged",text)
    text=re.sub(r"\b(?:not sure|in doubt|not certain|not confirmed|not verified|not clear)\b","uncertain",text)
    tokens=["change"]
    for word in re.findall(r"[a-z]+(?:[-'][a-z]+)*|\d+",text):
        marker={"boundtarget":"target","boundother":"other","directiveboundary":"context"}
        token=marker.get(word, "num" if word.isdigit() else EXTRA.get(word,table.get(word)))
        if token and not (tokens[-1]==token and token in ("protect","field","num","subject")):
            tokens.append(token)
    return encode(tokens) if len(tokens)<63 else None


# Same anchored fields and value checks as the original grammar. Value-first
# forms are limited to a single access or voice VLAN update.
def alternatives(pattern, value):
    field=r"(data|access|voice)"
    return [
        (re.compile(r"\b"+pattern+r"\s+(?:needs?|requires?|gets?|should (?:have|use)|must (?:have|use)|will use)\s+(?:vlan\s+)?"+value+r"\s+(?:as|for)\s+(?:(?:the|its)\s+)?"+field+r"(?:\s+vlan)?(?=[.!; ]|$)",re.I),(0,2,1)),
        (re.compile(r"\b(?:set|assign|use|put|apply|configure|select|make)\s+(?:the\s+)?vlan\s+"+value+r"\s+(?:as|for)\s+(?:(?:the|its)\s+)?"+field+r"(?:\s+vlan)?\s+(?:on|of|for|at)\s+"+pattern+r"(?=[.!; ]|$)",re.I),(2,1,0)),
        (re.compile(r"\b(?:set|assign|use|put|apply|configure|select)\s+(?:the\s+)?"+field+r"\s+vlan\s+"+value+r"\s+(?:on|to|for|at)\s+"+pattern+r"(?=[.!; ]|$)",re.I),(2,0,1)),
        (re.compile(r"\b"+pattern+r"\s+(?:needs?|requires?|gets?|should (?:have|use)|must (?:have|use)|will use)\s+(?:the\s+)?"+field+r"\s+vlan\s+"+value+r"(?=[.!; ]|$)",re.I),(0,1,2)),
    ]


CANCEL = re.compile(r"\b(?:cancel|withdraw|abort|undo|stop all|revoke|make no changes|no edits whatsoever|change nothing(?! else)|(?:do not|don't) (?:change|modify|touch) (?:a thing|anything(?! else)))\b",re.I)
LIMIT = re.compile(r"\b(?:on|for|to|at|involving|affecting|concerning|regarding)\s+(?=(?:gigabitethernet|gi|port|interface)\s*\d)",re.I)


def stop_scope(text, target, port, short):
    # Only a governed port in the same clause can narrow an explicit stop.
    protected=False
    for clause in re.split(r"[.;!\n]|\b(?:but|however)\b",text):
        for cue in CANCEL.finditer(clause):
            tail=clause[cue.end():]
            limit=LIMIT.search(tail)
            if limit is None or re.search(r"\b(?:except|excluding|unless)\b|,",tail[:limit.start()]):
                return "cancel"
            refs={short(m[1]) for m in port.finditer(tail[limit.end():])}
            if not refs or re.search(r"\b(?:except|excluding|unless)\b",tail):
                return "cancel"
            if target in refs:
                protected=True
    return "preserve" if protected else None
