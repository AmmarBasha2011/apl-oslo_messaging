Last updated: 2026-12-05

# مكتبة oslo_messaging للغة APL

مكتبة oslo_messaging للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `oslo_messaging`.

## التثبيت

```
عمار مكتبة تحميل oslo_messaging
```

أو من داخل مشروعك:

```apl
استورد oslo_messaging
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `oslo_messaging`، فلازم تكون متسطبة:

```
pip install oslo.messaging
```

## الكلمات اللي بتضيفها

**132 عنصراً عربياً** (الدوال: 125، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وسلو_ميساجينج_تارجيت_تارجيت` | `oslo_messaging.target.Target` | دالة |
| `وسلو_ميساجينج_ترانسبورت_RPC_ترانسبورت` | `oslo_messaging.transport.RPCTransport` | دالة |
| `وسلو_ميساجينج_ترانسبورت_ترانسبورت` | `oslo_messaging.transport.Transport` | دالة |
| `وسلو_ميساجينج_ترانسبورت_ترانسبورت_URL` | `oslo_messaging.transport.TransportURL` | دالة |
| `وسلو_ميساجينج_ترانسبورت_ترانسبورت_URL_بارس` | `oslo_messaging.transport.TransportURL.parse` | دالة |
| `وسلو_ميساجينج_ترانسبورت_ترانسبورت_خيارات` | `oslo_messaging.transport.TransportOptions` | دالة |
| `وسلو_ميساجينج_ترانسبورت_ترانسبورت_كلينوب` | `oslo_messaging.transport.Transport.cleanup` | دالة |
| `وسلو_ميساجينج_ترانسبورت_ترانسبورت_هوست` | `oslo_messaging.transport.TransportHost` | دالة |
| `وسلو_ميساجينج_ترانسبورت_جلب_ترانسبورت` | `oslo_messaging.transport.get_transport` | دالة |
| `وسلو_ميساجينج_ترانسبورت_دريفير_حمّل_فيلور` | `oslo_messaging.transport.DriverLoadFailure` | دالة |
| `وسلو_ميساجينج_ترانسبورت_ضبط_ترانسبورت_ديفاولتس` | `oslo_messaging.transport.set_transport_defaults` | دالة |
| `وسلو_ميساجينج_ترانسبورت_نوتيفيكاتيون_ترانسبورت` | `oslo_messaging.transport.NotificationTransport` | دالة |
| `وسلو_ميساجينج_ترانسبورت_ينفاليد_ترانسبورت_URL` | `oslo_messaging.transport.InvalidTransportURL` | دالة |
| `وسلو_ميساجينج_ديسباتشير_ديسباتشير_أساس` | `oslo_messaging.dispatcher.DispatcherBase` | دالة |
| `وسلو_ميساجينج_ديسباتشير_ديسباتشير_أساس_ديسباتش` | `oslo_messaging.dispatcher.DispatcherBase.dispatch` | دالة |
| `وسلو_ميساجينج_ربك_ترانسبورت_جلب_ربك_ترانسبورت` | `oslo_messaging.rpc.transport.get_rpc_transport` | دالة |
| `وسلو_ميساجينج_ربك_ديسباتشير_RPC_اكسيس_بوليسي_أساس` | `oslo_messaging.rpc.dispatcher.RPCAccessPolicyBase` | دالة |
| `وسلو_ميساجينج_ربك_ديسباتشير_RPC_اكسيس_بوليسي_أساس_هل_الويد` | `oslo_messaging.rpc.dispatcher.RPCAccessPolicyBase.is_allowed` | دالة |
| `وسلو_ميساجينج_ربك_ديسباتشير_RPC_ديسباتشير` | `oslo_messaging.rpc.dispatcher.RPCDispatcher` | دالة |
| `وسلو_ميساجينج_ربك_ديسباتشير_RPC_ديسباتشير_خطأ` | `oslo_messaging.rpc.dispatcher.RPCDispatcherError` | دالة |
| `وسلو_ميساجينج_ربك_ديسباتشير_RPC_ديسباتشير_ديسباتش` | `oslo_messaging.rpc.dispatcher.RPCDispatcher.dispatch` | دالة |
| `وسلو_ميساجينج_ربك_ديسباتشير_افتراضي_RPC_اكسيس_بوليسي` | `oslo_messaging.rpc.dispatcher.DefaultRPCAccessPolicy` | دالة |
| `وسلو_ميساجينج_ربك_ديسباتشير_افتراضي_RPC_اكسيس_بوليسي_هل_الويد` | `oslo_messaging.rpc.dispatcher.DefaultRPCAccessPolicy.is_allowed` | دالة |
| `وسلو_ميساجينج_ربك_ديسباتشير_بينج_يندبوينت` | `oslo_messaging.rpc.dispatcher.PingEndpoint` | دالة |
| `وسلو_ميساجينج_ربك_ديسباتشير_بينج_يندبوينت_وسلو_ربك_سيرفير_بينج` | `oslo_messaging.rpc.dispatcher.PingEndpoint.oslo_rpc_server_ping` | دالة |
| `وسلو_ميساجينج_ربك_ديسباتشير_ليجاسي_RPC_اكسيس_بوليسي` | `oslo_messaging.rpc.dispatcher.LegacyRPCAccessPolicy` | دالة |
| `وسلو_ميساجينج_ربك_ديسباتشير_ليجاسي_RPC_اكسيس_بوليسي_هل_الويد` | `oslo_messaging.rpc.dispatcher.LegacyRPCAccessPolicy.is_allowed` | دالة |
| `وسلو_ميساجينج_ربك_ديسباتشير_نو_سوتش_ميثود` | `oslo_messaging.rpc.dispatcher.NoSuchMethod` | دالة |
| `وسلو_ميساجينج_ربك_ديسباتشير_ونسوبورتيد_فيرسيون` | `oslo_messaging.rpc.dispatcher.UnsupportedVersion` | دالة |
| `وسلو_ميساجينج_ربك_ديسباتشير_يكسبليسيت_RPC_اكسيس_بوليسي` | `oslo_messaging.rpc.dispatcher.ExplicitRPCAccessPolicy` | دالة |
| `وسلو_ميساجينج_ربك_ديسباتشير_يكسبليسيت_RPC_اكسيس_بوليسي_هل_الويد` | `oslo_messaging.rpc.dispatcher.ExplicitRPCAccessPolicy.is_allowed` | دالة |
| `وسلو_ميساجينج_ربك_ديسباتشير_يكسبيكتيد_استثناء` | `oslo_messaging.rpc.dispatcher.ExpectedException` | دالة |
| `وسلو_ميساجينج_ربك_سيرفير_RPC_سيرفير` | `oslo_messaging.rpc.server.RPCServer` | دالة |
| `وسلو_ميساجينج_ربك_سيرفير_جلب_ربك_سيرفير` | `oslo_messaging.rpc.server.get_rpc_server` | دالة |
| `وسلو_ميساجينج_ربك_سيرفير_يكسبوس` | `oslo_messaging.rpc.server.expose` | دالة |
| `وسلو_ميساجينج_ربك_سيرفير_يكسبيكتيد_يكسيبتيونس` | `oslo_messaging.rpc.server.expected_exceptions` | دالة |
| `وسلو_ميساجينج_ربك_كلينت_RPC_فيرسيون_كاب_خطأ` | `oslo_messaging.rpc.client.RPCVersionCapError` | دالة |
| `وسلو_ميساجينج_ربك_كلينت_RPC_كلينت` | `oslo_messaging.rpc.client.RPCClient` | دالة |
| `وسلو_ميساجينج_ربك_كلينت_RPC_كلينت_استدعاء` | `oslo_messaging.rpc.client.RPCClient.call` | دالة |
| `وسلو_ميساجينج_ربك_كلينت_RPC_كلينت_بريبار` | `oslo_messaging.rpc.client.RPCClient.prepare` | دالة |
| `وسلو_ميساجينج_ربك_كلينت_RPC_كلينت_كاست` | `oslo_messaging.rpc.client.RPCClient.cast` | دالة |
| `وسلو_ميساجينج_ربك_كلينت_RPC_كلينت_كان_سيند_فيرسيون` | `oslo_messaging.rpc.client.RPCClient.can_send_version` | دالة |
| `وسلو_ميساجينج_ربك_كلينت_جلب_ربك_كلينت` | `oslo_messaging.rpc.client.get_rpc_client` | دالة |
| `وسلو_ميساجينج_ربك_كلينت_ريموت_خطأ` | `oslo_messaging.rpc.client.RemoteError` | دالة |
| `وسلو_ميساجينج_ربك_كلينت_كلينت_سيند_خطأ` | `oslo_messaging.rpc.client.ClientSendError` | دالة |
| `وسلو_ميساجينج_سيرفير_تاسك_مهلة` | `oslo_messaging.server.TaskTimeout` | دالة |
| `وسلو_ميساجينج_سيرفير_سيرفير_ليستين_خطأ` | `oslo_messaging.server.ServerListenError` | دالة |
| `وسلو_ميساجينج_سيرفير_ميساج_هاندلينج_سيرفير` | `oslo_messaging.server.MessageHandlingServer` | دالة |
| `وسلو_ميساجينج_سيرفير_ميساج_هاندلينج_سيرفير_إيقاف` | `oslo_messaging.server.MessageHandlingServer.stop` | دالة |
| `وسلو_ميساجينج_سيرفير_ميساج_هاندلينج_سيرفير_انتظار` | `oslo_messaging.server.MessageHandlingServer.wait` | دالة |
| `وسلو_ميساجينج_سيرفير_ميساج_هاندلينج_سيرفير_بدء` | `oslo_messaging.server.MessageHandlingServer.start` | دالة |
| `وسلو_ميساجينج_سيرفير_ميساج_هاندلينج_سيرفير_ريسيت` | `oslo_messaging.server.MessageHandlingServer.reset` | دالة |
| `وسلو_ميساجينج_سيرفير_ميساجينج_سيرفير_خطأ` | `oslo_messaging.server.MessagingServerError` | دالة |
| `وسلو_ميساجينج_سيرفير_ورديريد` | `oslo_messaging.server.ordered` | دالة |
| `وسلو_ميساجينج_سيرفير_يكسيكوتور_حمّل_فيلور` | `oslo_messaging.server.ExecutorLoadFailure` | دالة |
| `وسلو_ميساجينج_سيرياليزير_جسون_بيلود_سيرياليزير` | `oslo_messaging.serializer.JsonPayloadSerializer` | دالة |
| `وسلو_ميساجينج_سيرياليزير_جسون_بيلود_سيرياليزير_سيرياليز_ينتيتي` | `oslo_messaging.serializer.JsonPayloadSerializer.serialize_entity` | دالة |
| `وسلو_ميساجينج_سيرياليزير_سيرياليزير` | `oslo_messaging.serializer.Serializer` | دالة |
| `وسلو_ميساجينج_سيرياليزير_سيرياليزير_ديسيرياليز_كونتيكست` | `oslo_messaging.serializer.Serializer.deserialize_context` | دالة |
| `وسلو_ميساجينج_سيرياليزير_سيرياليزير_ديسيرياليز_ينتيتي` | `oslo_messaging.serializer.Serializer.deserialize_entity` | دالة |
| `وسلو_ميساجينج_سيرياليزير_سيرياليزير_سيرياليز_كونتيكست` | `oslo_messaging.serializer.Serializer.serialize_context` | دالة |
| `وسلو_ميساجينج_سيرياليزير_سيرياليزير_سيرياليز_ينتيتي` | `oslo_messaging.serializer.Serializer.serialize_entity` | دالة |
| `وسلو_ميساجينج_سيرياليزير_نو_وب_سيرياليزير` | `oslo_messaging.serializer.NoOpSerializer` | دالة |
| `وسلو_ميساجينج_سيرياليزير_نو_وب_سيرياليزير_ديسيرياليز_كونتيكست` | `oslo_messaging.serializer.NoOpSerializer.deserialize_context` | دالة |
| `وسلو_ميساجينج_سيرياليزير_نو_وب_سيرياليزير_ديسيرياليز_ينتيتي` | `oslo_messaging.serializer.NoOpSerializer.deserialize_entity` | دالة |
| `وسلو_ميساجينج_سيرياليزير_نو_وب_سيرياليزير_سيرياليز_كونتيكست` | `oslo_messaging.serializer.NoOpSerializer.serialize_context` | دالة |
| `وسلو_ميساجينج_سيرياليزير_نو_وب_سيرياليزير_سيرياليز_ينتيتي` | `oslo_messaging.serializer.NoOpSerializer.serialize_entity` | دالة |
| `وسلو_ميساجينج_كونفيكستور_كونف_فيكستور` | `oslo_messaging.conffixture.ConfFixture` | دالة |
| `وسلو_ميساجينج_كونفيكستور_كونف_فيكستور_ضبط_وب` | `oslo_messaging.conffixture.ConfFixture.setUp` | دالة |
| `وسلو_ميساجينج_نوتيفي_ديسباتشير_باتش_نوتيفيكاتيون_ديسباتشير` | `oslo_messaging.notify.dispatcher.BatchNotificationDispatcher` | دالة |
| `وسلو_ميساجينج_نوتيفي_ديسباتشير_باتش_نوتيفيكاتيون_ديسباتشير_ديسباتش` | `oslo_messaging.notify.dispatcher.BatchNotificationDispatcher.dispatch` | دالة |
| `وسلو_ميساجينج_نوتيفي_ديسباتشير_نوتيفيكاتيون_ديسباتشير` | `oslo_messaging.notify.dispatcher.NotificationDispatcher` | دالة |
| `وسلو_ميساجينج_نوتيفي_ديسباتشير_نوتيفيكاتيون_ديسباتشير_ديسباتش` | `oslo_messaging.notify.dispatcher.NotificationDispatcher.dispatch` | دالة |
| `وسلو_ميساجينج_نوتيفي_ديسباتشير_نوتيفيكاتيون_نتيجة` | `oslo_messaging.notify.dispatcher.NotificationResult` | دالة |
| `وسلو_ميساجينج_نوتيفي_سجل_هاندلير_تسجيل_خطأ_نوتيفيكاتيون_هاندلير` | `oslo_messaging.notify.log_handler.LoggingErrorNotificationHandler` | دالة |
| `وسلو_ميساجينج_نوتيفي_سجل_هاندلير_تسجيل_خطأ_نوتيفيكاتيون_هاندلير_يميت` | `oslo_messaging.notify.log_handler.LoggingErrorNotificationHandler.emit` | دالة |
| `وسلو_ميساجينج_نوتيفي_صفّي_نوتيفيكاتيون_صفّي` | `oslo_messaging.notify.filter.NotificationFilter` | دالة |
| `وسلو_ميساجينج_نوتيفي_صفّي_نوتيفيكاتيون_صفّي_طابق` | `oslo_messaging.notify.filter.NotificationFilter.match` | دالة |
| `وسلو_ميساجينج_نوتيفي_لوجير_تسجيل_نوتيفيكاتيون_هاندلير` | `oslo_messaging.notify.logger.LoggingNotificationHandler` | دالة |
| `وسلو_ميساجينج_نوتيفي_لوجير_تسجيل_نوتيفيكاتيون_هاندلير_يميت` | `oslo_messaging.notify.logger.LoggingNotificationHandler.emit` | دالة |
| `وسلو_ميساجينج_نوتيفي_ليستينير_باتش_نوتيفيكاتيون_سيرفير` | `oslo_messaging.notify.listener.BatchNotificationServer` | دالة |
| `وسلو_ميساجينج_نوتيفي_ليستينير_جلب_باتش_نوتيفيكاتيون_ليستينير` | `oslo_messaging.notify.listener.get_batch_notification_listener` | دالة |
| `وسلو_ميساجينج_نوتيفي_ليستينير_جلب_نوتيفيكاتيون_ليستينير` | `oslo_messaging.notify.listener.get_notification_listener` | دالة |
| `وسلو_ميساجينج_نوتيفي_ليستينير_نوتيفيكاتيون_سيرفير` | `oslo_messaging.notify.listener.NotificationServer` | دالة |
| `وسلو_ميساجينج_نوتيفي_ليستينير_نوتيفيكاتيون_سيرفير_أساس` | `oslo_messaging.notify.listener.NotificationServerBase` | دالة |
| `وسلو_ميساجينج_نوتيفي_ميدليوار_ريكويست_نوتيفير` | `oslo_messaging.notify.middleware.RequestNotifier` | دالة |
| `وسلو_ميساجينج_نوتيفي_ميدليوار_ريكويست_نوتيفير_بروسيس_ريسبونس` | `oslo_messaging.notify.middleware.RequestNotifier.process_response` | دالة |
| `وسلو_ميساجينج_نوتيفي_ميدليوار_ريكويست_نوتيفير_بروسيس_ريكويست` | `oslo_messaging.notify.middleware.RequestNotifier.process_request` | دالة |
| `وسلو_ميساجينج_نوتيفي_ميدليوار_ريكويست_نوتيفير_فاكتوري` | `oslo_messaging.notify.middleware.RequestNotifier.factory` | دالة |
| `وسلو_ميساجينج_نوتيفي_ميدليوار_ريكويست_نوتيفير_ينفيرون_إلى_قاموس` | `oslo_messaging.notify.middleware.RequestNotifier.environ_to_dict` | دالة |
| `وسلو_ميساجينج_نوتيفي_ميدليوار_سجل_اند_يجنور_خطأ` | `oslo_messaging.notify.middleware.log_and_ignore_error` | دالة |
| `وسلو_ميساجينج_نوتيفي_ميساجينج_ميساجينج_V_2_دريفير` | `oslo_messaging.notify.messaging.MessagingV2Driver` | دالة |
| `وسلو_ميساجينج_نوتيفي_ميساجينج_ميساجينج_دريفير` | `oslo_messaging.notify.messaging.MessagingDriver` | دالة |
| `وسلو_ميساجينج_نوتيفي_ميساجينج_ميساجينج_دريفير_نوتيفي` | `oslo_messaging.notify.messaging.MessagingDriver.notify` | دالة |
| `وسلو_ميساجينج_نوتيفي_نوتيفير_جلب_نوتيفيكاتيون_ترانسبورت` | `oslo_messaging.notify.notifier.get_notification_transport` | دالة |
| `وسلو_ميساجينج_نوتيفي_نوتيفير_دريفير` | `oslo_messaging.notify.notifier.Driver` | دالة |
| `وسلو_ميساجينج_نوتيفي_نوتيفير_دريفير_نوتيفي` | `oslo_messaging.notify.notifier.Driver.notify` | دالة |
| `وسلو_ميساجينج_نوتيفي_نوتيفير_نوتيفير` | `oslo_messaging.notify.notifier.Notifier` | دالة |
| `وسلو_ميساجينج_نوتيفي_نوتيفير_نوتيفير_اوديت` | `oslo_messaging.notify.notifier.Notifier.audit` | دالة |
| `وسلو_ميساجينج_نوتيفي_نوتيفير_نوتيفير_بريبار` | `oslo_messaging.notify.notifier.Notifier.prepare` | دالة |
| `وسلو_ميساجينج_نوتيفي_نوتيفير_نوتيفير_خطأ` | `oslo_messaging.notify.notifier.Notifier.error` | دالة |
| `وسلو_ميساجينج_نوتيفي_نوتيفير_نوتيفير_ديبوج` | `oslo_messaging.notify.notifier.Notifier.debug` | دالة |
| `وسلو_ميساجينج_نوتيفي_نوتيفير_نوتيفير_عينة` | `oslo_messaging.notify.notifier.Notifier.sample` | دالة |
| `وسلو_ميساجينج_نوتيفي_نوتيفير_نوتيفير_كريتيكال` | `oslo_messaging.notify.notifier.Notifier.critical` | دالة |
| `وسلو_ميساجينج_نوتيفي_نوتيفير_نوتيفير_معلومات` | `oslo_messaging.notify.notifier.Notifier.info` | دالة |
| `وسلو_ميساجينج_نوتيفي_نوتيفير_نوتيفير_هل_ينابليد` | `oslo_messaging.notify.notifier.Notifier.is_enabled` | دالة |
| `وسلو_ميساجينج_نوتيفي_نوتيفير_نوتيفير_وارن` | `oslo_messaging.notify.notifier.Notifier.warn` | دالة |
| `وسلو_ميساجينج_نوتيفي_نوتيفير_نوتيفير_وارنينج` | `oslo_messaging.notify.notifier.Notifier.warning` | دالة |
| `وسلو_ميساجينج_هاكينج_تشيكس_أساس_AST_تشيكير` | `oslo_messaging.hacking.checks.BaseASTChecker` | دالة |
| `وسلو_ميساجينج_هاكينج_تشيكس_أساس_AST_تشيكير_أضف_خطأ` | `oslo_messaging.hacking.checks.BaseASTChecker.add_error` | دالة |
| `وسلو_ميساجينج_هاكينج_تشيكس_أساس_AST_تشيكير_شغّل` | `oslo_messaging.hacking.checks.BaseASTChecker.run` | دالة |
| `وسلو_ميساجينج_هاكينج_تشيكس_تشيك_فور_تسجيل_يسويس` | `oslo_messaging.hacking.checks.CheckForLoggingIssues` | دالة |
| `وسلو_ميساجينج_هاكينج_تشيكس_تشيك_فور_تسجيل_يسويس_جينيريك_فيسيت` | `oslo_messaging.hacking.checks.CheckForLoggingIssues.generic_visit` | دالة |
| `وسلو_ميساجينج_هاكينج_تشيكس_تشيك_فور_تسجيل_يسويس_فيسيت_استدعاء` | `oslo_messaging.hacking.checks.CheckForLoggingIssues.visit_Call` | دالة |
| `وسلو_ميساجينج_هاكينج_تشيكس_تشيك_فور_تسجيل_يسويس_فيسيت_اسيجن` | `oslo_messaging.hacking.checks.CheckForLoggingIssues.visit_Assign` | دالة |
| `وسلو_ميساجينج_هاكينج_تشيكس_تشيك_فور_تسجيل_يسويس_فيسيت_يمبورت` | `oslo_messaging.hacking.checks.CheckForLoggingIssues.visit_Import` | دالة |
| `وسلو_ميساجينج_هاكينج_تشيكس_تشيك_فور_تسجيل_يسويس_فيسيت_يمبورت_فروم` | `oslo_messaging.hacking.checks.CheckForLoggingIssues.visit_ImportFrom` | دالة |
| `وسلو_ميساجينج_وبتس_ضبط_ديفاولتس` | `oslo_messaging.opts.set_defaults` | دالة |
| `وسلو_ميساجينج_وبتس_قائمة_وبتس` | `oslo_messaging.opts.list_opts` | دالة |
| `وسلو_ميساجينج_يكسيبتيونس_كونفيجوراتيون_خطأ` | `oslo_messaging.exceptions.ConfigurationError` | دالة |
| `وسلو_ميساجينج_يكسيبتيونس_ميساج_ديليفيري_فيلور` | `oslo_messaging.exceptions.MessageDeliveryFailure` | دالة |
| `وسلو_ميساجينج_يكسيبتيونس_ميساج_ونديليفيرابل` | `oslo_messaging.exceptions.MessageUndeliverable` | دالة |
| `وسلو_ميساجينج_يكسيبتيونس_ميساجينج_استثناء` | `oslo_messaging.exceptions.MessagingException` | دالة |
| `وسلو_ميساجينج_يكسيبتيونس_ميساجينج_مهلة` | `oslo_messaging.exceptions.MessagingTimeout` | دالة |
| `وسلو_ميساجينج_يكسيبتيونس_ينفاليد_تارجيت` | `oslo_messaging.exceptions.InvalidTarget` | دالة |
| `وسلو_ميساجينج_سيرفير_افتراضي_LOG_AFTER` | `oslo_messaging.server.DEFAULT_LOG_AFTER` | ثابت |
| `وسلو_ميساجينج_نوتيفي_ديسباتشير_نوتيفيكاتيون_نتيجة_ريكويوي` | `oslo_messaging.notify.dispatcher.NotificationResult.REQUEUE` | ثابت |
| `وسلو_ميساجينج_نوتيفي_ديسباتشير_نوتيفيكاتيون_نتيجة_هاندليد` | `oslo_messaging.notify.dispatcher.NotificationResult.HANDLED` | ثابت |
| `وسلو_ميساجينج_هاكينج_تشيكس_تشيك_فور_تسجيل_يسويس_DEBUG_CHECK_DESC` | `oslo_messaging.hacking.checks.CheckForLoggingIssues.DEBUG_CHECK_DESC` | ثابت |
| `وسلو_ميساجينج_هاكينج_تشيكس_تشيك_فور_تسجيل_يسويس_LOG_مودوليس` | `oslo_messaging.hacking.checks.CheckForLoggingIssues.LOG_MODULES` | ثابت |
| `وسلو_ميساجينج_هاكينج_تشيكس_تشيك_فور_تسجيل_يسويس_نونديبوج_CHECK_DESC` | `oslo_messaging.hacking.checks.CheckForLoggingIssues.NONDEBUG_CHECK_DESC` | ثابت |
| `وسلو_ميساجينج_هاكينج_تشيكس_تشيك_فور_تسجيل_يسويس_يكسيس_هيلبير_CHECK_DESC` | `oslo_messaging.hacking.checks.CheckForLoggingIssues.EXCESS_HELPER_CHECK_DESC` | ثابت |
