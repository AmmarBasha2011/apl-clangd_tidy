Last updated: 2026-12-05

# مكتبة clangd_tidy للغة APL

مكتبة clangd_tidy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `clangd_tidy`.

## التثبيت

```
عمار مكتبة تحميل clangd_tidy
```

أو من داخل مشروعك:

```apl
استورد clangd_tidy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `clangd_tidy`، فلازم تكون متسطبة:

```
pip install clangd-tidy
```

## الكلمات اللي بتضيفها

**61 عنصراً عربياً** (الدوال: 61، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كلانجد_تيدي_ارجس_بارس_ارجس` | `clangd_tidy.args.parse_args` | دالة |
| `كلانجد_تيدي_دياجنوستيك_فورماتير_جيثوب_اكتيون_وركفلو_كوماند_دياجنوستيك_فورماتير` | `clangd_tidy.diagnostic_formatter.GithubActionWorkflowCommandDiagnosticFormatter` | دالة |
| `كلانجد_تيدي_دياجنوستيك_فورماتير_دياجنوستيك_فورماتير` | `clangd_tidy.diagnostic_formatter.DiagnosticFormatter` | دالة |
| `كلانجد_تيدي_دياجنوستيك_فورماتير_دياجنوستيك_فورماتير_فورمات` | `clangd_tidy.diagnostic_formatter.DiagnosticFormatter.format` | دالة |
| `كلانجد_تيدي_دياجنوستيك_فورماتير_فانسي_دياجنوستيك_فورماتير` | `clangd_tidy.diagnostic_formatter.FancyDiagnosticFormatter` | دالة |
| `كلانجد_تيدي_دياجنوستيك_فورماتير_كومباكت_دياجنوستيك_فورماتير` | `clangd_tidy.diagnostic_formatter.CompactDiagnosticFormatter` | دالة |
| `كلانجد_تيدي_سطر_صفّي_سطر_صفّي` | `clangd_tidy.line_filter.LineFilter` | دالة |
| `كلانجد_تيدي_سطر_صفّي_سطر_صفّي_باسيس_سطر_صفّي` | `clangd_tidy.line_filter.LineFilter.passes_line_filter` | دالة |
| `كلانجد_تيدي_سطر_صفّي_سطر_صفّي_ستروكتور_هوك` | `clangd_tidy.line_filter.line_filter_structure_hook` | دالة |
| `كلانجد_تيدي_سطر_صفّي_سطر_صفّي_ونستروكتور_هوك` | `clangd_tidy.line_filter.line_filter_unstructure_hook` | دالة |
| `كلانجد_تيدي_سطر_صفّي_سطر_مدى` | `clangd_tidy.line_filter.LineRange` | دالة |
| `كلانجد_تيدي_سطر_صفّي_سطر_مدى_ينتيرسيكت_ويث` | `clangd_tidy.line_filter.LineRange.intersect_with` | دالة |
| `كلانجد_تيدي_سطر_صفّي_مدى_ستروكتور_هوك` | `clangd_tidy.line_filter.range_structure_hook` | دالة |
| `كلانجد_تيدي_سطر_صفّي_مدى_ونستروكتور_هوك` | `clangd_tidy.line_filter.range_unstructure_hook` | دالة |
| `كلانجد_تيدي_سطر_صفّي_ملف_سطر_صفّي` | `clangd_tidy.line_filter.FileLineFilter` | دالة |
| `كلانجد_تيدي_سطر_صفّي_ملف_سطر_صفّي_مطابقات_مدى` | `clangd_tidy.line_filter.FileLineFilter.matches_range` | دالة |
| `كلانجد_تيدي_سطر_صفّي_ملف_سطر_صفّي_مطابقات_ملف` | `clangd_tidy.line_filter.FileLineFilter.matches_file` | دالة |
| `كلانجد_تيدي_كلانجد_تيدي_ديف_كلي_كلانج_تيدي_ديف` | `clangd_tidy.clangd_tidy_diff_cli.clang_tidy_diff` | دالة |
| `كلانجد_تيدي_لسب_ربك_بروتوكول` | `clangd_tidy.lsp.rpc.Protocol` | دالة |
| `كلانجد_تيدي_لسب_ربك_بروتوكول_بارس_هيدير` | `clangd_tidy.lsp.rpc.Protocol.parse_header` | دالة |
| `كلانجد_تيدي_لسب_ربك_بروتوكول_هيدير` | `clangd_tidy.lsp.rpc.ProtocolHeader` | دالة |
| `كلانجد_تيدي_لسب_ربك_بروتوكول_ينكود` | `clangd_tidy.lsp.rpc.Protocol.encode` | دالة |
| `كلانجد_تيدي_لسب_ربك_ربك_يندبوينت_اسينك` | `clangd_tidy.lsp.rpc.RpcEndpointAsync` | دالة |
| `كلانجد_تيدي_لسب_ربك_ربك_يندبوينت_اسينك_ريكف` | `clangd_tidy.lsp.rpc.RpcEndpointAsync.recv` | دالة |
| `كلانجد_تيدي_لسب_ربك_ربك_يندبوينت_اسينك_سيند` | `clangd_tidy.lsp.rpc.RpcEndpointAsync.send` | دالة |
| `كلانجد_تيدي_لسب_كلانجد_كلانجد_اسينك` | `clangd_tidy.lsp.clangd.ClangdAsync` | دالة |
| `كلانجد_تيدي_لسب_كلانجد_كلانجد_اسينك_بدء` | `clangd_tidy.lsp.clangd.ClangdAsync.start` | دالة |
| `كلانجد_تيدي_لسب_كلانجد_كلانجد_اسينك_ديد_افتح` | `clangd_tidy.lsp.clangd.ClangdAsync.did_open` | دالة |
| `كلانجد_تيدي_لسب_كلانجد_كلانجد_اسينك_ريكف_ريسبونس_ور_نوتيفيكاتيون` | `clangd_tidy.lsp.clangd.ClangdAsync.recv_response_or_notification` | دالة |
| `كلانجد_تيدي_لسب_كلانجد_كلانجد_اسينك_شوتدون` | `clangd_tidy.lsp.clangd.ClangdAsync.shutdown` | دالة |
| `كلانجد_تيدي_لسب_كلانجد_كلانجد_اسينك_فورماتينج` | `clangd_tidy.lsp.clangd.ClangdAsync.formatting` | دالة |
| `كلانجد_تيدي_لسب_كلانجد_كلانجد_اسينك_يكسيت` | `clangd_tidy.lsp.clangd.ClangdAsync.exit` | دالة |
| `كلانجد_تيدي_لسب_كلانجد_كلانجد_اسينك_ينيتياليز` | `clangd_tidy.lsp.clangd.ClangdAsync.initialize` | دالة |
| `كلانجد_تيدي_لسب_كلانجد_كلانجد_اسينك_ينيتياليزيد` | `clangd_tidy.lsp.clangd.ClangdAsync.initialized` | دالة |
| `كلانجد_تيدي_لسب_كلينت_ريكويست_ريسبونس_زوج` | `clangd_tidy.lsp.client.RequestResponsePair` | دالة |
| `كلانجد_تيدي_لسب_كلينت_كلينت_اسينك` | `clangd_tidy.lsp.client.ClientAsync` | دالة |
| `كلانجد_تيدي_لسب_كلينت_كلينت_اسينك_ريكف` | `clangd_tidy.lsp.client.ClientAsync.recv` | دالة |
| `كلانجد_تيدي_لسب_كلينت_كلينت_اسينك_ريكويست` | `clangd_tidy.lsp.client.ClientAsync.request` | دالة |
| `كلانجد_تيدي_لسب_كلينت_كلينت_اسينك_نوتيفي` | `clangd_tidy.lsp.client.ClientAsync.notify` | دالة |
| `كلانجد_تيدي_لسب_ميساجيس_بارامس` | `clangd_tidy.lsp.messages.Params` | دالة |
| `كلانجد_تيدي_لسب_ميساجيس_بوبليش_دياجنوستيكس_بارامس` | `clangd_tidy.lsp.messages.PublishDiagnosticsParams` | دالة |
| `كلانجد_تيدي_لسب_ميساجيس_بوسيتيون` | `clangd_tidy.lsp.messages.Position` | دالة |
| `كلانجد_تيدي_لسب_ميساجيس_دوكومينت_فورماتينج_بارامس` | `clangd_tidy.lsp.messages.DocumentFormattingParams` | دالة |
| `كلانجد_تيدي_لسب_ميساجيس_دياجنوستيك` | `clangd_tidy.lsp.messages.Diagnostic` | دالة |
| `كلانجد_تيدي_لسب_ميساجيس_دياجنوستيك_سيفيريتي` | `clangd_tidy.lsp.messages.DiagnosticSeverity` | دالة |
| `كلانجد_تيدي_لسب_ميساجيس_ديد_افتح_نص_دوكومينت_بارامس` | `clangd_tidy.lsp.messages.DidOpenTextDocumentParams` | دالة |
| `كلانجد_تيدي_لسب_ميساجيس_ريسبونس_خطأ` | `clangd_tidy.lsp.messages.ResponseError` | دالة |
| `كلانجد_تيدي_لسب_ميساجيس_ريسبونس_ميساج` | `clangd_tidy.lsp.messages.ResponseMessage` | دالة |
| `كلانجد_تيدي_لسب_ميساجيس_ريكويست_ميثود` | `clangd_tidy.lsp.messages.RequestMethod` | دالة |
| `كلانجد_تيدي_لسب_ميساجيس_ريكويست_ميساج` | `clangd_tidy.lsp.messages.RequestMessage` | دالة |
| `كلانجد_تيدي_لسب_ميساجيس_كود_ديسكريبتيون` | `clangd_tidy.lsp.messages.CodeDescription` | دالة |
| `كلانجد_تيدي_لسب_ميساجيس_لانجواج_يد` | `clangd_tidy.lsp.messages.LanguageId` | دالة |
| `كلانجد_تيدي_لسب_ميساجيس_لسب_نوتيفيكاتيون_ميساج` | `clangd_tidy.lsp.messages.LspNotificationMessage` | دالة |
| `كلانجد_تيدي_لسب_ميساجيس_مدى` | `clangd_tidy.lsp.messages.Range` | دالة |
| `كلانجد_تيدي_لسب_ميساجيس_ميساج` | `clangd_tidy.lsp.messages.Message` | دالة |
| `كلانجد_تيدي_لسب_ميساجيس_نص_دوكومينت_عنصر` | `clangd_tidy.lsp.messages.TextDocumentItem` | دالة |
| `كلانجد_تيدي_لسب_ميساجيس_نص_دوكومينت_يدينتيفير` | `clangd_tidy.lsp.messages.TextDocumentIdentifier` | دالة |
| `كلانجد_تيدي_لسب_ميساجيس_نوتيفيكاتيون_ميثود` | `clangd_tidy.lsp.messages.NotificationMethod` | دالة |
| `كلانجد_تيدي_لسب_ميساجيس_ورك_دون_بروجريس_بارامس` | `clangd_tidy.lsp.messages.WorkDoneProgressParams` | دالة |
| `كلانجد_تيدي_لسب_ميساجيس_وركسباك_فولدير` | `clangd_tidy.lsp.messages.WorkspaceFolder` | دالة |
| `كلانجد_تيدي_لسب_ميساجيس_ينيتياليز_بارامس` | `clangd_tidy.lsp.messages.InitializeParams` | دالة |
