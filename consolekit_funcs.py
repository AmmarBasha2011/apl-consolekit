"""مولّد تلقائياً — مكتبة consolekit لـ APL.

مكتبة consolekit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية consolekit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONSOLEKIT_FUNCS = {
    "كونسوليكيت_تراسيباكس_تراسيباك_خيار": "consolekit.tracebacks.traceback_option",
    "كونسوليكيت_تراسيباكس_تراسيباك_هاندلير": "consolekit.tracebacks.TracebackHandler",
    "كونسوليكيت_تراسيباكس_تراسيباك_هاندلير_2": "consolekit.tracebacks.traceback_handler",
    "كونسوليكيت_تراسيباكس_تراسيباك_هاندلير_ابورت": "consolekit.tracebacks.TracebackHandler.abort",
    "كونسوليكيت_تراسيباكس_تراسيباك_هاندلير_هاندل": "consolekit.tracebacks.TracebackHandler.handle",
    "كونسوليكيت_تراسيباكس_تراسيباك_هاندلير_هاندل_EOF_خطأ": "consolekit.tracebacks.TracebackHandler.handle_EOFError",
    "كونسوليكيت_تراسيباكس_تراسيباك_هاندلير_هاندل_ابورت": "consolekit.tracebacks.TracebackHandler.handle_Abort",
    "كونسوليكيت_تراسيباكس_تراسيباك_هاندلير_هاندل_سيستيم_يكسيت": "consolekit.tracebacks.TracebackHandler.handle_SystemExit",
    "كونسوليكيت_تراسيباكس_تراسيباك_هاندلير_هاندل_كليك_استثناء": "consolekit.tracebacks.TracebackHandler.handle_ClickException",
    "كونسوليكيت_تراسيباكس_تراسيباك_هاندلير_هاندل_كيبورد_ينتيروبت": "consolekit.tracebacks.TracebackHandler.handle_KeyboardInterrupt",
    "كونسوليكيت_تراسيباكس_تراسيباك_هاندلير_هاندل_ملف_نوت_فاوند_خطأ": "consolekit.tracebacks.TracebackHandler.handle_FileNotFoundError",
    "كونسوليكيت_تراسيباكس_تراسيباك_هاندلير_هاندل_ملف_يكسيستس_خطأ": "consolekit.tracebacks.TracebackHandler.handle_FileExistsError",
    "كونسوليكيت_تراسيباكس_هاندل_تراسيباكس": "consolekit.tracebacks.handle_tracebacks",
    "كونسوليكيت_تيرمينال_كولاورس_امسح_سطر": "consolekit.terminal_colours.clear_line",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_باك": "consolekit.terminal_colours.AnsiBack",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_ستيل": "consolekit.terminal_colours.AnsiStyle",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_فور": "consolekit.terminal_colours.AnsiFore",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_كوديس": "consolekit.terminal_colours.AnsiCodes",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_كورسور": "consolekit.terminal_colours.AnsiCursor",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_كورسور_BACK": "consolekit.terminal_colours.AnsiCursor.BACK",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_كورسور_DOWN": "consolekit.terminal_colours.AnsiCursor.DOWN",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_كورسور_HIDE": "consolekit.terminal_colours.AnsiCursor.HIDE",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_كورسور_POS": "consolekit.terminal_colours.AnsiCursor.POS",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_كورسور_SHOW": "consolekit.terminal_colours.AnsiCursor.SHOW",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_كورسور_UP": "consolekit.terminal_colours.AnsiCursor.UP",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_كورسور_فوروارد": "consolekit.terminal_colours.AnsiCursor.FORWARD",
    "كونسوليكيت_تيرمينال_كولاورس_برينت_256_كولاور_تيستباتيرن": "consolekit.terminal_colours.print_256_colour_testpattern",
    "كونسوليكيت_تيرمينال_كولاورس_ريسولف_كولور_افتراضي": "consolekit.terminal_colours.resolve_color_default",
    "كونسوليكيت_تيرمينال_كولاورس_ستريب_انسي": "consolekit.terminal_colours.strip_ansi",
    "كونسوليكيت_تيرمينال_كولاورس_ضبط_تيتل": "consolekit.terminal_colours.set_title",
    "كونسوليكيت_تيرمينال_كولاورس_كود_إلى_تشارس": "consolekit.terminal_colours.code_to_chars",
    "كونسوليكيت_تيرمينال_كولاورس_كولاور": "consolekit.terminal_colours.Colour",
    "كونسوليكيت_تيرمينال_كولاورس_كولاور_فروم_256_كود": "consolekit.terminal_colours.Colour.from_256_code",
    "كونسوليكيت_تيرمينال_كولاورس_كولاور_فروم_رجب": "consolekit.terminal_colours.Colour.from_rgb",
    "كونسوليكيت_تيرمينال_كولاورس_كولاور_فروم_كود": "consolekit.terminal_colours.Colour.from_code",
    "كونسوليكيت_تيرمينال_كولاورس_كولاور_فروم_هيكس": "consolekit.terminal_colours.Colour.from_hex",
    "كونسوليكيت_خيار": "consolekit.option",
    "كونسوليكيت_خيارات_اوتو_افتراضي_ارجومينت": "consolekit.options.auto_default_argument",
    "كونسوليكيت_خيارات_اوتو_افتراضي_خيار": "consolekit.options.auto_default_option",
    "كونسوليكيت_خيارات_برومبت_خيار": "consolekit.options.PromptOption",
    "كونسوليكيت_خيارات_برومبت_خيار_برومبت_فور_قيمة": "consolekit.options.PromptOption.prompt_for_value",
    "كونسوليكيت_خيارات_تشويك_خيار": "consolekit.options.ChoiceOption",
    "كونسوليكيت_خيارات_تشويك_خيار_برومبت_فور_قيمة": "consolekit.options.ChoiceOption.prompt_for_value",
    "كونسوليكيت_خيارات_ديسكريبيد_ارجومينت": "consolekit.options.DescribedArgument",
    "كونسوليكيت_خيارات_علم_خيار": "consolekit.options.flag_option",
    "كونسوليكيت_خيارات_فورك_خيار": "consolekit.options.force_option",
    "كونسوليكيت_خيارات_فيربوس_خيار": "consolekit.options.verbose_option",
    "كونسوليكيت_خيارات_فيربوس_فيرسيون_عدد_نوع": "consolekit.options.VerboseVersionCountType",
    "كونسوليكيت_خيارات_فيرسيون_خيار": "consolekit.options.version_option",
    "كونسوليكيت_خيارات_كسول_تشويك": "consolekit.options.LazyChoice",
    "كونسوليكيت_خيارات_كولاور_خيار": "consolekit.options.colour_option",
    "كونسوليكيت_خيارات_مولتي_قيمة_خيار": "consolekit.options.MultiValueOption",
    "كونسوليكيت_خيارات_مولتي_قيمة_خيار_أضف_إلى_بارسير": "consolekit.options.MultiValueOption.add_to_parser",
    "كونسوليكيت_خيارات_مولتي_قيمة_خيار_بروسيس_قيمة": "consolekit.options.MultiValueOption.process_value",
    "كونسوليكيت_خيارات_نو_باجير_خيار": "consolekit.options.no_pager_option",
    "كونسوليكيت_فيرسيونس_جلب_فورماتيد_فيرسيونس": "consolekit.versions.get_formatted_versions",
    "كونسوليكيت_فيرسيونس_جلب_فيرسيون_رد_نداء": "consolekit.versions.get_version_callback",
    "كونسوليكيت_فيرسيونس_فيرسيون_رد_نداء_خيار": "consolekit.versions.version_callback_option",
    "كونسوليكيت_كليك_جمّع": "consolekit.click_group",
    "كونسوليكيت_كليك_كوماند": "consolekit.click_command",
    "كونسوليكيت_كوماندس_بارس_هيلب_ارجس": "consolekit.commands.parse_help_args",
    "كونسوليكيت_كوماندس_راو_هيلب_جمّع": "consolekit.commands.RawHelpGroup",
    "كونسوليكيت_كوماندس_راو_هيلب_كوماند": "consolekit.commands.RawHelpCommand",
    "كونسوليكيت_كوماندس_راو_هيلب_ميكسين": "consolekit.commands.RawHelpMixin",
    "كونسوليكيت_كوماندس_راو_هيلب_ميكسين_فورمات_هيلب_نص": "consolekit.commands.RawHelpMixin.format_help_text",
    "كونسوليكيت_كوماندس_سوجيستيون_جمّع": "consolekit.commands.SuggestionGroup",
    "كونسوليكيت_كوماندس_سوجيستيون_جمّع_ريسولف_كوماند": "consolekit.commands.SuggestionGroup.resolve_command",
    "كونسوليكيت_كوماندس_كونتيكست_ينهيريتينج_جمّع": "consolekit.commands.ContextInheritingGroup",
    "كونسوليكيت_كوماندس_كونتيكست_ينهيريتينج_جمّع_جمّع": "consolekit.commands.ContextInheritingGroup.group",
    "كونسوليكيت_كوماندس_كونتيكست_ينهيريتينج_جمّع_كوماند": "consolekit.commands.ContextInheritingGroup.command",
    "كونسوليكيت_كوماندس_ماركدون_هيلب_جمّع": "consolekit.commands.MarkdownHelpGroup",
    "كونسوليكيت_كوماندس_ماركدون_هيلب_جمّع_بارس_ارجس": "consolekit.commands.MarkdownHelpGroup.parse_args",
    "كونسوليكيت_كوماندس_ماركدون_هيلب_كوماند": "consolekit.commands.MarkdownHelpCommand",
    "كونسوليكيت_كوماندس_ماركدون_هيلب_كوماند_بارس_ارجس": "consolekit.commands.MarkdownHelpCommand.parse_args",
    "كونسوليكيت_كوماندس_ماركدون_هيلب_ميكسين": "consolekit.commands.MarkdownHelpMixin",
    "كونسوليكيت_كوماندس_ماركدون_هيلب_ميكسين_فورمات_هيلب_نص": "consolekit.commands.MarkdownHelpMixin.format_help_text",
    "كونسوليكيت_كوماندس_ونديرسكور_كوماند_جمّع": "consolekit.commands.UnderscoreCommandGroup",
    "كونسوليكيت_كوماندس_ونديرسكور_كوماند_جمّع_جلب_كوماند": "consolekit.commands.UnderscoreCommandGroup.get_command",
    "كونسوليكيت_وتيلس_ابورت": "consolekit.utils.abort",
    "كونسوليكيت_وتيلس_تيرمينال_رينديرير": "consolekit.utils.TerminalRenderer",
    "كونسوليكيت_وتيلس_تيرمينال_رينديرير_ريندير": "consolekit.utils.TerminalRenderer.render",
    "كونسوليكيت_وتيلس_تيرمينال_رينديرير_ريندير_باراجراف": "consolekit.utils.TerminalRenderer.render_paragraph",
    "كونسوليكيت_وتيلس_تيرمينال_رينديرير_ريندير_سترونج": "consolekit.utils.TerminalRenderer.render_strong",
    "كونسوليكيت_وتيلس_تيرمينال_رينديرير_ريندير_ستريكيثراوغ": "consolekit.utils.TerminalRenderer.render_strikethrough",
    "كونسوليكيت_وتيلس_تيرمينال_رينديرير_ريندير_سطر_بريك": "consolekit.utils.TerminalRenderer.render_line_break",
    "كونسوليكيت_وتيلس_تيرمينال_رينديرير_ريندير_قائمة": "consolekit.utils.TerminalRenderer.render_list",
    "كونسوليكيت_وتيلس_تيرمينال_رينديرير_ريندير_قائمة_عنصر": "consolekit.utils.TerminalRenderer.render_list_item",
    "كونسوليكيت_وتيلس_تيرمينال_رينديرير_ريندير_يمفاسيس": "consolekit.utils.TerminalRenderer.render_emphasis",
    "كونسوليكيت_وتيلس_تيرمينال_رينديرير_ريندير_ينلين_كود": "consolekit.utils.TerminalRenderer.render_inline_code",
    "كونسوليكيت_وتيلس_جلب_ينف_فارس": "consolekit.utils.get_env_vars",
    "كونسوليكيت_وتيلس_شو_كورسور": "consolekit.utils.show_cursor",
    "كونسوليكيت_وتيلس_كولاوريد_ديف": "consolekit.utils.coloured_diff",
    "كونسوليكيت_وتيلس_لونج_يتشو": "consolekit.utils.long_echo",
    "كونسوليكيت_وتيلس_هل_كوماند": "consolekit.utils.is_command",
    "كونسوليكيت_وتيلس_هيد_كورسور": "consolekit.utils.hide_cursor",
    "كونسوليكيت_وتيلس_هيدين_كورسور": "consolekit.utils.hidden_cursor",
    "كونسوليكيت_وتيلس_وفيرتيب": "consolekit.utils.overtype",
    "كونسوليكيت_وتيلس_يتشو": "consolekit.utils.echo",
    "كونسوليكيت_وتيلس_يمبورت_كوماندس": "consolekit.utils.import_commands",
    "كونسوليكيت_ينبوت_برومبت": "consolekit.input.prompt",
    "كونسوليكيت_ينبوت_تشويك": "consolekit.input.choice",
    "كونسوليكيت_ينبوت_ستدير_ينبوت": "consolekit.input.stderr_input",
    "كونسوليكيت_ينبوت_كونفيرم": "consolekit.input.confirm",
}

CONSOLEKIT_CONSTS = {
    "كونسوليكيت_تراسيباكس_TYPE_تشيكينج": "consolekit.tracebacks.TYPE_CHECKING",
    "كونسوليكيت_تيرمينال_كولاورس_BEL": "consolekit.terminal_colours.BEL",
    "كونسوليكيت_تيرمينال_كولاورس_CSI": "consolekit.terminal_colours.CSI",
    "كونسوليكيت_تيرمينال_كولاورس_OSC": "consolekit.terminal_colours.OSC",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_باك_BLACK": "consolekit.terminal_colours.AnsiBack.BLACK",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_باك_BLUE": "consolekit.terminal_colours.AnsiBack.BLUE",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_باك_CYAN": "consolekit.terminal_colours.AnsiBack.CYAN",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_باك_GREEN": "consolekit.terminal_colours.AnsiBack.GREEN",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_باك_RED": "consolekit.terminal_colours.AnsiBack.RED",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_باك_RESET": "consolekit.terminal_colours.AnsiBack.RESET",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_باك_WHITE": "consolekit.terminal_colours.AnsiBack.WHITE",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_باك_ليغتبلاك_EX": "consolekit.terminal_colours.AnsiBack.LIGHTBLACK_EX",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_باك_ليغتبلوي_EX": "consolekit.terminal_colours.AnsiBack.LIGHTBLUE_EX",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_باك_ليغتجرين_EX": "consolekit.terminal_colours.AnsiBack.LIGHTGREEN_EX",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_باك_ليغتريد_EX": "consolekit.terminal_colours.AnsiBack.LIGHTRED_EX",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_باك_ليغتسيان_EX": "consolekit.terminal_colours.AnsiBack.LIGHTCYAN_EX",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_باك_ليغتماجينتا_EX": "consolekit.terminal_colours.AnsiBack.LIGHTMAGENTA_EX",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_باك_ليغتوهيت_EX": "consolekit.terminal_colours.AnsiBack.LIGHTWHITE_EX",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_باك_ليغتيلو_EX": "consolekit.terminal_colours.AnsiBack.LIGHTYELLOW_EX",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_باك_ماجينتا": "consolekit.terminal_colours.AnsiBack.MAGENTA",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_باك_يلو": "consolekit.terminal_colours.AnsiBack.YELLOW",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_ستيل_DIM": "consolekit.terminal_colours.AnsiStyle.DIM",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_ستيل_RESET_ALL": "consolekit.terminal_colours.AnsiStyle.RESET_ALL",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_ستيل_بريغت": "consolekit.terminal_colours.AnsiStyle.BRIGHT",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_ستيل_نورمال": "consolekit.terminal_colours.AnsiStyle.NORMAL",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_فور_BLACK": "consolekit.terminal_colours.AnsiFore.BLACK",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_فور_BLUE": "consolekit.terminal_colours.AnsiFore.BLUE",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_فور_CYAN": "consolekit.terminal_colours.AnsiFore.CYAN",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_فور_GREEN": "consolekit.terminal_colours.AnsiFore.GREEN",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_فور_RED": "consolekit.terminal_colours.AnsiFore.RED",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_فور_RESET": "consolekit.terminal_colours.AnsiFore.RESET",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_فور_WHITE": "consolekit.terminal_colours.AnsiFore.WHITE",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_فور_ليغتبلاك_EX": "consolekit.terminal_colours.AnsiFore.LIGHTBLACK_EX",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_فور_ليغتبلوي_EX": "consolekit.terminal_colours.AnsiFore.LIGHTBLUE_EX",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_فور_ليغتجرين_EX": "consolekit.terminal_colours.AnsiFore.LIGHTGREEN_EX",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_فور_ليغتريد_EX": "consolekit.terminal_colours.AnsiFore.LIGHTRED_EX",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_فور_ليغتسيان_EX": "consolekit.terminal_colours.AnsiFore.LIGHTCYAN_EX",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_فور_ليغتماجينتا_EX": "consolekit.terminal_colours.AnsiFore.LIGHTMAGENTA_EX",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_فور_ليغتوهيت_EX": "consolekit.terminal_colours.AnsiFore.LIGHTWHITE_EX",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_فور_ليغتيلو_EX": "consolekit.terminal_colours.AnsiFore.LIGHTYELLOW_EX",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_فور_ماجينتا": "consolekit.terminal_colours.AnsiFore.MAGENTA",
    "كونسوليكيت_تيرمينال_كولاورس_انسي_فور_يلو": "consolekit.terminal_colours.AnsiFore.YELLOW",
    "كونسوليكيت_فيرسيونس_LF": "consolekit.versions.LF",
    "كونسوليكيت_كوماندس_TYPE_تشيكينج": "consolekit.commands.TYPE_CHECKING",
}

IMPORT_MODULES = ['consolekit', 'consolekit.commands', 'consolekit.input', 'consolekit.options', 'consolekit.terminal_colours', 'consolekit.tracebacks', 'consolekit.utils', 'consolekit.versions']
IMPORT_CHECK = r"(?<![\w.])(?:consolekit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONSOLEKIT_HELP = [
    "# consolekit - مكتبة consolekit للغة APL",
]

_CONSOLEKIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _consolekit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONSOLEKIT_CONSTS:
        return CONSOLEKIT_CONSTS[word]
    if word in CONSOLEKIT_FUNCS:
        return CONSOLEKIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONSOLEKIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONSOLEKIT_TOKEN.sub(_consolekit_replace, text)
