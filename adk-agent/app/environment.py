"""Середовище агента: перевірені відомості про модель архітектури ПЗ C4.

Детермінований код без LLM. Джерела фактів:
- Simon Brown, "The C4 model for visualising software architecture" (https://c4model.com/)
- Simon Brown, "Software Architecture for Developers", Vol. 2 (Visualise, document and explore
  your software architecture)
"""

C4_CONCEPTS: dict[str, str] = {
    "system-context": (
        "Діаграма System Context (рівень 1): показує програмну систему як єдине ціле "
        "в її оточенні — користувачів (персон) і зовнішні системи, з якими вона взаємодіє. "
        "Внутрішня будова та конкретні технології на цьому рівні навмисно не деталізуються."
    ),
    "container": (
        "Діаграма Container (рівень 2): деталізує програмну систему до окремих розгортуваних "
        "або виконуваних блоків і сховищ даних (вебзастосунку, API, мобільного застосунку, БД), "
        "показуючи їхні відповідальності, технології та взаємодію. У моделі C4 контейнер не "
        "тотожний Docker-контейнеру."
    ),
    "component": (
        "Діаграма Component (рівень 3): розкладає один контейнер на основні логічні компоненти "
        "(модулі, контролери, сервіси чи репозиторії) та описує їхні відповідальності, зв'язки "
        "й деталі реалізації."
    ),
    "code": (
        "Діаграма Code (рівень 4): найдетальніший рівень C4, що відображає внутрішню будову "
        "окремого компонента через класи, інтерфейси, методи й зв'язки (наприклад, UML-діаграму "
        "класів). Такі діаграми рідко створюють вручну — зазвичай їх генерують з коду в IDE "
        "або будують лише для найскладніших елементів."
    ),
    "person": (
        "Person (персона): базовий елемент моделі C4, що позначає людину-користувача програмної "
        "системи — конкретну роль, актора або тип користувача (наприклад, клієнта чи адміністратора). "
        "Відображається на діаграмах System Context і Container."
    ),
    "software-system": (
        "Software System (програмна система): найвищий рівень абстракції в моделі C4, що позначає "
        "цілісну систему, яка створює цінність для користувачів. На діаграмі System Context може "
        "бути як власною системою команди, так і зовнішньою системою, з якою відбувається інтеграція."
    ),
}

DIAGRAM_AUDIENCES: dict[str, str] = {
    "system-context": (
        "Усі зацікавлені сторони (технічні та нетехнічні): бізнес-аналітики, замовники, "
        "менеджери продукту, користувачі, архітектори та розробники."
    ),
    "container": (
        "Переважно технічна аудиторія: архітектори ПЗ, розробники, DevOps-інженери "
        "та команди експлуатації всередині й поза межами команди проєкту."
    ),
    "component": (
        "Архітектори ПЗ та розробники, які проєктують, реалізують і супроводжують "
        "конкретний контейнер."
    ),
    "code": (
        "Архітектори ПЗ та розробники, які працюють безпосередньо з вихідним кодом "
        "відповідного компонента."
    ),
}

LEVEL_ALIASES: dict[str, str] = {
    "1": "system-context",
    "l1": "system-context",
    "level-1": "system-context",
    "context": "system-context",
    "system-context-diagram": "system-context",
    "2": "container",
    "l2": "container",
    "level-2": "container",
    "container-diagram": "container",
    "3": "component",
    "l3": "component",
    "level-3": "component",
    "component-diagram": "component",
    "4": "code",
    "l4": "code",
    "level-4": "code",
    "code-diagram": "code",
}

NOT_FOUND = "NOT_FOUND"


def normalize_name(name: str) -> str:
    """Зводить 'System Context', 'system_context', ' SYSTEM-CONTEXT ' до 'system-context'."""
    return name.strip().lower().replace(" ", "-").replace("_", "-")


def lookup_c4_concept(name: str) -> str:
    """Return verified information about one C4 model concept or diagram level.

    Use it when the user asks about a specific C4 concept such as
    system-context, container, component, code, person, or software-system.

    Args:
        name: identifier of the C4 concept, for example "container" or "system-context".

    Returns:
        "<id>: <description>" or a line starting with NOT_FOUND.
    """
    key = normalize_name(name)
    if key not in C4_CONCEPTS:
        return f"{NOT_FOUND}: no verified information about C4 concept '{name}'."
    return f"{key}: {C4_CONCEPTS[key]}"


def get_audience(level: str) -> str:
    """Return the intended target audience for one C4 diagram level.

    Use it when the user asks who a specific C4 diagram level is intended for
    (for example stakeholders, developers, or architects). Applies only to the
    four diagram levels: system-context (level 1), container (level 2),
    component (level 3), and code (level 4).

    Args:
        level: C4 diagram level identifier, e.g. "system-context", "container",
            "component", "code", or "level-2".

    Returns:
        "<level> audience: <description>" or a line starting with NOT_FOUND.
    """
    raw_key = normalize_name(level)
    key = LEVEL_ALIASES.get(raw_key, raw_key)
    if key not in DIAGRAM_AUDIENCES:
        return (
            f"{NOT_FOUND}: '{level}' is not a valid C4 diagram level for audience lookup "
            "(valid levels: system-context, container, component, code)."
        )
    return f"{key} audience: {DIAGRAM_AUDIENCES[key]}"


def list_c4_concepts() -> str:
    """Return identifiers of all C4 model concepts known to the environment."""
    return ", ".join(sorted(C4_CONCEPTS))
