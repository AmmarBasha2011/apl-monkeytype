"""مولّد تلقائياً — مكتبة monkeytype لـ APL.

مكتبة monkeytype للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية monkeytype، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MONKEYTYPE_FUNCS = {
    "مونكيتيب_إعداد_إعداد": "monkeytype.config.Config",
    "مونكيتيب_إعداد_إعداد_أقصى_تيبيد_قاموس_حجم": "monkeytype.config.Config.max_typed_dict_size",
    "مونكيتيب_إعداد_إعداد_تراك_ستور": "monkeytype.config.Config.trace_store",
    "مونكيتيب_إعداد_إعداد_تراك_لوجير": "monkeytype.config.Config.trace_logger",
    "مونكيتيب_إعداد_إعداد_عينة_معدل": "monkeytype.config.Config.sample_rate",
    "مونكيتيب_إعداد_إعداد_كلي_كونتيكست": "monkeytype.config.Config.cli_context",
    "مونكيتيب_إعداد_إعداد_كود_صفّي": "monkeytype.config.Config.code_filter",
    "مونكيتيب_إعداد_إعداد_كويري_حد": "monkeytype.config.Config.query_limit",
    "مونكيتيب_إعداد_إعداد_نوع_ريوريتير": "monkeytype.config.Config.type_rewriter",
    "مونكيتيب_إعداد_افتراضي_إعداد": "monkeytype.config.DefaultConfig",
    "مونكيتيب_إعداد_افتراضي_إعداد_تراك_ستور": "monkeytype.config.DefaultConfig.trace_store",
    "مونكيتيب_إعداد_افتراضي_إعداد_كود_صفّي": "monkeytype.config.DefaultConfig.code_filter",
    "مونكيتيب_إعداد_افتراضي_إعداد_نوع_ريوريتير": "monkeytype.config.DefaultConfig.type_rewriter",
    "مونكيتيب_إعداد_جلب_افتراضي_إعداد": "monkeytype.config.get_default_config",
    "مونكيتيب_تراسينج_استدعاء_تراسير": "monkeytype.tracing.CallTracer",
    "مونكيتيب_تراسينج_استدعاء_تراسير_هاندل_استدعاء": "monkeytype.tracing.CallTracer.handle_call",
    "مونكيتيب_تراسينج_استدعاء_تراسير_هاندل_ريتورن": "monkeytype.tracing.CallTracer.handle_return",
    "مونكيتيب_تراسينج_استدعاء_تراك": "monkeytype.tracing.CallTrace",
    "مونكيتيب_تراسينج_استدعاء_تراك_أضف_يلد_نوع": "monkeytype.tracing.CallTrace.add_yield_type",
    "مونكيتيب_تراسينج_استدعاء_تراك_لوجير": "monkeytype.tracing.CallTraceLogger",
    "مونكيتيب_تراسينج_استدعاء_تراك_لوجير_سجل": "monkeytype.tracing.CallTraceLogger.log",
    "مونكيتيب_تراسينج_استدعاء_تراك_لوجير_فلوش": "monkeytype.tracing.CallTraceLogger.flush",
    "مونكيتيب_تراسينج_تراك_كالس": "monkeytype.tracing.trace_calls",
    "مونكيتيب_تراسينج_جلب_فونك": "monkeytype.tracing.get_func",
    "مونكيتيب_تراسينج_جلب_فونك_ين_مرو": "monkeytype.tracing.get_func_in_mro",
    "مونكيتيب_تراك": "monkeytype.trace",
    "مونكيتيب_تيبينج_احذف_يمبتي_كونتينيرس": "monkeytype.typing.RemoveEmptyContainers",
    "مونكيتيب_تيبينج_احذف_يمبتي_كونتينيرس_ريوريت_اتحاد": "monkeytype.typing.RemoveEmptyContainers.rewrite_Union",
    "مونكيتيب_تيبينج_تشينيد_ريوريتير": "monkeytype.typing.ChainedRewriter",
    "مونكيتيب_تيبينج_تشينيد_ريوريتير_ريوريت": "monkeytype.typing.ChainedRewriter.rewrite",
    "مونكيتيب_تيبينج_جلب_قاموس_نوع": "monkeytype.typing.get_dict_type",
    "مونكيتيب_تيبينج_جلب_نوع": "monkeytype.typing.get_type",
    "مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير": "monkeytype.typing.GenericTypeRewriter",
    "مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_جينيريك_ريوريت": "monkeytype.typing.GenericTypeRewriter.generic_rewrite",
    "مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ريوريت": "monkeytype.typing.GenericTypeRewriter.rewrite",
    "مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ريوريت_اتحاد": "monkeytype.typing.GenericTypeRewriter.rewrite_Union",
    "مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ريوريت_انونيماوس_تيبيد_قاموس": "monkeytype.typing.GenericTypeRewriter.rewrite_anonymous_TypedDict",
    "مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ريوريت_تيبيد_قاموس": "monkeytype.typing.GenericTypeRewriter.rewrite_TypedDict",
    "مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ريوريت_جينيراتور": "monkeytype.typing.GenericTypeRewriter.rewrite_Generator",
    "مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ريوريت_صف": "monkeytype.typing.GenericTypeRewriter.rewrite_Tuple",
    "مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ريوريت_ضبط": "monkeytype.typing.GenericTypeRewriter.rewrite_Set",
    "مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ريوريت_قائمة": "monkeytype.typing.GenericTypeRewriter.rewrite_List",
    "مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ريوريت_قاموس": "monkeytype.typing.GenericTypeRewriter.rewrite_Dict",
    "مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ريوريت_كونتينير_نوع": "monkeytype.typing.GenericTypeRewriter.rewrite_container_type",
    "مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ريوريت_مالفورميد_كونتينير": "monkeytype.typing.GenericTypeRewriter.rewrite_malformed_container",
    "مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ريوريت_نوع_فاريابل": "monkeytype.typing.GenericTypeRewriter.rewrite_type_variable",
    "مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ماك_انونيماوس_تيبيد_قاموس": "monkeytype.typing.GenericTypeRewriter.make_anonymous_typed_dict",
    "مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ماك_بويلتين_تيبيد_قاموس": "monkeytype.typing.GenericTypeRewriter.make_builtin_typed_dict",
    "مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ماك_بويلتين_صف": "monkeytype.typing.GenericTypeRewriter.make_builtin_tuple",
    "مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ماك_كونتينير_نوع": "monkeytype.typing.GenericTypeRewriter.make_container_type",
    "مونكيتيب_تيبينج_ريوريت_إعداد_قاموس": "monkeytype.typing.RewriteConfigDict",
    "مونكيتيب_تيبينج_ريوريت_إعداد_قاموس_ريوريت_اتحاد": "monkeytype.typing.RewriteConfigDict.rewrite_Union",
    "مونكيتيب_تيبينج_ريوريت_انونيماوس_تيبيد_قاموس_إلى_قاموس": "monkeytype.typing.RewriteAnonymousTypedDictToDict",
    "مونكيتيب_تيبينج_ريوريت_انونيماوس_تيبيد_قاموس_إلى_قاموس_ريوريت_انونيماوس_تيبيد_قاموس": "monkeytype.typing.RewriteAnonymousTypedDictToDict.rewrite_anonymous_TypedDict",
    "مونكيتيب_تيبينج_ريوريت_جينيراتور": "monkeytype.typing.RewriteGenerator",
    "مونكيتيب_تيبينج_ريوريت_جينيراتور_ريوريت_جينيراتور": "monkeytype.typing.RewriteGenerator.rewrite_Generator",
    "مونكيتيب_تيبينج_ريوريت_لارج_اتحاد": "monkeytype.typing.RewriteLargeUnion",
    "مونكيتيب_تيبينج_ريوريت_لارج_اتحاد_ريوريت_اتحاد": "monkeytype.typing.RewriteLargeUnion.rewrite_Union",
    "مونكيتيب_تيبينج_شرينك_أنواع": "monkeytype.typing.shrink_types",
    "مونكيتيب_تيبينج_شرينك_تيبيد_قاموس_أنواع": "monkeytype.typing.shrink_typed_dict_types",
    "مونكيتيب_تيبينج_فيلد_انوتاتيونس": "monkeytype.typing.field_annotations",
    "مونكيتيب_تيبينج_ماك_تيبيد_قاموس": "monkeytype.typing.make_typed_dict",
    "مونكيتيب_تيبينج_ماك_جينيراتور": "monkeytype.typing.make_generator",
    "مونكيتيب_تيبينج_ماك_مكرر": "monkeytype.typing.make_iterator",
    "مونكيتيب_تيبينج_نو_وب_ريوريتير": "monkeytype.typing.NoOpRewriter",
    "مونكيتيب_تيبينج_نو_وب_ريوريتير_ريوريت": "monkeytype.typing.NoOpRewriter.rewrite",
    "مونكيتيب_تيبينج_نوع_ريوريتير": "monkeytype.typing.TypeRewriter",
    "مونكيتيب_تيبينج_نوع_ريوريتير_جينيريك_ريوريت": "monkeytype.typing.TypeRewriter.generic_rewrite",
    "مونكيتيب_تيبينج_نوع_ريوريتير_ريوريت_كونتينير_نوع": "monkeytype.typing.TypeRewriter.rewrite_container_type",
    "مونكيتيب_تيبينج_نوع_ريوريتير_ريوريت_مالفورميد_كونتينير": "monkeytype.typing.TypeRewriter.rewrite_malformed_container",
    "مونكيتيب_تيبينج_نوع_ريوريتير_ريوريت_نوع_فاريابل": "monkeytype.typing.TypeRewriter.rewrite_type_variable",
    "مونكيتيب_تيبينج_نوع_ريوريتير_ماك_انونيماوس_تيبيد_قاموس": "monkeytype.typing.TypeRewriter.make_anonymous_typed_dict",
    "مونكيتيب_تيبينج_نوع_ريوريتير_ماك_بويلتين_تيبيد_قاموس": "monkeytype.typing.TypeRewriter.make_builtin_typed_dict",
    "مونكيتيب_تيبينج_نوع_ريوريتير_ماك_بويلتين_صف": "monkeytype.typing.TypeRewriter.make_builtin_tuple",
    "مونكيتيب_تيبينج_نوع_ريوريتير_ماك_كونتينير_نوع": "monkeytype.typing.TypeRewriter.make_container_type",
    "مونكيتيب_تيبينج_هل_انونيماوس_تيبيد_قاموس": "monkeytype.typing.is_anonymous_typed_dict",
    "مونكيتيب_تيبينج_هل_قائمة": "monkeytype.typing.is_list",
    "مونكيتيب_دب_أساس_استدعاء_تراك_ثونك": "monkeytype.db.base.CallTraceThunk",
    "مونكيتيب_دب_أساس_استدعاء_تراك_ثونك_إلى_تراك": "monkeytype.db.base.CallTraceThunk.to_trace",
    "مونكيتيب_دب_أساس_استدعاء_تراك_ستور": "monkeytype.db.base.CallTraceStore",
    "مونكيتيب_دب_أساس_استدعاء_تراك_ستور_أضف": "monkeytype.db.base.CallTraceStore.add",
    "مونكيتيب_دب_أساس_استدعاء_تراك_ستور_صفّي": "monkeytype.db.base.CallTraceStore.filter",
    "مونكيتيب_دب_أساس_استدعاء_تراك_ستور_قائمة_مودوليس": "monkeytype.db.base.CallTraceStore.list_modules",
    "مونكيتيب_دب_أساس_استدعاء_تراك_ستور_لوجير": "monkeytype.db.base.CallTraceStoreLogger",
    "مونكيتيب_دب_أساس_استدعاء_تراك_ستور_لوجير_سجل": "monkeytype.db.base.CallTraceStoreLogger.log",
    "مونكيتيب_دب_أساس_استدعاء_تراك_ستور_لوجير_فلوش": "monkeytype.db.base.CallTraceStoreLogger.flush",
    "مونكيتيب_دب_أساس_استدعاء_تراك_ستور_ماك_ستور": "monkeytype.db.base.CallTraceStore.make_store",
    "مونكيتيب_دب_سقليت_SQ_ليت_ستور": "monkeytype.db.sqlite.SQLiteStore",
    "مونكيتيب_دب_سقليت_SQ_ليت_ستور_أضف": "monkeytype.db.sqlite.SQLiteStore.add",
    "مونكيتيب_دب_سقليت_SQ_ليت_ستور_صفّي": "monkeytype.db.sqlite.SQLiteStore.filter",
    "مونكيتيب_دب_سقليت_SQ_ليت_ستور_قائمة_مودوليس": "monkeytype.db.sqlite.SQLiteStore.list_modules",
    "مونكيتيب_دب_سقليت_SQ_ليت_ستور_ماك_ستور": "monkeytype.db.sqlite.SQLiteStore.make_store",
    "مونكيتيب_دب_سقليت_إنشاء_استدعاء_تراك_تابل": "monkeytype.db.sqlite.create_call_trace_table",
    "مونكيتيب_دب_سقليت_ماك_كويري": "monkeytype.db.sqlite.make_query",
    "مونكيتيب_ستوبس_اتريبوت_ستوب": "monkeytype.stubs.AttributeStub",
    "مونكيتيب_ستوبس_اتريبوت_ستوب_ريندير": "monkeytype.stubs.AttributeStub.render",
    "مونكيتيب_ستوبس_بويلد_مودول_ستوبس": "monkeytype.stubs.build_module_stubs",
    "مونكيتيب_ستوبس_بويلد_مودول_ستوبس_فروم_تراسيس": "monkeytype.stubs.build_module_stubs_from_traces",
    "مونكيتيب_ستوبس_جلب_تيبيد_قاموس_كلاس_اسم": "monkeytype.stubs.get_typed_dict_class_name",
    "مونكيتيب_ستوبس_جلب_وبداتيد_ديفينيتيون": "monkeytype.stubs.get_updated_definition",
    "مونكيتيب_ستوبس_جلب_يمبورتس_فور_انوتاتيون": "monkeytype.stubs.get_imports_for_annotation",
    "مونكيتيب_ستوبس_جلب_يمبورتس_فور_سيجناتور": "monkeytype.stubs.get_imports_for_signature",
    "مونكيتيب_ستوبس_حدّث_سيجناتور_ارجس": "monkeytype.stubs.update_signature_args",
    "مونكيتيب_ستوبس_حدّث_سيجناتور_ريتورن": "monkeytype.stubs.update_signature_return",
    "مونكيتيب_ستوبس_ريبلاك_تيبيد_ديكتس_ويث_ستوبس": "monkeytype.stubs.ReplaceTypedDictsWithStubs",
    "مونكيتيب_ستوبس_ريبلاك_تيبيد_ديكتس_ويث_ستوبس_ريوريت_اند_جلب_ستوبس": "monkeytype.stubs.ReplaceTypedDictsWithStubs.rewrite_and_get_stubs",
    "مونكيتيب_ستوبس_ريبلاك_تيبيد_ديكتس_ويث_ستوبس_ريوريت_انونيماوس_تيبيد_قاموس": "monkeytype.stubs.ReplaceTypedDictsWithStubs.rewrite_anonymous_TypedDict",
    "مونكيتيب_ستوبس_ريندير_انوتاتيون": "monkeytype.stubs.RenderAnnotation",
    "مونكيتيب_ستوبس_ريندير_انوتاتيون_2": "monkeytype.stubs.render_annotation",
    "مونكيتيب_ستوبس_ريندير_انوتاتيون_جينيريك_ريوريت": "monkeytype.stubs.RenderAnnotation.generic_rewrite",
    "مونكيتيب_ستوبس_ريندير_انوتاتيون_ريوريت": "monkeytype.stubs.RenderAnnotation.rewrite",
    "مونكيتيب_ستوبس_ريندير_انوتاتيون_ريوريت_اتحاد": "monkeytype.stubs.RenderAnnotation.rewrite_Union",
    "مونكيتيب_ستوبس_ريندير_انوتاتيون_ريوريت_كونتينير_نوع": "monkeytype.stubs.RenderAnnotation.rewrite_container_type",
    "مونكيتيب_ستوبس_ريندير_انوتاتيون_ريوريت_مالفورميد_كونتينير": "monkeytype.stubs.RenderAnnotation.rewrite_malformed_container",
    "مونكيتيب_ستوبس_ريندير_انوتاتيون_ريوريت_نوع_فاريابل": "monkeytype.stubs.RenderAnnotation.rewrite_type_variable",
    "مونكيتيب_ستوبس_ريندير_انوتاتيون_ماك_انونيماوس_تيبيد_قاموس": "monkeytype.stubs.RenderAnnotation.make_anonymous_typed_dict",
    "مونكيتيب_ستوبس_ريندير_انوتاتيون_ماك_بويلتين_تيبيد_قاموس": "monkeytype.stubs.RenderAnnotation.make_builtin_typed_dict",
    "مونكيتيب_ستوبس_ريندير_انوتاتيون_ماك_بويلتين_صف": "monkeytype.stubs.RenderAnnotation.make_builtin_tuple",
    "مونكيتيب_ستوبس_ريندير_انوتاتيون_ماك_كونتينير_نوع": "monkeytype.stubs.RenderAnnotation.make_container_type",
    "مونكيتيب_ستوبس_ريندير_باراميتير": "monkeytype.stubs.render_parameter",
    "مونكيتيب_ستوبس_ريندير_سيجناتور": "monkeytype.stubs.render_signature",
    "مونكيتيب_ستوبس_ستوب": "monkeytype.stubs.Stub",
    "مونكيتيب_ستوبس_ستوب_ريندير": "monkeytype.stubs.Stub.render",
    "مونكيتيب_ستوبس_ستوب_فهرس_بويلدير": "monkeytype.stubs.StubIndexBuilder",
    "مونكيتيب_ستوبس_ستوب_فهرس_بويلدير_جلب_ستوبس": "monkeytype.stubs.StubIndexBuilder.get_stubs",
    "مونكيتيب_ستوبس_ستوب_فهرس_بويلدير_سجل": "monkeytype.stubs.StubIndexBuilder.log",
    "مونكيتيب_ستوبس_شرينك_تراسيد_أنواع": "monkeytype.stubs.shrink_traced_types",
    "مونكيتيب_ستوبس_فونكتيون_ديفينيتيون": "monkeytype.stubs.FunctionDefinition",
    "مونكيتيب_ستوبس_فونكتيون_ديفينيتيون_فروم_كالابل": "monkeytype.stubs.FunctionDefinition.from_callable",
    "مونكيتيب_ستوبس_فونكتيون_ديفينيتيون_فروم_كالابل_اند_تراسيد_أنواع": "monkeytype.stubs.FunctionDefinition.from_callable_and_traced_types",
    "مونكيتيب_ستوبس_فونكتيون_ستوب": "monkeytype.stubs.FunctionStub",
    "مونكيتيب_ستوبس_فونكتيون_ستوب_ريندير": "monkeytype.stubs.FunctionStub.render",
    "مونكيتيب_ستوبس_فونكتيون_كيند": "monkeytype.stubs.FunctionKind",
    "مونكيتيب_ستوبس_فونكتيون_كيند_فروم_كالابل": "monkeytype.stubs.FunctionKind.from_callable",
    "مونكيتيب_ستوبس_كلاس_ستوب": "monkeytype.stubs.ClassStub",
    "مونكيتيب_ستوبس_كلاس_ستوب_ريندير": "monkeytype.stubs.ClassStub.render",
    "مونكيتيب_ستوبس_مودول_ستوب": "monkeytype.stubs.ModuleStub",
    "مونكيتيب_ستوبس_مودول_ستوب_ريندير": "monkeytype.stubs.ModuleStub.render",
    "مونكيتيب_ستوبس_يكسيستينج_انوتاتيون_ستراتيجي": "monkeytype.stubs.ExistingAnnotationStrategy",
    "مونكيتيب_ستوبس_يمبورت_بلوك_ستوب": "monkeytype.stubs.ImportBlockStub",
    "مونكيتيب_ستوبس_يمبورت_بلوك_ستوب_ريندير": "monkeytype.stubs.ImportBlockStub.render",
    "مونكيتيب_ستوبس_يمبورت_طبّق": "monkeytype.stubs.ImportMap",
    "مونكيتيب_ستوبس_يمبورت_طبّق_ميرج": "monkeytype.stubs.ImportMap.merge",
    "مونكيتيب_كلي_ابلي_ستوب_هاندلير": "monkeytype.cli.apply_stub_handler",
    "مونكيتيب_كلي_ابلي_ستوب_وسينج_ليبكست": "monkeytype.cli.apply_stub_using_libcst",
    "مونكيتيب_كلي_برينت_ستوب_هاندلير": "monkeytype.cli.print_stub_handler",
    "مونكيتيب_كلي_جلب_ديف": "monkeytype.cli.get_diff",
    "مونكيتيب_كلي_جلب_ستوب": "monkeytype.cli.get_stub",
    "مونكيتيب_كلي_جلب_مونكيتيب_إعداد": "monkeytype.cli.get_monkeytype_config",
    "مونكيتيب_كلي_جلب_نيولي_يمبورتيد_عناصر": "monkeytype.cli.get_newly_imported_items",
    "مونكيتيب_كلي_حدّث_ارجس_فروم_إعداد": "monkeytype.cli.update_args_from_config",
    "مونكيتيب_كلي_ديسبلي_عينة_عدد": "monkeytype.cli.display_sample_count",
    "مونكيتيب_كلي_شغّل_هاندلير": "monkeytype.cli.run_handler",
    "مونكيتيب_كلي_قائمة_مودوليس_هاندلير": "monkeytype.cli.list_modules_handler",
    "مونكيتيب_كلي_كومبلين_اباوت_نو_تراسيس": "monkeytype.cli.complain_about_no_traces",
    "مونكيتيب_كلي_مودول_مسار": "monkeytype.cli.module_path",
    "مونكيتيب_كلي_مودول_مسار_ويث_كوالنام": "monkeytype.cli.module_path_with_qualname",
    "مونكيتيب_كلي_مين": "monkeytype.cli.main",
    "مونكيتيب_كلي_هاندلير_خطأ": "monkeytype.cli.HandlerError",
    "مونكيتيب_كلي_ينتري_بوينت_مين": "monkeytype.cli.entry_point_main",
    "مونكيتيب_كومبات_أنواع_يكوال": "monkeytype.compat.types_equal",
    "مونكيتيب_كومبات_اسم_من_جينيريك": "monkeytype.compat.name_of_generic",
    "مونكيتيب_كومبات_ريبر_فوروارد_ريف": "monkeytype.compat.repr_forward_ref",
    "مونكيتيب_كومبات_كوالنام_من_جينيريك": "monkeytype.compat.qualname_of_generic",
    "مونكيتيب_كومبات_ماك_فوروارد_ريف": "monkeytype.compat.make_forward_ref",
    "مونكيتيب_كومبات_هل_أي": "monkeytype.compat.is_any",
    "مونكيتيب_كومبات_هل_اتحاد": "monkeytype.compat.is_union",
    "مونكيتيب_كومبات_هل_تيبيد_قاموس": "monkeytype.compat.is_typed_dict",
    "مونكيتيب_كومبات_هل_جينيريك": "monkeytype.compat.is_generic",
    "مونكيتيب_كومبات_هل_جينيريك_من": "monkeytype.compat.is_generic_of",
    "مونكيتيب_كومبات_هل_فوروارد_ريف": "monkeytype.compat.is_forward_ref",
    "مونكيتيب_نوع_تشيكينج_يمبورتس_ترانسفورمير_احذف_يمبورتس_ترانسفورمير": "monkeytype.type_checking_imports_transformer.RemoveImportsTransformer",
    "مونكيتيب_نوع_تشيكينج_يمبورتس_ترانسفورمير_احذف_يمبورتس_ترانسفورمير_ليف_يمبورت": "monkeytype.type_checking_imports_transformer.RemoveImportsTransformer.leave_Import",
    "مونكيتيب_نوع_تشيكينج_يمبورتس_ترانسفورمير_احذف_يمبورتس_ترانسفورمير_ليف_يمبورت_فروم": "monkeytype.type_checking_imports_transformer.RemoveImportsTransformer.leave_ImportFrom",
    "مونكيتيب_نوع_تشيكينج_يمبورتس_ترانسفورمير_موف_يمبورتس_إلى_نوع_تشيكينج_بلوك_فيسيتور": "monkeytype.type_checking_imports_transformer.MoveImportsToTypeCheckingBlockVisitor",
    "مونكيتيب_نوع_تشيكينج_يمبورتس_ترانسفورمير_موف_يمبورتس_إلى_نوع_تشيكينج_بلوك_فيسيتور_ترانسفورم_مودول_يمبل": "monkeytype.type_checking_imports_transformer.MoveImportsToTypeCheckingBlockVisitor.transform_module_impl",
    "مونكيتيب_نوع_تشيكينج_يمبورتس_ترانسفورمير_موف_يمبورتس_إلى_نوع_تشيكينج_بلوك_فيسيتور_ستور_يمبورتس_ين_كونتيكست": "monkeytype.type_checking_imports_transformer.MoveImportsToTypeCheckingBlockVisitor.store_imports_in_context",
    "مونكيتيب_وتيل_باسكال_كاس": "monkeytype.util.pascal_case",
    "مونكيتيب_وتيل_جلب_اسم_ين_مودول": "monkeytype.util.get_name_in_module",
    "مونكيتيب_وتيل_جلب_فونك_فقنام": "monkeytype.util.get_func_fqname",
    "مونكيتيب_وتيل_جلب_فونك_ين_مودول": "monkeytype.util.get_func_in_module",
    "مونكيتيب_يكسيبتيونس_اسم_لوكوب_خطأ": "monkeytype.exceptions.NameLookupError",
    "مونكيتيب_يكسيبتيونس_مونكي_نوع_خطأ": "monkeytype.exceptions.MonkeyTypeError",
    "مونكيتيب_يكسيبتيونس_ينفاليد_نوع_خطأ": "monkeytype.exceptions.InvalidTypeError",
    "مونكيتيب_ينكودينج_ارج_أنواع_إلى_جسون": "monkeytype.encoding.arg_types_to_json",
    "مونكيتيب_ينكودينج_ارج_أنواع_فروم_جسون": "monkeytype.encoding.arg_types_from_json",
    "مونكيتيب_ينكودينج_استدعاء_تراك_رو": "monkeytype.encoding.CallTraceRow",
    "مونكيتيب_ينكودينج_استدعاء_تراك_رو_إلى_تراك": "monkeytype.encoding.CallTraceRow.to_trace",
    "مونكيتيب_ينكودينج_استدعاء_تراك_رو_فروم_تراك": "monkeytype.encoding.CallTraceRow.from_trace",
    "مونكيتيب_ينكودينج_تيبيد_قاموس_إلى_قاموس": "monkeytype.encoding.typed_dict_to_dict",
    "مونكيتيب_ينكودينج_تيبيد_قاموس_فروم_قاموس": "monkeytype.encoding.typed_dict_from_dict",
    "مونكيتيب_ينكودينج_سيرياليز_تراسيس": "monkeytype.encoding.serialize_traces",
    "مونكيتيب_ينكودينج_ميب_ديكود_نوع": "monkeytype.encoding.maybe_decode_type",
    "مونكيتيب_ينكودينج_ميب_ينكود_نوع": "monkeytype.encoding.maybe_encode_type",
    "مونكيتيب_ينكودينج_نوع_إلى_جسون": "monkeytype.encoding.type_to_json",
    "مونكيتيب_ينكودينج_نوع_إلى_قاموس": "monkeytype.encoding.type_to_dict",
    "مونكيتيب_ينكودينج_نوع_فروم_جسون": "monkeytype.encoding.type_from_json",
    "مونكيتيب_ينكودينج_نوع_فروم_قاموس": "monkeytype.encoding.type_from_dict",
}

MONKEYTYPE_CONSTS = {
    "مونكيتيب_إعداد_افتراضي_إعداد_DB_PATH_VAR": "monkeytype.config.DefaultConfig.DB_PATH_VAR",
    "مونكيتيب_تراسينج_EVENT_CALL": "monkeytype.tracing.EVENT_CALL",
    "مونكيتيب_تراسينج_EVENT_ريتورن": "monkeytype.tracing.EVENT_RETURN",
    "مونكيتيب_تراسينج_YIELD_VALUE_وبكود": "monkeytype.tracing.YIELD_VALUE_OPCODE",
    "مونكيتيب_تراسينج_ريتورن_VALUE_وبكود": "monkeytype.tracing.RETURN_VALUE_OPCODE",
    "مونكيتيب_تيبينج_DUMMY_TYPED_DICT_NAME": "monkeytype.typing.DUMMY_TYPED_DICT_NAME",
    "مونكيتيب_تيبينج_DUMMY_ريكويريد_TYPED_DICT_NAME": "monkeytype.typing.DUMMY_REQUIRED_TYPED_DICT_NAME",
    "مونكيتيب_تيبينج_DUMMY_وبتيونال_TYPED_DICT_NAME": "monkeytype.typing.DUMMY_OPTIONAL_TYPED_DICT_NAME",
    "مونكيتيب_دب_سقليت_افتراضي_TABLE": "monkeytype.db.sqlite.DEFAULT_TABLE",
    "مونكيتيب_كلي_TYPE_تشيكينج": "monkeytype.cli.TYPE_CHECKING",
    "مونكيتيب_نوع_تشيكينج_يمبورتس_ترانسفورمير_موف_يمبورتس_إلى_نوع_تشيكينج_بلوك_فيسيتور_كونتيكست_KEY": "monkeytype.type_checking_imports_transformer.MoveImportsToTypeCheckingBlockVisitor.CONTEXT_KEY",
}

IMPORT_MODULES = ['monkeytype', 'monkeytype.cli', 'monkeytype.compat', 'monkeytype.config', 'monkeytype.db.base', 'monkeytype.db.sqlite', 'monkeytype.encoding', 'monkeytype.exceptions', 'monkeytype.stubs', 'monkeytype.tracing', 'monkeytype.type_checking_imports_transformer', 'monkeytype.typing', 'monkeytype.util']
IMPORT_CHECK = r"(?<![\w.])(?:monkeytype)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MONKEYTYPE_HELP = [
    "# monkeytype - مكتبة monkeytype للغة APL",
]

_MONKEYTYPE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _monkeytype_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MONKEYTYPE_CONSTS:
        return MONKEYTYPE_CONSTS[word]
    if word in MONKEYTYPE_FUNCS:
        return MONKEYTYPE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MONKEYTYPE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MONKEYTYPE_TOKEN.sub(_monkeytype_replace, text)
