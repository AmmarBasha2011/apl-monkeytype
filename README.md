Last updated: 2026-12-06

# مكتبة monkeytype للغة APL

مكتبة monkeytype للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `monkeytype`.

## التثبيت

```
عمار مكتبة تحميل monkeytype
```

أو من داخل مشروعك:

```apl
استورد monkeytype
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `monkeytype`، فلازم تكون متسطبة:

```
pip install MonkeyType
```

## الكلمات اللي بتضيفها

**209 عنصراً عربياً** (الدوال: 198، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مونكيتيب_إعداد_إعداد` | `monkeytype.config.Config` | دالة |
| `مونكيتيب_إعداد_إعداد_أقصى_تيبيد_قاموس_حجم` | `monkeytype.config.Config.max_typed_dict_size` | دالة |
| `مونكيتيب_إعداد_إعداد_تراك_ستور` | `monkeytype.config.Config.trace_store` | دالة |
| `مونكيتيب_إعداد_إعداد_تراك_لوجير` | `monkeytype.config.Config.trace_logger` | دالة |
| `مونكيتيب_إعداد_إعداد_عينة_معدل` | `monkeytype.config.Config.sample_rate` | دالة |
| `مونكيتيب_إعداد_إعداد_كلي_كونتيكست` | `monkeytype.config.Config.cli_context` | دالة |
| `مونكيتيب_إعداد_إعداد_كود_صفّي` | `monkeytype.config.Config.code_filter` | دالة |
| `مونكيتيب_إعداد_إعداد_كويري_حد` | `monkeytype.config.Config.query_limit` | دالة |
| `مونكيتيب_إعداد_إعداد_نوع_ريوريتير` | `monkeytype.config.Config.type_rewriter` | دالة |
| `مونكيتيب_إعداد_افتراضي_إعداد` | `monkeytype.config.DefaultConfig` | دالة |
| `مونكيتيب_إعداد_افتراضي_إعداد_تراك_ستور` | `monkeytype.config.DefaultConfig.trace_store` | دالة |
| `مونكيتيب_إعداد_افتراضي_إعداد_كود_صفّي` | `monkeytype.config.DefaultConfig.code_filter` | دالة |
| `مونكيتيب_إعداد_افتراضي_إعداد_نوع_ريوريتير` | `monkeytype.config.DefaultConfig.type_rewriter` | دالة |
| `مونكيتيب_إعداد_جلب_افتراضي_إعداد` | `monkeytype.config.get_default_config` | دالة |
| `مونكيتيب_تراسينج_استدعاء_تراسير` | `monkeytype.tracing.CallTracer` | دالة |
| `مونكيتيب_تراسينج_استدعاء_تراسير_هاندل_استدعاء` | `monkeytype.tracing.CallTracer.handle_call` | دالة |
| `مونكيتيب_تراسينج_استدعاء_تراسير_هاندل_ريتورن` | `monkeytype.tracing.CallTracer.handle_return` | دالة |
| `مونكيتيب_تراسينج_استدعاء_تراك` | `monkeytype.tracing.CallTrace` | دالة |
| `مونكيتيب_تراسينج_استدعاء_تراك_أضف_يلد_نوع` | `monkeytype.tracing.CallTrace.add_yield_type` | دالة |
| `مونكيتيب_تراسينج_استدعاء_تراك_لوجير` | `monkeytype.tracing.CallTraceLogger` | دالة |
| `مونكيتيب_تراسينج_استدعاء_تراك_لوجير_سجل` | `monkeytype.tracing.CallTraceLogger.log` | دالة |
| `مونكيتيب_تراسينج_استدعاء_تراك_لوجير_فلوش` | `monkeytype.tracing.CallTraceLogger.flush` | دالة |
| `مونكيتيب_تراسينج_تراك_كالس` | `monkeytype.tracing.trace_calls` | دالة |
| `مونكيتيب_تراسينج_جلب_فونك` | `monkeytype.tracing.get_func` | دالة |
| `مونكيتيب_تراسينج_جلب_فونك_ين_مرو` | `monkeytype.tracing.get_func_in_mro` | دالة |
| `مونكيتيب_تراك` | `monkeytype.trace` | دالة |
| `مونكيتيب_تيبينج_احذف_يمبتي_كونتينيرس` | `monkeytype.typing.RemoveEmptyContainers` | دالة |
| `مونكيتيب_تيبينج_احذف_يمبتي_كونتينيرس_ريوريت_اتحاد` | `monkeytype.typing.RemoveEmptyContainers.rewrite_Union` | دالة |
| `مونكيتيب_تيبينج_تشينيد_ريوريتير` | `monkeytype.typing.ChainedRewriter` | دالة |
| `مونكيتيب_تيبينج_تشينيد_ريوريتير_ريوريت` | `monkeytype.typing.ChainedRewriter.rewrite` | دالة |
| `مونكيتيب_تيبينج_جلب_قاموس_نوع` | `monkeytype.typing.get_dict_type` | دالة |
| `مونكيتيب_تيبينج_جلب_نوع` | `monkeytype.typing.get_type` | دالة |
| `مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير` | `monkeytype.typing.GenericTypeRewriter` | دالة |
| `مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_جينيريك_ريوريت` | `monkeytype.typing.GenericTypeRewriter.generic_rewrite` | دالة |
| `مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ريوريت` | `monkeytype.typing.GenericTypeRewriter.rewrite` | دالة |
| `مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ريوريت_اتحاد` | `monkeytype.typing.GenericTypeRewriter.rewrite_Union` | دالة |
| `مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ريوريت_انونيماوس_تيبيد_قاموس` | `monkeytype.typing.GenericTypeRewriter.rewrite_anonymous_TypedDict` | دالة |
| `مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ريوريت_تيبيد_قاموس` | `monkeytype.typing.GenericTypeRewriter.rewrite_TypedDict` | دالة |
| `مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ريوريت_جينيراتور` | `monkeytype.typing.GenericTypeRewriter.rewrite_Generator` | دالة |
| `مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ريوريت_صف` | `monkeytype.typing.GenericTypeRewriter.rewrite_Tuple` | دالة |
| `مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ريوريت_ضبط` | `monkeytype.typing.GenericTypeRewriter.rewrite_Set` | دالة |
| `مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ريوريت_قائمة` | `monkeytype.typing.GenericTypeRewriter.rewrite_List` | دالة |
| `مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ريوريت_قاموس` | `monkeytype.typing.GenericTypeRewriter.rewrite_Dict` | دالة |
| `مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ريوريت_كونتينير_نوع` | `monkeytype.typing.GenericTypeRewriter.rewrite_container_type` | دالة |
| `مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ريوريت_مالفورميد_كونتينير` | `monkeytype.typing.GenericTypeRewriter.rewrite_malformed_container` | دالة |
| `مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ريوريت_نوع_فاريابل` | `monkeytype.typing.GenericTypeRewriter.rewrite_type_variable` | دالة |
| `مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ماك_انونيماوس_تيبيد_قاموس` | `monkeytype.typing.GenericTypeRewriter.make_anonymous_typed_dict` | دالة |
| `مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ماك_بويلتين_تيبيد_قاموس` | `monkeytype.typing.GenericTypeRewriter.make_builtin_typed_dict` | دالة |
| `مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ماك_بويلتين_صف` | `monkeytype.typing.GenericTypeRewriter.make_builtin_tuple` | دالة |
| `مونكيتيب_تيبينج_جينيريك_نوع_ريوريتير_ماك_كونتينير_نوع` | `monkeytype.typing.GenericTypeRewriter.make_container_type` | دالة |
| `مونكيتيب_تيبينج_ريوريت_إعداد_قاموس` | `monkeytype.typing.RewriteConfigDict` | دالة |
| `مونكيتيب_تيبينج_ريوريت_إعداد_قاموس_ريوريت_اتحاد` | `monkeytype.typing.RewriteConfigDict.rewrite_Union` | دالة |
| `مونكيتيب_تيبينج_ريوريت_انونيماوس_تيبيد_قاموس_إلى_قاموس` | `monkeytype.typing.RewriteAnonymousTypedDictToDict` | دالة |
| `مونكيتيب_تيبينج_ريوريت_انونيماوس_تيبيد_قاموس_إلى_قاموس_ريوريت_انونيماوس_تيبيد_قاموس` | `monkeytype.typing.RewriteAnonymousTypedDictToDict.rewrite_anonymous_TypedDict` | دالة |
| `مونكيتيب_تيبينج_ريوريت_جينيراتور` | `monkeytype.typing.RewriteGenerator` | دالة |
| `مونكيتيب_تيبينج_ريوريت_جينيراتور_ريوريت_جينيراتور` | `monkeytype.typing.RewriteGenerator.rewrite_Generator` | دالة |
| `مونكيتيب_تيبينج_ريوريت_لارج_اتحاد` | `monkeytype.typing.RewriteLargeUnion` | دالة |
| `مونكيتيب_تيبينج_ريوريت_لارج_اتحاد_ريوريت_اتحاد` | `monkeytype.typing.RewriteLargeUnion.rewrite_Union` | دالة |
| `مونكيتيب_تيبينج_شرينك_أنواع` | `monkeytype.typing.shrink_types` | دالة |
| `مونكيتيب_تيبينج_شرينك_تيبيد_قاموس_أنواع` | `monkeytype.typing.shrink_typed_dict_types` | دالة |
| `مونكيتيب_تيبينج_فيلد_انوتاتيونس` | `monkeytype.typing.field_annotations` | دالة |
| `مونكيتيب_تيبينج_ماك_تيبيد_قاموس` | `monkeytype.typing.make_typed_dict` | دالة |
| `مونكيتيب_تيبينج_ماك_جينيراتور` | `monkeytype.typing.make_generator` | دالة |
| `مونكيتيب_تيبينج_ماك_مكرر` | `monkeytype.typing.make_iterator` | دالة |
| `مونكيتيب_تيبينج_نو_وب_ريوريتير` | `monkeytype.typing.NoOpRewriter` | دالة |
| `مونكيتيب_تيبينج_نو_وب_ريوريتير_ريوريت` | `monkeytype.typing.NoOpRewriter.rewrite` | دالة |
| `مونكيتيب_تيبينج_نوع_ريوريتير` | `monkeytype.typing.TypeRewriter` | دالة |
| `مونكيتيب_تيبينج_نوع_ريوريتير_جينيريك_ريوريت` | `monkeytype.typing.TypeRewriter.generic_rewrite` | دالة |
| `مونكيتيب_تيبينج_نوع_ريوريتير_ريوريت_كونتينير_نوع` | `monkeytype.typing.TypeRewriter.rewrite_container_type` | دالة |
| `مونكيتيب_تيبينج_نوع_ريوريتير_ريوريت_مالفورميد_كونتينير` | `monkeytype.typing.TypeRewriter.rewrite_malformed_container` | دالة |
| `مونكيتيب_تيبينج_نوع_ريوريتير_ريوريت_نوع_فاريابل` | `monkeytype.typing.TypeRewriter.rewrite_type_variable` | دالة |
| `مونكيتيب_تيبينج_نوع_ريوريتير_ماك_انونيماوس_تيبيد_قاموس` | `monkeytype.typing.TypeRewriter.make_anonymous_typed_dict` | دالة |
| `مونكيتيب_تيبينج_نوع_ريوريتير_ماك_بويلتين_تيبيد_قاموس` | `monkeytype.typing.TypeRewriter.make_builtin_typed_dict` | دالة |
| `مونكيتيب_تيبينج_نوع_ريوريتير_ماك_بويلتين_صف` | `monkeytype.typing.TypeRewriter.make_builtin_tuple` | دالة |
| `مونكيتيب_تيبينج_نوع_ريوريتير_ماك_كونتينير_نوع` | `monkeytype.typing.TypeRewriter.make_container_type` | دالة |
| `مونكيتيب_تيبينج_هل_انونيماوس_تيبيد_قاموس` | `monkeytype.typing.is_anonymous_typed_dict` | دالة |
| `مونكيتيب_تيبينج_هل_قائمة` | `monkeytype.typing.is_list` | دالة |
| `مونكيتيب_دب_أساس_استدعاء_تراك_ثونك` | `monkeytype.db.base.CallTraceThunk` | دالة |
| `مونكيتيب_دب_أساس_استدعاء_تراك_ثونك_إلى_تراك` | `monkeytype.db.base.CallTraceThunk.to_trace` | دالة |
| `مونكيتيب_دب_أساس_استدعاء_تراك_ستور` | `monkeytype.db.base.CallTraceStore` | دالة |
| `مونكيتيب_دب_أساس_استدعاء_تراك_ستور_أضف` | `monkeytype.db.base.CallTraceStore.add` | دالة |
| `مونكيتيب_دب_أساس_استدعاء_تراك_ستور_صفّي` | `monkeytype.db.base.CallTraceStore.filter` | دالة |
| `مونكيتيب_دب_أساس_استدعاء_تراك_ستور_قائمة_مودوليس` | `monkeytype.db.base.CallTraceStore.list_modules` | دالة |
| `مونكيتيب_دب_أساس_استدعاء_تراك_ستور_لوجير` | `monkeytype.db.base.CallTraceStoreLogger` | دالة |
| `مونكيتيب_دب_أساس_استدعاء_تراك_ستور_لوجير_سجل` | `monkeytype.db.base.CallTraceStoreLogger.log` | دالة |
| `مونكيتيب_دب_أساس_استدعاء_تراك_ستور_لوجير_فلوش` | `monkeytype.db.base.CallTraceStoreLogger.flush` | دالة |
| `مونكيتيب_دب_أساس_استدعاء_تراك_ستور_ماك_ستور` | `monkeytype.db.base.CallTraceStore.make_store` | دالة |
| `مونكيتيب_دب_سقليت_SQ_ليت_ستور` | `monkeytype.db.sqlite.SQLiteStore` | دالة |
| `مونكيتيب_دب_سقليت_SQ_ليت_ستور_أضف` | `monkeytype.db.sqlite.SQLiteStore.add` | دالة |
| `مونكيتيب_دب_سقليت_SQ_ليت_ستور_صفّي` | `monkeytype.db.sqlite.SQLiteStore.filter` | دالة |
| `مونكيتيب_دب_سقليت_SQ_ليت_ستور_قائمة_مودوليس` | `monkeytype.db.sqlite.SQLiteStore.list_modules` | دالة |
| `مونكيتيب_دب_سقليت_SQ_ليت_ستور_ماك_ستور` | `monkeytype.db.sqlite.SQLiteStore.make_store` | دالة |
| `مونكيتيب_دب_سقليت_إنشاء_استدعاء_تراك_تابل` | `monkeytype.db.sqlite.create_call_trace_table` | دالة |
| `مونكيتيب_دب_سقليت_ماك_كويري` | `monkeytype.db.sqlite.make_query` | دالة |
| `مونكيتيب_ستوبس_اتريبوت_ستوب` | `monkeytype.stubs.AttributeStub` | دالة |
| `مونكيتيب_ستوبس_اتريبوت_ستوب_ريندير` | `monkeytype.stubs.AttributeStub.render` | دالة |
| `مونكيتيب_ستوبس_بويلد_مودول_ستوبس` | `monkeytype.stubs.build_module_stubs` | دالة |
| `مونكيتيب_ستوبس_بويلد_مودول_ستوبس_فروم_تراسيس` | `monkeytype.stubs.build_module_stubs_from_traces` | دالة |
| `مونكيتيب_ستوبس_جلب_تيبيد_قاموس_كلاس_اسم` | `monkeytype.stubs.get_typed_dict_class_name` | دالة |
| `مونكيتيب_ستوبس_جلب_وبداتيد_ديفينيتيون` | `monkeytype.stubs.get_updated_definition` | دالة |
| `مونكيتيب_ستوبس_جلب_يمبورتس_فور_انوتاتيون` | `monkeytype.stubs.get_imports_for_annotation` | دالة |
| `مونكيتيب_ستوبس_جلب_يمبورتس_فور_سيجناتور` | `monkeytype.stubs.get_imports_for_signature` | دالة |
| `مونكيتيب_ستوبس_حدّث_سيجناتور_ارجس` | `monkeytype.stubs.update_signature_args` | دالة |
| `مونكيتيب_ستوبس_حدّث_سيجناتور_ريتورن` | `monkeytype.stubs.update_signature_return` | دالة |
| `مونكيتيب_ستوبس_ريبلاك_تيبيد_ديكتس_ويث_ستوبس` | `monkeytype.stubs.ReplaceTypedDictsWithStubs` | دالة |
| `مونكيتيب_ستوبس_ريبلاك_تيبيد_ديكتس_ويث_ستوبس_ريوريت_اند_جلب_ستوبس` | `monkeytype.stubs.ReplaceTypedDictsWithStubs.rewrite_and_get_stubs` | دالة |
| `مونكيتيب_ستوبس_ريبلاك_تيبيد_ديكتس_ويث_ستوبس_ريوريت_انونيماوس_تيبيد_قاموس` | `monkeytype.stubs.ReplaceTypedDictsWithStubs.rewrite_anonymous_TypedDict` | دالة |
| `مونكيتيب_ستوبس_ريندير_انوتاتيون` | `monkeytype.stubs.RenderAnnotation` | دالة |
| `مونكيتيب_ستوبس_ريندير_انوتاتيون_2` | `monkeytype.stubs.render_annotation` | دالة |
| `مونكيتيب_ستوبس_ريندير_انوتاتيون_جينيريك_ريوريت` | `monkeytype.stubs.RenderAnnotation.generic_rewrite` | دالة |
| `مونكيتيب_ستوبس_ريندير_انوتاتيون_ريوريت` | `monkeytype.stubs.RenderAnnotation.rewrite` | دالة |
| `مونكيتيب_ستوبس_ريندير_انوتاتيون_ريوريت_اتحاد` | `monkeytype.stubs.RenderAnnotation.rewrite_Union` | دالة |
| `مونكيتيب_ستوبس_ريندير_انوتاتيون_ريوريت_كونتينير_نوع` | `monkeytype.stubs.RenderAnnotation.rewrite_container_type` | دالة |
| `مونكيتيب_ستوبس_ريندير_انوتاتيون_ريوريت_مالفورميد_كونتينير` | `monkeytype.stubs.RenderAnnotation.rewrite_malformed_container` | دالة |
| `مونكيتيب_ستوبس_ريندير_انوتاتيون_ريوريت_نوع_فاريابل` | `monkeytype.stubs.RenderAnnotation.rewrite_type_variable` | دالة |
| `مونكيتيب_ستوبس_ريندير_انوتاتيون_ماك_انونيماوس_تيبيد_قاموس` | `monkeytype.stubs.RenderAnnotation.make_anonymous_typed_dict` | دالة |
| `مونكيتيب_ستوبس_ريندير_انوتاتيون_ماك_بويلتين_تيبيد_قاموس` | `monkeytype.stubs.RenderAnnotation.make_builtin_typed_dict` | دالة |
| `مونكيتيب_ستوبس_ريندير_انوتاتيون_ماك_بويلتين_صف` | `monkeytype.stubs.RenderAnnotation.make_builtin_tuple` | دالة |
| `مونكيتيب_ستوبس_ريندير_انوتاتيون_ماك_كونتينير_نوع` | `monkeytype.stubs.RenderAnnotation.make_container_type` | دالة |
| `مونكيتيب_ستوبس_ريندير_باراميتير` | `monkeytype.stubs.render_parameter` | دالة |
| `مونكيتيب_ستوبس_ريندير_سيجناتور` | `monkeytype.stubs.render_signature` | دالة |
| `مونكيتيب_ستوبس_ستوب` | `monkeytype.stubs.Stub` | دالة |
| `مونكيتيب_ستوبس_ستوب_ريندير` | `monkeytype.stubs.Stub.render` | دالة |
| `مونكيتيب_ستوبس_ستوب_فهرس_بويلدير` | `monkeytype.stubs.StubIndexBuilder` | دالة |
| `مونكيتيب_ستوبس_ستوب_فهرس_بويلدير_جلب_ستوبس` | `monkeytype.stubs.StubIndexBuilder.get_stubs` | دالة |
| `مونكيتيب_ستوبس_ستوب_فهرس_بويلدير_سجل` | `monkeytype.stubs.StubIndexBuilder.log` | دالة |
| `مونكيتيب_ستوبس_شرينك_تراسيد_أنواع` | `monkeytype.stubs.shrink_traced_types` | دالة |
| `مونكيتيب_ستوبس_فونكتيون_ديفينيتيون` | `monkeytype.stubs.FunctionDefinition` | دالة |
| `مونكيتيب_ستوبس_فونكتيون_ديفينيتيون_فروم_كالابل` | `monkeytype.stubs.FunctionDefinition.from_callable` | دالة |
| `مونكيتيب_ستوبس_فونكتيون_ديفينيتيون_فروم_كالابل_اند_تراسيد_أنواع` | `monkeytype.stubs.FunctionDefinition.from_callable_and_traced_types` | دالة |
| `مونكيتيب_ستوبس_فونكتيون_ستوب` | `monkeytype.stubs.FunctionStub` | دالة |
| `مونكيتيب_ستوبس_فونكتيون_ستوب_ريندير` | `monkeytype.stubs.FunctionStub.render` | دالة |
| `مونكيتيب_ستوبس_فونكتيون_كيند` | `monkeytype.stubs.FunctionKind` | دالة |
| `مونكيتيب_ستوبس_فونكتيون_كيند_فروم_كالابل` | `monkeytype.stubs.FunctionKind.from_callable` | دالة |
| `مونكيتيب_ستوبس_كلاس_ستوب` | `monkeytype.stubs.ClassStub` | دالة |
| `مونكيتيب_ستوبس_كلاس_ستوب_ريندير` | `monkeytype.stubs.ClassStub.render` | دالة |
| `مونكيتيب_ستوبس_مودول_ستوب` | `monkeytype.stubs.ModuleStub` | دالة |
| `مونكيتيب_ستوبس_مودول_ستوب_ريندير` | `monkeytype.stubs.ModuleStub.render` | دالة |
| `مونكيتيب_ستوبس_يكسيستينج_انوتاتيون_ستراتيجي` | `monkeytype.stubs.ExistingAnnotationStrategy` | دالة |
| `مونكيتيب_ستوبس_يمبورت_بلوك_ستوب` | `monkeytype.stubs.ImportBlockStub` | دالة |
| `مونكيتيب_ستوبس_يمبورت_بلوك_ستوب_ريندير` | `monkeytype.stubs.ImportBlockStub.render` | دالة |
| `مونكيتيب_ستوبس_يمبورت_طبّق` | `monkeytype.stubs.ImportMap` | دالة |
| `مونكيتيب_ستوبس_يمبورت_طبّق_ميرج` | `monkeytype.stubs.ImportMap.merge` | دالة |
| `مونكيتيب_كلي_ابلي_ستوب_هاندلير` | `monkeytype.cli.apply_stub_handler` | دالة |
| `مونكيتيب_كلي_ابلي_ستوب_وسينج_ليبكست` | `monkeytype.cli.apply_stub_using_libcst` | دالة |
| `مونكيتيب_كلي_برينت_ستوب_هاندلير` | `monkeytype.cli.print_stub_handler` | دالة |
| `مونكيتيب_كلي_جلب_ديف` | `monkeytype.cli.get_diff` | دالة |
| `مونكيتيب_كلي_جلب_ستوب` | `monkeytype.cli.get_stub` | دالة |
| `مونكيتيب_كلي_جلب_مونكيتيب_إعداد` | `monkeytype.cli.get_monkeytype_config` | دالة |
| `مونكيتيب_كلي_جلب_نيولي_يمبورتيد_عناصر` | `monkeytype.cli.get_newly_imported_items` | دالة |
| `مونكيتيب_كلي_حدّث_ارجس_فروم_إعداد` | `monkeytype.cli.update_args_from_config` | دالة |
| `مونكيتيب_كلي_ديسبلي_عينة_عدد` | `monkeytype.cli.display_sample_count` | دالة |
| `مونكيتيب_كلي_شغّل_هاندلير` | `monkeytype.cli.run_handler` | دالة |
| `مونكيتيب_كلي_قائمة_مودوليس_هاندلير` | `monkeytype.cli.list_modules_handler` | دالة |
| `مونكيتيب_كلي_كومبلين_اباوت_نو_تراسيس` | `monkeytype.cli.complain_about_no_traces` | دالة |
| `مونكيتيب_كلي_مودول_مسار` | `monkeytype.cli.module_path` | دالة |
| `مونكيتيب_كلي_مودول_مسار_ويث_كوالنام` | `monkeytype.cli.module_path_with_qualname` | دالة |
| `مونكيتيب_كلي_مين` | `monkeytype.cli.main` | دالة |
| `مونكيتيب_كلي_هاندلير_خطأ` | `monkeytype.cli.HandlerError` | دالة |
| `مونكيتيب_كلي_ينتري_بوينت_مين` | `monkeytype.cli.entry_point_main` | دالة |
| `مونكيتيب_كومبات_أنواع_يكوال` | `monkeytype.compat.types_equal` | دالة |
| `مونكيتيب_كومبات_اسم_من_جينيريك` | `monkeytype.compat.name_of_generic` | دالة |
| `مونكيتيب_كومبات_ريبر_فوروارد_ريف` | `monkeytype.compat.repr_forward_ref` | دالة |
| `مونكيتيب_كومبات_كوالنام_من_جينيريك` | `monkeytype.compat.qualname_of_generic` | دالة |
| `مونكيتيب_كومبات_ماك_فوروارد_ريف` | `monkeytype.compat.make_forward_ref` | دالة |
| `مونكيتيب_كومبات_هل_أي` | `monkeytype.compat.is_any` | دالة |
| `مونكيتيب_كومبات_هل_اتحاد` | `monkeytype.compat.is_union` | دالة |
| `مونكيتيب_كومبات_هل_تيبيد_قاموس` | `monkeytype.compat.is_typed_dict` | دالة |
| `مونكيتيب_كومبات_هل_جينيريك` | `monkeytype.compat.is_generic` | دالة |
| `مونكيتيب_كومبات_هل_جينيريك_من` | `monkeytype.compat.is_generic_of` | دالة |
| `مونكيتيب_كومبات_هل_فوروارد_ريف` | `monkeytype.compat.is_forward_ref` | دالة |
| `مونكيتيب_نوع_تشيكينج_يمبورتس_ترانسفورمير_احذف_يمبورتس_ترانسفورمير` | `monkeytype.type_checking_imports_transformer.RemoveImportsTransformer` | دالة |
| `مونكيتيب_نوع_تشيكينج_يمبورتس_ترانسفورمير_احذف_يمبورتس_ترانسفورمير_ليف_يمبورت` | `monkeytype.type_checking_imports_transformer.RemoveImportsTransformer.leave_Import` | دالة |
| `مونكيتيب_نوع_تشيكينج_يمبورتس_ترانسفورمير_احذف_يمبورتس_ترانسفورمير_ليف_يمبورت_فروم` | `monkeytype.type_checking_imports_transformer.RemoveImportsTransformer.leave_ImportFrom` | دالة |
| `مونكيتيب_نوع_تشيكينج_يمبورتس_ترانسفورمير_موف_يمبورتس_إلى_نوع_تشيكينج_بلوك_فيسيتور` | `monkeytype.type_checking_imports_transformer.MoveImportsToTypeCheckingBlockVisitor` | دالة |
| `مونكيتيب_نوع_تشيكينج_يمبورتس_ترانسفورمير_موف_يمبورتس_إلى_نوع_تشيكينج_بلوك_فيسيتور_ترانسفورم_مودول_يمبل` | `monkeytype.type_checking_imports_transformer.MoveImportsToTypeCheckingBlockVisitor.transform_module_impl` | دالة |
| `مونكيتيب_نوع_تشيكينج_يمبورتس_ترانسفورمير_موف_يمبورتس_إلى_نوع_تشيكينج_بلوك_فيسيتور_ستور_يمبورتس_ين_كونتيكست` | `monkeytype.type_checking_imports_transformer.MoveImportsToTypeCheckingBlockVisitor.store_imports_in_context` | دالة |
| `مونكيتيب_وتيل_باسكال_كاس` | `monkeytype.util.pascal_case` | دالة |
| `مونكيتيب_وتيل_جلب_اسم_ين_مودول` | `monkeytype.util.get_name_in_module` | دالة |
| `مونكيتيب_وتيل_جلب_فونك_فقنام` | `monkeytype.util.get_func_fqname` | دالة |
| `مونكيتيب_وتيل_جلب_فونك_ين_مودول` | `monkeytype.util.get_func_in_module` | دالة |
| `مونكيتيب_يكسيبتيونس_اسم_لوكوب_خطأ` | `monkeytype.exceptions.NameLookupError` | دالة |
| `مونكيتيب_يكسيبتيونس_مونكي_نوع_خطأ` | `monkeytype.exceptions.MonkeyTypeError` | دالة |
| `مونكيتيب_يكسيبتيونس_ينفاليد_نوع_خطأ` | `monkeytype.exceptions.InvalidTypeError` | دالة |
| `مونكيتيب_ينكودينج_ارج_أنواع_إلى_جسون` | `monkeytype.encoding.arg_types_to_json` | دالة |
| `مونكيتيب_ينكودينج_ارج_أنواع_فروم_جسون` | `monkeytype.encoding.arg_types_from_json` | دالة |
| `مونكيتيب_ينكودينج_استدعاء_تراك_رو` | `monkeytype.encoding.CallTraceRow` | دالة |
| `مونكيتيب_ينكودينج_استدعاء_تراك_رو_إلى_تراك` | `monkeytype.encoding.CallTraceRow.to_trace` | دالة |
| `مونكيتيب_ينكودينج_استدعاء_تراك_رو_فروم_تراك` | `monkeytype.encoding.CallTraceRow.from_trace` | دالة |
| `مونكيتيب_ينكودينج_تيبيد_قاموس_إلى_قاموس` | `monkeytype.encoding.typed_dict_to_dict` | دالة |
| `مونكيتيب_ينكودينج_تيبيد_قاموس_فروم_قاموس` | `monkeytype.encoding.typed_dict_from_dict` | دالة |
| `مونكيتيب_ينكودينج_سيرياليز_تراسيس` | `monkeytype.encoding.serialize_traces` | دالة |
| `مونكيتيب_ينكودينج_ميب_ديكود_نوع` | `monkeytype.encoding.maybe_decode_type` | دالة |
| `مونكيتيب_ينكودينج_ميب_ينكود_نوع` | `monkeytype.encoding.maybe_encode_type` | دالة |
| `مونكيتيب_ينكودينج_نوع_إلى_جسون` | `monkeytype.encoding.type_to_json` | دالة |
| `مونكيتيب_ينكودينج_نوع_إلى_قاموس` | `monkeytype.encoding.type_to_dict` | دالة |
| `مونكيتيب_ينكودينج_نوع_فروم_جسون` | `monkeytype.encoding.type_from_json` | دالة |
| `مونكيتيب_ينكودينج_نوع_فروم_قاموس` | `monkeytype.encoding.type_from_dict` | دالة |
| `مونكيتيب_إعداد_افتراضي_إعداد_DB_PATH_VAR` | `monkeytype.config.DefaultConfig.DB_PATH_VAR` | ثابت |
| `مونكيتيب_تراسينج_EVENT_CALL` | `monkeytype.tracing.EVENT_CALL` | ثابت |
| `مونكيتيب_تراسينج_EVENT_ريتورن` | `monkeytype.tracing.EVENT_RETURN` | ثابت |
| `مونكيتيب_تراسينج_YIELD_VALUE_وبكود` | `monkeytype.tracing.YIELD_VALUE_OPCODE` | ثابت |
| `مونكيتيب_تراسينج_ريتورن_VALUE_وبكود` | `monkeytype.tracing.RETURN_VALUE_OPCODE` | ثابت |
| `مونكيتيب_تيبينج_DUMMY_TYPED_DICT_NAME` | `monkeytype.typing.DUMMY_TYPED_DICT_NAME` | ثابت |
| `مونكيتيب_تيبينج_DUMMY_ريكويريد_TYPED_DICT_NAME` | `monkeytype.typing.DUMMY_REQUIRED_TYPED_DICT_NAME` | ثابت |
| `مونكيتيب_تيبينج_DUMMY_وبتيونال_TYPED_DICT_NAME` | `monkeytype.typing.DUMMY_OPTIONAL_TYPED_DICT_NAME` | ثابت |
| `مونكيتيب_دب_سقليت_افتراضي_TABLE` | `monkeytype.db.sqlite.DEFAULT_TABLE` | ثابت |
| `مونكيتيب_كلي_TYPE_تشيكينج` | `monkeytype.cli.TYPE_CHECKING` | ثابت |
| `مونكيتيب_نوع_تشيكينج_يمبورتس_ترانسفورمير_موف_يمبورتس_إلى_نوع_تشيكينج_بلوك_فيسيتور_كونتيكست_KEY` | `monkeytype.type_checking_imports_transformer.MoveImportsToTypeCheckingBlockVisitor.CONTEXT_KEY` | ثابت |
