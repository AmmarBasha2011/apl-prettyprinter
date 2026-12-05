"""مولّد تلقائياً — مكتبة prettyprinter لـ APL.

مكتبة prettyprinter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prettyprinter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PRETTYPRINTER_FUNCS = {
    "بريتيبرينتير_بريتي_برينتير": "prettyprinter.PrettyPrinter",
    "بريتيبرينتير_بريتي_برينتير_برينت": "prettyprinter.PrettyPrinter.pprint",
    "بريتيبرينتير_بريتي_برينتير_بفورمات": "prettyprinter.PrettyPrinter.pformat",
    "بريتيبرينتير_بريتي_برينتير_فورمات": "prettyprinter.PrettyPrinter.format",
    "بريتيبرينتير_بريتي_برينتير_يسريدابل": "prettyprinter.PrettyPrinter.isreadable",
    "بريتيبرينتير_بريتي_برينتير_يسريكورسيف": "prettyprinter.PrettyPrinter.isrecursive",
    "بريتيبرينتير_بريتي_ريبر": "prettyprinter.pretty_repr",
    "بريتيبرينتير_بريتي_ستدليب_بريتي_بارتيال": "prettyprinter.pretty_stdlib.pretty_partial",
    "بريتيبرينتير_بريتي_ستدليب_بريتي_باسيكسيبتيون": "prettyprinter.pretty_stdlib.pretty_baseexception",
    "بريتيبرينتير_بريتي_ستدليب_بريتي_بيتز_تيميزون": "prettyprinter.pretty_stdlib.pretty_pytz_timezone",
    "بريتيبرينتير_بريتي_ستدليب_بريتي_بيتز_دست_تيميزون": "prettyprinter.pretty_stdlib.pretty_pytz_dst_timezone",
    "بريتيبرينتير_بريتي_ستدليب_بريتي_تاريخ": "prettyprinter.pretty_stdlib.pretty_date",
    "بريتيبرينتير_بريتي_ستدليب_بريتي_تاريخ_ووقت": "prettyprinter.pretty_stdlib.pretty_datetime",
    "بريتيبرينتير_بريتي_ستدليب_بريتي_تزينفو": "prettyprinter.pretty_stdlib.pretty_tzinfo",
    "بريتيبرينتير_بريتي_ستدليب_بريتي_تشينماب": "prettyprinter.pretty_stdlib.pretty_chainmap",
    "بريتيبرينتير_بريتي_ستدليب_بريتي_تيميزون": "prettyprinter.pretty_stdlib.pretty_timezone",
    "بريتيبرينتير_بريتي_ستدليب_بريتي_ديفاولتديكت": "prettyprinter.pretty_stdlib.pretty_defaultdict",
    "بريتيبرينتير_بريتي_ستدليب_بريتي_ديكوي": "prettyprinter.pretty_stdlib.pretty_deque",
    "بريتيبرينتير_بريتي_ستدليب_بريتي_فرق_زمني": "prettyprinter.pretty_stdlib.pretty_timedelta",
    "بريتيبرينتير_بريتي_ستدليب_بريتي_كاونتير": "prettyprinter.pretty_stdlib.pretty_counter",
    "بريتيبرينتير_بريتي_ستدليب_بريتي_مابينجبروكسي": "prettyprinter.pretty_stdlib.pretty_mappingproxy",
    "بريتيبرينتير_بريتي_ستدليب_بريتي_مسار": "prettyprinter.pretty_stdlib.pretty_path",
    "بريتيبرينتير_بريتي_ستدليب_بريتي_نوديس": "prettyprinter.pretty_stdlib.pretty_nodes",
    "بريتيبرينتير_بريتي_ستدليب_بريتي_ورديريديكت": "prettyprinter.pretty_stdlib.pretty_ordereddict",
    "بريتيبرينتير_بريتي_ستدليب_بريتي_وقت": "prettyprinter.pretty_stdlib.pretty_time",
    "بريتيبرينتير_بريتي_ستدليب_بريتي_ويد": "prettyprinter.pretty_stdlib.pretty_uuid",
    "بريتيبرينتير_بريتي_ستدليب_بريتي_ينوم": "prettyprinter.pretty_stdlib.pretty_enum",
    "بريتيبرينتير_بريتيبرينتير_بريتي_استدعاء": "prettyprinter.prettyprinter.pretty_call",
    "بريتيبرينتير_بريتيبرينتير_بريتي_استدعاء_الت": "prettyprinter.prettyprinter.pretty_call_alt",
    "بريتيبرينتير_بريتيبرينتير_بيثون_إلى_سدوكس": "prettyprinter.prettyprinter.python_to_sdocs",
    "بريتيبرينتير_بريتيبرينتير_تريلينج_كومينت": "prettyprinter.prettyprinter.trailing_comment",
    "بريتيبرينتير_بريتيبرينتير_ريجيستير_بريتي": "prettyprinter.prettyprinter.register_pretty",
    "بريتيبرينتير_بريتيبرينتير_كومينت": "prettyprinter.prettyprinter.comment",
    "بريتيبرينتير_بريتيبرينتير_هل_ريجيستيريد": "prettyprinter.prettyprinter.is_registered",
    "بريتيبرينتير_برينت": "prettyprinter.pprint",
    "بريتيبرينتير_بفورمات": "prettyprinter.pformat",
    "بريتيبرينتير_جلب_افتراضي_إعداد": "prettyprinter.get_default_config",
    "بريتيبرينتير_دوك_اليجن": "prettyprinter.doc.align",
    "بريتيبرينتير_دوك_انوتات": "prettyprinter.doc.annotate",
    "بريتيبرينتير_دوك_جمّع": "prettyprinter.doc.group",
    "بريتيبرينتير_دوك_دائماً_بريك": "prettyprinter.doc.always_break",
    "بريتيبرينتير_دوك_فاليدات_دوك": "prettyprinter.doc.validate_doc",
    "بريتيبرينتير_دوك_فلات_تشويك": "prettyprinter.doc.flat_choice",
    "بريتيبرينتير_دوك_فيل": "prettyprinter.doc.fill",
    "بريتيبرينتير_دوك_كونتيكستوال": "prettyprinter.doc.contextual",
    "بريتيبرينتير_دوك_كونكات": "prettyprinter.doc.concat",
    "بريتيبرينتير_دوك_نيست": "prettyprinter.doc.nest",
    "بريتيبرينتير_دوك_هانج": "prettyprinter.doc.hang",
    "بريتيبرينتير_دوكتيبيس_انوتاتيد": "prettyprinter.doctypes.Annotated",
    "بريتيبرينتير_دوكتيبيس_انوتاتيد_نورماليز": "prettyprinter.doctypes.Annotated.normalize",
    "بريتيبرينتير_دوكتيبيس_جمّع": "prettyprinter.doctypes.Group",
    "بريتيبرينتير_دوكتيبيس_جمّع_نورماليز": "prettyprinter.doctypes.Group.normalize",
    "بريتيبرينتير_دوكتيبيس_دائماً_بريك": "prettyprinter.doctypes.AlwaysBreak",
    "بريتيبرينتير_دوكتيبيس_دائماً_بريك_نورماليز": "prettyprinter.doctypes.AlwaysBreak.normalize",
    "بريتيبرينتير_دوكتيبيس_دوك": "prettyprinter.doctypes.Doc",
    "بريتيبرينتير_دوكتيبيس_دوك_نورماليز": "prettyprinter.doctypes.Doc.normalize",
    "بريتيبرينتير_دوكتيبيس_فلات_تشويك": "prettyprinter.doctypes.FlatChoice",
    "بريتيبرينتير_دوكتيبيس_فلات_تشويك_نورماليز": "prettyprinter.doctypes.FlatChoice.normalize",
    "بريتيبرينتير_دوكتيبيس_فيل": "prettyprinter.doctypes.Fill",
    "بريتيبرينتير_دوكتيبيس_فيل_نورماليز": "prettyprinter.doctypes.Fill.normalize",
    "بريتيبرينتير_دوكتيبيس_كونتيكستوال": "prettyprinter.doctypes.Contextual",
    "بريتيبرينتير_دوكتيبيس_كونكات": "prettyprinter.doctypes.Concat",
    "بريتيبرينتير_دوكتيبيس_كونكات_نورماليز": "prettyprinter.doctypes.Concat.normalize",
    "بريتيبرينتير_دوكتيبيس_نورماليز_دوك": "prettyprinter.doctypes.normalize_doc",
    "بريتيبرينتير_دوكتيبيس_نيست": "prettyprinter.doctypes.Nest",
    "بريتيبرينتير_دوكتيبيس_نيست_نورماليز": "prettyprinter.doctypes.Nest.normalize",
    "بريتيبرينتير_دوكتيبيس_نيل": "prettyprinter.doctypes.Nil",
    "بريتيبرينتير_دوكتيبيس_هارد_سطر": "prettyprinter.doctypes.HardLine",
    "بريتيبرينتير_ريندير_اس_أسطر": "prettyprinter.render.as_lines",
    "بريتيبرينتير_ريندير_افتراضي_ريندير_إلى_تدفق": "prettyprinter.render.default_render_to_stream",
    "بريتيبرينتير_ريندير_افتراضي_ريندير_إلى_نص": "prettyprinter.render.default_render_to_str",
    "بريتيبرينتير_سدوكتيبيس_S_انوتاتيون_اسحب": "prettyprinter.sdoctypes.SAnnotationPop",
    "بريتيبرينتير_سدوكتيبيس_S_انوتاتيون_بوش": "prettyprinter.sdoctypes.SAnnotationPush",
    "بريتيبرينتير_سدوكتيبيس_S_دوك": "prettyprinter.sdoctypes.SDoc",
    "بريتيبرينتير_سدوكتيبيس_S_سطر": "prettyprinter.sdoctypes.SLine",
    "بريتيبرينتير_سينتاكس_توكين": "prettyprinter.syntax.Token",
    "بريتيبرينتير_ضبط_افتراضي_إعداد": "prettyprinter.set_default_config",
    "بريتيبرينتير_كبرينت": "prettyprinter.cpprint",
    "بريتيبرينتير_كولور_جيت_هوب_ليغت_ستيل": "prettyprinter.color.GitHubLightStyle",
    "بريتيبرينتير_كولور_ستيليترس_إلى_كولورفول": "prettyprinter.color.styleattrs_to_colorful",
    "بريتيبرينتير_كولور_ضبط_افتراضي_ستيل": "prettyprinter.color.set_default_style",
    "بريتيبرينتير_كولور_كولوريد_ريندير_إلى_تدفق": "prettyprinter.color.colored_render_to_stream",
    "بريتيبرينتير_لياوت_بيست_لياوت": "prettyprinter.layout.best_layout",
    "بريتيبرينتير_لياوت_سمارت_فيتينج_محمول": "prettyprinter.layout.smart_fitting_predicate",
    "بريتيبرينتير_لياوت_فاست_فيتينج_محمول": "prettyprinter.layout.fast_fitting_predicate",
    "بريتيبرينتير_لياوت_لياوت_سمارت": "prettyprinter.layout.layout_smart",
    "بريتيبرينتير_لياوت_لياوت_فاست": "prettyprinter.layout.layout_fast",
    "بريتيبرينتير_وتيلس_تخلل": "prettyprinter.utils.intersperse",
    "بريتيبرينتير_وتيلس_جد": "prettyprinter.utils.find",
    "بريتيبرينتير_وتيلس_جلب_تيرمينال_ويدث": "prettyprinter.utils.get_terminal_width",
    "بريتيبرينتير_وتيلس_خذ": "prettyprinter.utils.take",
    "بريتيبرينتير_وتيلس_رفيند_يدكس": "prettyprinter.utils.rfind_idx",
    "بريتيبرينتير_وتيلس_كومبوس": "prettyprinter.utils.compose",
    "بريتيبرينتير_وتيلس_يدينتيتي": "prettyprinter.utils.identity",
    "بريتيبرينتير_ونسيت_سينتينيل": "prettyprinter.UnsetSentinel",
    "بريتيبرينتير_يكستراس_اترس_بريتي_اترس": "prettyprinter.extras.attrs.pretty_attrs",
    "بريتيبرينتير_يكستراس_اترس_هل_ينستانك_من_اترس_كلاس": "prettyprinter.extras.attrs.is_instance_of_attrs_class",
    "بريتيبرينتير_يكستراس_اترس_ينستال": "prettyprinter.extras.attrs.install",
    "بريتيبرينتير_يكستراس_بيثون_ينستال": "prettyprinter.extras.python.install",
    "بريتيبرينتير_يكستراس_داتاكلاسيس_بريتي_داتاكلاس_ينستانك": "prettyprinter.extras.dataclasses.pretty_dataclass_instance",
    "بريتيبرينتير_يكستراس_داتاكلاسيس_هل_ينستانك_من_داتاكلاس": "prettyprinter.extras.dataclasses.is_instance_of_dataclass",
    "بريتيبرينتير_يكستراس_داتاكلاسيس_ينستال": "prettyprinter.extras.dataclasses.install",
    "بريتيبرينتير_يكستراس_دجانجو_بريتي_أساس_موديل": "prettyprinter.extras.django.pretty_base_model",
    "بريتيبرينتير_يكستراس_دجانجو_بريتي_كويريسيت": "prettyprinter.extras.django.pretty_queryset",
    "بريتيبرينتير_يكستراس_دجانجو_ديك": "prettyprinter.extras.django.dec",
    "بريتيبرينتير_يكستراس_دجانجو_فيلد_رتّب_مفتاح": "prettyprinter.extras.django.field_sort_key",
    "بريتيبرينتير_يكستراس_دجانجو_موديل_فيربوسيتي": "prettyprinter.extras.django.ModelVerbosity",
    "بريتيبرينتير_يكستراس_دجانجو_ينستال": "prettyprinter.extras.django.install",
    "بريتيبرينتير_يكستراس_دجانجو_ينك": "prettyprinter.extras.django.inc",
    "بريتيبرينتير_يكستراس_ريكويستس_بريتي_بريباريد_ريكويست": "prettyprinter.extras.requests.pretty_prepared_request",
    "بريتيبرينتير_يكستراس_ريكويستس_بريتي_ريسبونس": "prettyprinter.extras.requests.pretty_response",
    "بريتيبرينتير_يكستراس_ريكويستس_بريتي_ريكويست": "prettyprinter.extras.requests.pretty_request",
    "بريتيبرينتير_يكستراس_ريكويستس_بريتي_سيسيون": "prettyprinter.extras.requests.pretty_session",
    "بريتيبرينتير_يكستراس_ريكويستس_بريتي_هيديرس": "prettyprinter.extras.requests.pretty_headers",
    "بريتيبرينتير_يكستراس_ريكويستس_ينستال": "prettyprinter.extras.requests.install",
    "بريتيبرينتير_يكستراس_نومبي_بريتي_نداري": "prettyprinter.extras.numpy.pretty_ndarray",
    "بريتيبرينتير_يكستراس_نومبي_ينستال": "prettyprinter.extras.numpy.install",
    "بريتيبرينتير_يكستراس_يبيثون_بيجمينتس_ستيل_فروم_اسم_ور_كلس": "prettyprinter.extras.ipython.pygments_style_from_name_or_cls",
    "بريتيبرينتير_يكستراس_يبيثون_ريبر_بريتي_بريتي_ريبر_بريتي": "prettyprinter.extras.ipython_repr_pretty.pretty_repr_pretty",
    "بريتيبرينتير_يكستراس_يبيثون_ريبر_بريتي_كومبات_ريبريسينتاتيون_برينتير": "prettyprinter.extras.ipython_repr_pretty.CompatRepresentationPrinter",
    "بريتيبرينتير_يكستراس_يبيثون_ريبر_بريتي_كومبات_ريبريسينتاتيون_برينتير_بداية_جمّع": "prettyprinter.extras.ipython_repr_pretty.CompatRepresentationPrinter.begin_group",
    "بريتيبرينتير_يكستراس_يبيثون_ريبر_بريتي_كومبات_ريبريسينتاتيون_برينتير_بريتي": "prettyprinter.extras.ipython_repr_pretty.CompatRepresentationPrinter.pretty",
    "بريتيبرينتير_يكستراس_يبيثون_ريبر_بريتي_كومبات_ريبريسينتاتيون_برينتير_بريكابل": "prettyprinter.extras.ipython_repr_pretty.CompatRepresentationPrinter.breakable",
    "بريتيبرينتير_يكستراس_يبيثون_ريبر_بريتي_كومبات_ريبريسينتاتيون_برينتير_نص": "prettyprinter.extras.ipython_repr_pretty.CompatRepresentationPrinter.text",
    "بريتيبرينتير_يكستراس_يبيثون_ريبر_بريتي_كومبات_ريبريسينتاتيون_برينتير_نهاية_جمّع": "prettyprinter.extras.ipython_repr_pretty.CompatRepresentationPrinter.end_group",
    "بريتيبرينتير_يكستراس_يبيثون_ريبر_بريتي_كومبات_ريبريسينتاتيون_برينتير_يندينت": "prettyprinter.extras.ipython_repr_pretty.CompatRepresentationPrinter.indent",
    "بريتيبرينتير_يكستراس_يبيثون_ريبر_بريتي_نوب_تدفق": "prettyprinter.extras.ipython_repr_pretty.NoopStream",
    "بريتيبرينتير_يكستراس_يبيثون_ريبر_بريتي_نوب_تدفق_اكتب": "prettyprinter.extras.ipython_repr_pretty.NoopStream.write",
    "بريتيبرينتير_يكستراس_يبيثون_ريبر_بريتي_وراب_ريبر_بريتي": "prettyprinter.extras.ipython_repr_pretty.wrap_repr_pretty",
    "بريتيبرينتير_يكستراس_يبيثون_ريبر_بريتي_يمبليمينتس_ريبر_بريتي": "prettyprinter.extras.ipython_repr_pretty.implements_repr_pretty",
    "بريتيبرينتير_يكستراس_يبيثون_ريبر_بريتي_ينستال": "prettyprinter.extras.ipython_repr_pretty.install",
    "بريتيبرينتير_يكستراس_يبيثون_ينستال": "prettyprinter.extras.ipython.install",
    "بريتيبرينتير_ينستال_يكستراس": "prettyprinter.install_extras",
}

PRETTYPRINTER_CONSTS = {
    "بريتيبرينتير_سينتاكس_توكين_NAME_بويلتين": "prettyprinter.syntax.Token.NAME_BUILTIN",
    "بريتيبرينتير_سينتاكس_توكين_NAME_فاريابل": "prettyprinter.syntax.Token.NAME_VARIABLE",
    "بريتيبرينتير_سينتاكس_توكين_NAME_فونكتيون": "prettyprinter.syntax.Token.NAME_FUNCTION",
    "بريتيبرينتير_سينتاكس_توكين_NAME_ينتيتي": "prettyprinter.syntax.Token.NAME_ENTITY",
    "بريتيبرينتير_سينتاكس_توكين_بونكتواتيون": "prettyprinter.syntax.Token.PUNCTUATION",
    "بريتيبرينتير_سينتاكس_توكين_رقم_FLOAT": "prettyprinter.syntax.Token.NUMBER_FLOAT",
    "بريتيبرينتير_سينتاكس_توكين_رقم_INT": "prettyprinter.syntax.Token.NUMBER_INT",
    "بريتيبرينتير_سينتاكس_توكين_رقم_بيناري": "prettyprinter.syntax.Token.NUMBER_BINARY",
    "بريتيبرينتير_سينتاكس_توكين_كومينت_سينجل": "prettyprinter.syntax.Token.COMMENT_SINGLE",
    "بريتيبرينتير_سينتاكس_توكين_كيورد_كونستانت": "prettyprinter.syntax.Token.KEYWORD_CONSTANT",
    "بريتيبرينتير_سينتاكس_توكين_ليتيرال_نص": "prettyprinter.syntax.Token.LITERAL_STRING",
    "بريتيبرينتير_سينتاكس_توكين_نص_AFFIX": "prettyprinter.syntax.Token.STRING_AFFIX",
    "بريتيبرينتير_سينتاكس_توكين_نص_يسكاب": "prettyprinter.syntax.Token.STRING_ESCAPE",
    "بريتيبرينتير_سينتاكس_توكين_وبيراتور": "prettyprinter.syntax.Token.OPERATOR",
    "بريتيبرينتير_لياوت_BREAK_MODE": "prettyprinter.layout.BREAK_MODE",
    "بريتيبرينتير_لياوت_FLAT_MODE": "prettyprinter.layout.FLAT_MODE",
    "بريتيبرينتير_يكستراس_دجانجو_كويريسيت_اوتبوت_SIZE": "prettyprinter.extras.django.QUERYSET_OUTPUT_SIZE",
    "بريتيبرينتير_يكستراس_دجانجو_مولتيلين_ستراتيجي_HANG": "prettyprinter.extras.django.MULTILINE_STRATEGY_HANG",
    "بريتيبرينتير_يكستراس_ريكويستس_MAX_كونتينت_CHARS": "prettyprinter.extras.requests.MAX_CONTENT_CHARS",
}

IMPORT_MODULES = ['prettyprinter', 'prettyprinter.color', 'prettyprinter.doc', 'prettyprinter.doctypes', 'prettyprinter.extras.attrs', 'prettyprinter.extras.dataclasses', 'prettyprinter.extras.django', 'prettyprinter.extras.ipython', 'prettyprinter.extras.ipython_repr_pretty', 'prettyprinter.extras.numpy', 'prettyprinter.extras.python', 'prettyprinter.extras.requests', 'prettyprinter.layout', 'prettyprinter.pretty_stdlib', 'prettyprinter.prettyprinter', 'prettyprinter.render', 'prettyprinter.sdoctypes', 'prettyprinter.syntax', 'prettyprinter.utils']
IMPORT_CHECK = r"(?<![\w.])(?:prettyprinter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PRETTYPRINTER_HELP = [
    "# prettyprinter - مكتبة prettyprinter للغة APL",
]

_PRETTYPRINTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prettyprinter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PRETTYPRINTER_CONSTS:
        return PRETTYPRINTER_CONSTS[word]
    if word in PRETTYPRINTER_FUNCS:
        return PRETTYPRINTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PRETTYPRINTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PRETTYPRINTER_TOKEN.sub(_prettyprinter_replace, text)
