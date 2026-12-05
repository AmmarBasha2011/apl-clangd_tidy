"""مولّد تلقائياً — مكتبة clangd_tidy لـ APL.

مكتبة clangd_tidy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية clangd_tidy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLANGD_TIDY_FUNCS = {
    "كلانجد_تيدي_ارجس_بارس_ارجس": "clangd_tidy.args.parse_args",
    "كلانجد_تيدي_دياجنوستيك_فورماتير_جيثوب_اكتيون_وركفلو_كوماند_دياجنوستيك_فورماتير": "clangd_tidy.diagnostic_formatter.GithubActionWorkflowCommandDiagnosticFormatter",
    "كلانجد_تيدي_دياجنوستيك_فورماتير_دياجنوستيك_فورماتير": "clangd_tidy.diagnostic_formatter.DiagnosticFormatter",
    "كلانجد_تيدي_دياجنوستيك_فورماتير_دياجنوستيك_فورماتير_فورمات": "clangd_tidy.diagnostic_formatter.DiagnosticFormatter.format",
    "كلانجد_تيدي_دياجنوستيك_فورماتير_فانسي_دياجنوستيك_فورماتير": "clangd_tidy.diagnostic_formatter.FancyDiagnosticFormatter",
    "كلانجد_تيدي_دياجنوستيك_فورماتير_كومباكت_دياجنوستيك_فورماتير": "clangd_tidy.diagnostic_formatter.CompactDiagnosticFormatter",
    "كلانجد_تيدي_سطر_صفّي_سطر_صفّي": "clangd_tidy.line_filter.LineFilter",
    "كلانجد_تيدي_سطر_صفّي_سطر_صفّي_باسيس_سطر_صفّي": "clangd_tidy.line_filter.LineFilter.passes_line_filter",
    "كلانجد_تيدي_سطر_صفّي_سطر_صفّي_ستروكتور_هوك": "clangd_tidy.line_filter.line_filter_structure_hook",
    "كلانجد_تيدي_سطر_صفّي_سطر_صفّي_ونستروكتور_هوك": "clangd_tidy.line_filter.line_filter_unstructure_hook",
    "كلانجد_تيدي_سطر_صفّي_سطر_مدى": "clangd_tidy.line_filter.LineRange",
    "كلانجد_تيدي_سطر_صفّي_سطر_مدى_ينتيرسيكت_ويث": "clangd_tidy.line_filter.LineRange.intersect_with",
    "كلانجد_تيدي_سطر_صفّي_مدى_ستروكتور_هوك": "clangd_tidy.line_filter.range_structure_hook",
    "كلانجد_تيدي_سطر_صفّي_مدى_ونستروكتور_هوك": "clangd_tidy.line_filter.range_unstructure_hook",
    "كلانجد_تيدي_سطر_صفّي_ملف_سطر_صفّي": "clangd_tidy.line_filter.FileLineFilter",
    "كلانجد_تيدي_سطر_صفّي_ملف_سطر_صفّي_مطابقات_مدى": "clangd_tidy.line_filter.FileLineFilter.matches_range",
    "كلانجد_تيدي_سطر_صفّي_ملف_سطر_صفّي_مطابقات_ملف": "clangd_tidy.line_filter.FileLineFilter.matches_file",
    "كلانجد_تيدي_كلانجد_تيدي_ديف_كلي_كلانج_تيدي_ديف": "clangd_tidy.clangd_tidy_diff_cli.clang_tidy_diff",
    "كلانجد_تيدي_لسب_ربك_بروتوكول": "clangd_tidy.lsp.rpc.Protocol",
    "كلانجد_تيدي_لسب_ربك_بروتوكول_بارس_هيدير": "clangd_tidy.lsp.rpc.Protocol.parse_header",
    "كلانجد_تيدي_لسب_ربك_بروتوكول_هيدير": "clangd_tidy.lsp.rpc.ProtocolHeader",
    "كلانجد_تيدي_لسب_ربك_بروتوكول_ينكود": "clangd_tidy.lsp.rpc.Protocol.encode",
    "كلانجد_تيدي_لسب_ربك_ربك_يندبوينت_اسينك": "clangd_tidy.lsp.rpc.RpcEndpointAsync",
    "كلانجد_تيدي_لسب_ربك_ربك_يندبوينت_اسينك_ريكف": "clangd_tidy.lsp.rpc.RpcEndpointAsync.recv",
    "كلانجد_تيدي_لسب_ربك_ربك_يندبوينت_اسينك_سيند": "clangd_tidy.lsp.rpc.RpcEndpointAsync.send",
    "كلانجد_تيدي_لسب_كلانجد_كلانجد_اسينك": "clangd_tidy.lsp.clangd.ClangdAsync",
    "كلانجد_تيدي_لسب_كلانجد_كلانجد_اسينك_بدء": "clangd_tidy.lsp.clangd.ClangdAsync.start",
    "كلانجد_تيدي_لسب_كلانجد_كلانجد_اسينك_ديد_افتح": "clangd_tidy.lsp.clangd.ClangdAsync.did_open",
    "كلانجد_تيدي_لسب_كلانجد_كلانجد_اسينك_ريكف_ريسبونس_ور_نوتيفيكاتيون": "clangd_tidy.lsp.clangd.ClangdAsync.recv_response_or_notification",
    "كلانجد_تيدي_لسب_كلانجد_كلانجد_اسينك_شوتدون": "clangd_tidy.lsp.clangd.ClangdAsync.shutdown",
    "كلانجد_تيدي_لسب_كلانجد_كلانجد_اسينك_فورماتينج": "clangd_tidy.lsp.clangd.ClangdAsync.formatting",
    "كلانجد_تيدي_لسب_كلانجد_كلانجد_اسينك_يكسيت": "clangd_tidy.lsp.clangd.ClangdAsync.exit",
    "كلانجد_تيدي_لسب_كلانجد_كلانجد_اسينك_ينيتياليز": "clangd_tidy.lsp.clangd.ClangdAsync.initialize",
    "كلانجد_تيدي_لسب_كلانجد_كلانجد_اسينك_ينيتياليزيد": "clangd_tidy.lsp.clangd.ClangdAsync.initialized",
    "كلانجد_تيدي_لسب_كلينت_ريكويست_ريسبونس_زوج": "clangd_tidy.lsp.client.RequestResponsePair",
    "كلانجد_تيدي_لسب_كلينت_كلينت_اسينك": "clangd_tidy.lsp.client.ClientAsync",
    "كلانجد_تيدي_لسب_كلينت_كلينت_اسينك_ريكف": "clangd_tidy.lsp.client.ClientAsync.recv",
    "كلانجد_تيدي_لسب_كلينت_كلينت_اسينك_ريكويست": "clangd_tidy.lsp.client.ClientAsync.request",
    "كلانجد_تيدي_لسب_كلينت_كلينت_اسينك_نوتيفي": "clangd_tidy.lsp.client.ClientAsync.notify",
    "كلانجد_تيدي_لسب_ميساجيس_بارامس": "clangd_tidy.lsp.messages.Params",
    "كلانجد_تيدي_لسب_ميساجيس_بوبليش_دياجنوستيكس_بارامس": "clangd_tidy.lsp.messages.PublishDiagnosticsParams",
    "كلانجد_تيدي_لسب_ميساجيس_بوسيتيون": "clangd_tidy.lsp.messages.Position",
    "كلانجد_تيدي_لسب_ميساجيس_دوكومينت_فورماتينج_بارامس": "clangd_tidy.lsp.messages.DocumentFormattingParams",
    "كلانجد_تيدي_لسب_ميساجيس_دياجنوستيك": "clangd_tidy.lsp.messages.Diagnostic",
    "كلانجد_تيدي_لسب_ميساجيس_دياجنوستيك_سيفيريتي": "clangd_tidy.lsp.messages.DiagnosticSeverity",
    "كلانجد_تيدي_لسب_ميساجيس_ديد_افتح_نص_دوكومينت_بارامس": "clangd_tidy.lsp.messages.DidOpenTextDocumentParams",
    "كلانجد_تيدي_لسب_ميساجيس_ريسبونس_خطأ": "clangd_tidy.lsp.messages.ResponseError",
    "كلانجد_تيدي_لسب_ميساجيس_ريسبونس_ميساج": "clangd_tidy.lsp.messages.ResponseMessage",
    "كلانجد_تيدي_لسب_ميساجيس_ريكويست_ميثود": "clangd_tidy.lsp.messages.RequestMethod",
    "كلانجد_تيدي_لسب_ميساجيس_ريكويست_ميساج": "clangd_tidy.lsp.messages.RequestMessage",
    "كلانجد_تيدي_لسب_ميساجيس_كود_ديسكريبتيون": "clangd_tidy.lsp.messages.CodeDescription",
    "كلانجد_تيدي_لسب_ميساجيس_لانجواج_يد": "clangd_tidy.lsp.messages.LanguageId",
    "كلانجد_تيدي_لسب_ميساجيس_لسب_نوتيفيكاتيون_ميساج": "clangd_tidy.lsp.messages.LspNotificationMessage",
    "كلانجد_تيدي_لسب_ميساجيس_مدى": "clangd_tidy.lsp.messages.Range",
    "كلانجد_تيدي_لسب_ميساجيس_ميساج": "clangd_tidy.lsp.messages.Message",
    "كلانجد_تيدي_لسب_ميساجيس_نص_دوكومينت_عنصر": "clangd_tidy.lsp.messages.TextDocumentItem",
    "كلانجد_تيدي_لسب_ميساجيس_نص_دوكومينت_يدينتيفير": "clangd_tidy.lsp.messages.TextDocumentIdentifier",
    "كلانجد_تيدي_لسب_ميساجيس_نوتيفيكاتيون_ميثود": "clangd_tidy.lsp.messages.NotificationMethod",
    "كلانجد_تيدي_لسب_ميساجيس_ورك_دون_بروجريس_بارامس": "clangd_tidy.lsp.messages.WorkDoneProgressParams",
    "كلانجد_تيدي_لسب_ميساجيس_وركسباك_فولدير": "clangd_tidy.lsp.messages.WorkspaceFolder",
    "كلانجد_تيدي_لسب_ميساجيس_ينيتياليز_بارامس": "clangd_tidy.lsp.messages.InitializeParams",
}

CLANGD_TIDY_CONSTS = {
}

IMPORT_MODULES = ['clangd_tidy', 'clangd_tidy.args', 'clangd_tidy.clangd_tidy_diff_cli', 'clangd_tidy.diagnostic_formatter', 'clangd_tidy.line_filter', 'clangd_tidy.lsp.clangd', 'clangd_tidy.lsp.client', 'clangd_tidy.lsp.messages', 'clangd_tidy.lsp.rpc', 'clangd_tidy.main_cli']
IMPORT_CHECK = r"(?<![\w.])(?:clangd_tidy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLANGD_TIDY_HELP = [
    "# clangd_tidy - مكتبة clangd_tidy للغة APL",
]

_CLANGD_TIDY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _clangd_tidy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLANGD_TIDY_CONSTS:
        return CLANGD_TIDY_CONSTS[word]
    if word in CLANGD_TIDY_FUNCS:
        return CLANGD_TIDY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLANGD_TIDY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLANGD_TIDY_TOKEN.sub(_clangd_tidy_replace, text)
