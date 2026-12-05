"""مولّد تلقائياً — مكتبة oslo_messaging لـ APL.

مكتبة oslo_messaging للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oslo_messaging، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OSLO_MESSAGING_FUNCS = {
    "وسلو_ميساجينج_تارجيت_تارجيت": "oslo_messaging.target.Target",
    "وسلو_ميساجينج_ترانسبورت_RPC_ترانسبورت": "oslo_messaging.transport.RPCTransport",
    "وسلو_ميساجينج_ترانسبورت_ترانسبورت": "oslo_messaging.transport.Transport",
    "وسلو_ميساجينج_ترانسبورت_ترانسبورت_URL": "oslo_messaging.transport.TransportURL",
    "وسلو_ميساجينج_ترانسبورت_ترانسبورت_URL_بارس": "oslo_messaging.transport.TransportURL.parse",
    "وسلو_ميساجينج_ترانسبورت_ترانسبورت_خيارات": "oslo_messaging.transport.TransportOptions",
    "وسلو_ميساجينج_ترانسبورت_ترانسبورت_كلينوب": "oslo_messaging.transport.Transport.cleanup",
    "وسلو_ميساجينج_ترانسبورت_ترانسبورت_هوست": "oslo_messaging.transport.TransportHost",
    "وسلو_ميساجينج_ترانسبورت_جلب_ترانسبورت": "oslo_messaging.transport.get_transport",
    "وسلو_ميساجينج_ترانسبورت_دريفير_حمّل_فيلور": "oslo_messaging.transport.DriverLoadFailure",
    "وسلو_ميساجينج_ترانسبورت_ضبط_ترانسبورت_ديفاولتس": "oslo_messaging.transport.set_transport_defaults",
    "وسلو_ميساجينج_ترانسبورت_نوتيفيكاتيون_ترانسبورت": "oslo_messaging.transport.NotificationTransport",
    "وسلو_ميساجينج_ترانسبورت_ينفاليد_ترانسبورت_URL": "oslo_messaging.transport.InvalidTransportURL",
    "وسلو_ميساجينج_ديسباتشير_ديسباتشير_أساس": "oslo_messaging.dispatcher.DispatcherBase",
    "وسلو_ميساجينج_ديسباتشير_ديسباتشير_أساس_ديسباتش": "oslo_messaging.dispatcher.DispatcherBase.dispatch",
    "وسلو_ميساجينج_ربك_ترانسبورت_جلب_ربك_ترانسبورت": "oslo_messaging.rpc.transport.get_rpc_transport",
    "وسلو_ميساجينج_ربك_ديسباتشير_RPC_اكسيس_بوليسي_أساس": "oslo_messaging.rpc.dispatcher.RPCAccessPolicyBase",
    "وسلو_ميساجينج_ربك_ديسباتشير_RPC_اكسيس_بوليسي_أساس_هل_الويد": "oslo_messaging.rpc.dispatcher.RPCAccessPolicyBase.is_allowed",
    "وسلو_ميساجينج_ربك_ديسباتشير_RPC_ديسباتشير": "oslo_messaging.rpc.dispatcher.RPCDispatcher",
    "وسلو_ميساجينج_ربك_ديسباتشير_RPC_ديسباتشير_خطأ": "oslo_messaging.rpc.dispatcher.RPCDispatcherError",
    "وسلو_ميساجينج_ربك_ديسباتشير_RPC_ديسباتشير_ديسباتش": "oslo_messaging.rpc.dispatcher.RPCDispatcher.dispatch",
    "وسلو_ميساجينج_ربك_ديسباتشير_افتراضي_RPC_اكسيس_بوليسي": "oslo_messaging.rpc.dispatcher.DefaultRPCAccessPolicy",
    "وسلو_ميساجينج_ربك_ديسباتشير_افتراضي_RPC_اكسيس_بوليسي_هل_الويد": "oslo_messaging.rpc.dispatcher.DefaultRPCAccessPolicy.is_allowed",
    "وسلو_ميساجينج_ربك_ديسباتشير_بينج_يندبوينت": "oslo_messaging.rpc.dispatcher.PingEndpoint",
    "وسلو_ميساجينج_ربك_ديسباتشير_بينج_يندبوينت_وسلو_ربك_سيرفير_بينج": "oslo_messaging.rpc.dispatcher.PingEndpoint.oslo_rpc_server_ping",
    "وسلو_ميساجينج_ربك_ديسباتشير_ليجاسي_RPC_اكسيس_بوليسي": "oslo_messaging.rpc.dispatcher.LegacyRPCAccessPolicy",
    "وسلو_ميساجينج_ربك_ديسباتشير_ليجاسي_RPC_اكسيس_بوليسي_هل_الويد": "oslo_messaging.rpc.dispatcher.LegacyRPCAccessPolicy.is_allowed",
    "وسلو_ميساجينج_ربك_ديسباتشير_نو_سوتش_ميثود": "oslo_messaging.rpc.dispatcher.NoSuchMethod",
    "وسلو_ميساجينج_ربك_ديسباتشير_ونسوبورتيد_فيرسيون": "oslo_messaging.rpc.dispatcher.UnsupportedVersion",
    "وسلو_ميساجينج_ربك_ديسباتشير_يكسبليسيت_RPC_اكسيس_بوليسي": "oslo_messaging.rpc.dispatcher.ExplicitRPCAccessPolicy",
    "وسلو_ميساجينج_ربك_ديسباتشير_يكسبليسيت_RPC_اكسيس_بوليسي_هل_الويد": "oslo_messaging.rpc.dispatcher.ExplicitRPCAccessPolicy.is_allowed",
    "وسلو_ميساجينج_ربك_ديسباتشير_يكسبيكتيد_استثناء": "oslo_messaging.rpc.dispatcher.ExpectedException",
    "وسلو_ميساجينج_ربك_سيرفير_RPC_سيرفير": "oslo_messaging.rpc.server.RPCServer",
    "وسلو_ميساجينج_ربك_سيرفير_جلب_ربك_سيرفير": "oslo_messaging.rpc.server.get_rpc_server",
    "وسلو_ميساجينج_ربك_سيرفير_يكسبوس": "oslo_messaging.rpc.server.expose",
    "وسلو_ميساجينج_ربك_سيرفير_يكسبيكتيد_يكسيبتيونس": "oslo_messaging.rpc.server.expected_exceptions",
    "وسلو_ميساجينج_ربك_كلينت_RPC_فيرسيون_كاب_خطأ": "oslo_messaging.rpc.client.RPCVersionCapError",
    "وسلو_ميساجينج_ربك_كلينت_RPC_كلينت": "oslo_messaging.rpc.client.RPCClient",
    "وسلو_ميساجينج_ربك_كلينت_RPC_كلينت_استدعاء": "oslo_messaging.rpc.client.RPCClient.call",
    "وسلو_ميساجينج_ربك_كلينت_RPC_كلينت_بريبار": "oslo_messaging.rpc.client.RPCClient.prepare",
    "وسلو_ميساجينج_ربك_كلينت_RPC_كلينت_كاست": "oslo_messaging.rpc.client.RPCClient.cast",
    "وسلو_ميساجينج_ربك_كلينت_RPC_كلينت_كان_سيند_فيرسيون": "oslo_messaging.rpc.client.RPCClient.can_send_version",
    "وسلو_ميساجينج_ربك_كلينت_جلب_ربك_كلينت": "oslo_messaging.rpc.client.get_rpc_client",
    "وسلو_ميساجينج_ربك_كلينت_ريموت_خطأ": "oslo_messaging.rpc.client.RemoteError",
    "وسلو_ميساجينج_ربك_كلينت_كلينت_سيند_خطأ": "oslo_messaging.rpc.client.ClientSendError",
    "وسلو_ميساجينج_سيرفير_تاسك_مهلة": "oslo_messaging.server.TaskTimeout",
    "وسلو_ميساجينج_سيرفير_سيرفير_ليستين_خطأ": "oslo_messaging.server.ServerListenError",
    "وسلو_ميساجينج_سيرفير_ميساج_هاندلينج_سيرفير": "oslo_messaging.server.MessageHandlingServer",
    "وسلو_ميساجينج_سيرفير_ميساج_هاندلينج_سيرفير_إيقاف": "oslo_messaging.server.MessageHandlingServer.stop",
    "وسلو_ميساجينج_سيرفير_ميساج_هاندلينج_سيرفير_انتظار": "oslo_messaging.server.MessageHandlingServer.wait",
    "وسلو_ميساجينج_سيرفير_ميساج_هاندلينج_سيرفير_بدء": "oslo_messaging.server.MessageHandlingServer.start",
    "وسلو_ميساجينج_سيرفير_ميساج_هاندلينج_سيرفير_ريسيت": "oslo_messaging.server.MessageHandlingServer.reset",
    "وسلو_ميساجينج_سيرفير_ميساجينج_سيرفير_خطأ": "oslo_messaging.server.MessagingServerError",
    "وسلو_ميساجينج_سيرفير_ورديريد": "oslo_messaging.server.ordered",
    "وسلو_ميساجينج_سيرفير_يكسيكوتور_حمّل_فيلور": "oslo_messaging.server.ExecutorLoadFailure",
    "وسلو_ميساجينج_سيرياليزير_جسون_بيلود_سيرياليزير": "oslo_messaging.serializer.JsonPayloadSerializer",
    "وسلو_ميساجينج_سيرياليزير_جسون_بيلود_سيرياليزير_سيرياليز_ينتيتي": "oslo_messaging.serializer.JsonPayloadSerializer.serialize_entity",
    "وسلو_ميساجينج_سيرياليزير_سيرياليزير": "oslo_messaging.serializer.Serializer",
    "وسلو_ميساجينج_سيرياليزير_سيرياليزير_ديسيرياليز_كونتيكست": "oslo_messaging.serializer.Serializer.deserialize_context",
    "وسلو_ميساجينج_سيرياليزير_سيرياليزير_ديسيرياليز_ينتيتي": "oslo_messaging.serializer.Serializer.deserialize_entity",
    "وسلو_ميساجينج_سيرياليزير_سيرياليزير_سيرياليز_كونتيكست": "oslo_messaging.serializer.Serializer.serialize_context",
    "وسلو_ميساجينج_سيرياليزير_سيرياليزير_سيرياليز_ينتيتي": "oslo_messaging.serializer.Serializer.serialize_entity",
    "وسلو_ميساجينج_سيرياليزير_نو_وب_سيرياليزير": "oslo_messaging.serializer.NoOpSerializer",
    "وسلو_ميساجينج_سيرياليزير_نو_وب_سيرياليزير_ديسيرياليز_كونتيكست": "oslo_messaging.serializer.NoOpSerializer.deserialize_context",
    "وسلو_ميساجينج_سيرياليزير_نو_وب_سيرياليزير_ديسيرياليز_ينتيتي": "oslo_messaging.serializer.NoOpSerializer.deserialize_entity",
    "وسلو_ميساجينج_سيرياليزير_نو_وب_سيرياليزير_سيرياليز_كونتيكست": "oslo_messaging.serializer.NoOpSerializer.serialize_context",
    "وسلو_ميساجينج_سيرياليزير_نو_وب_سيرياليزير_سيرياليز_ينتيتي": "oslo_messaging.serializer.NoOpSerializer.serialize_entity",
    "وسلو_ميساجينج_كونفيكستور_كونف_فيكستور": "oslo_messaging.conffixture.ConfFixture",
    "وسلو_ميساجينج_كونفيكستور_كونف_فيكستور_ضبط_وب": "oslo_messaging.conffixture.ConfFixture.setUp",
    "وسلو_ميساجينج_نوتيفي_ديسباتشير_باتش_نوتيفيكاتيون_ديسباتشير": "oslo_messaging.notify.dispatcher.BatchNotificationDispatcher",
    "وسلو_ميساجينج_نوتيفي_ديسباتشير_باتش_نوتيفيكاتيون_ديسباتشير_ديسباتش": "oslo_messaging.notify.dispatcher.BatchNotificationDispatcher.dispatch",
    "وسلو_ميساجينج_نوتيفي_ديسباتشير_نوتيفيكاتيون_ديسباتشير": "oslo_messaging.notify.dispatcher.NotificationDispatcher",
    "وسلو_ميساجينج_نوتيفي_ديسباتشير_نوتيفيكاتيون_ديسباتشير_ديسباتش": "oslo_messaging.notify.dispatcher.NotificationDispatcher.dispatch",
    "وسلو_ميساجينج_نوتيفي_ديسباتشير_نوتيفيكاتيون_نتيجة": "oslo_messaging.notify.dispatcher.NotificationResult",
    "وسلو_ميساجينج_نوتيفي_سجل_هاندلير_تسجيل_خطأ_نوتيفيكاتيون_هاندلير": "oslo_messaging.notify.log_handler.LoggingErrorNotificationHandler",
    "وسلو_ميساجينج_نوتيفي_سجل_هاندلير_تسجيل_خطأ_نوتيفيكاتيون_هاندلير_يميت": "oslo_messaging.notify.log_handler.LoggingErrorNotificationHandler.emit",
    "وسلو_ميساجينج_نوتيفي_صفّي_نوتيفيكاتيون_صفّي": "oslo_messaging.notify.filter.NotificationFilter",
    "وسلو_ميساجينج_نوتيفي_صفّي_نوتيفيكاتيون_صفّي_طابق": "oslo_messaging.notify.filter.NotificationFilter.match",
    "وسلو_ميساجينج_نوتيفي_لوجير_تسجيل_نوتيفيكاتيون_هاندلير": "oslo_messaging.notify.logger.LoggingNotificationHandler",
    "وسلو_ميساجينج_نوتيفي_لوجير_تسجيل_نوتيفيكاتيون_هاندلير_يميت": "oslo_messaging.notify.logger.LoggingNotificationHandler.emit",
    "وسلو_ميساجينج_نوتيفي_ليستينير_باتش_نوتيفيكاتيون_سيرفير": "oslo_messaging.notify.listener.BatchNotificationServer",
    "وسلو_ميساجينج_نوتيفي_ليستينير_جلب_باتش_نوتيفيكاتيون_ليستينير": "oslo_messaging.notify.listener.get_batch_notification_listener",
    "وسلو_ميساجينج_نوتيفي_ليستينير_جلب_نوتيفيكاتيون_ليستينير": "oslo_messaging.notify.listener.get_notification_listener",
    "وسلو_ميساجينج_نوتيفي_ليستينير_نوتيفيكاتيون_سيرفير": "oslo_messaging.notify.listener.NotificationServer",
    "وسلو_ميساجينج_نوتيفي_ليستينير_نوتيفيكاتيون_سيرفير_أساس": "oslo_messaging.notify.listener.NotificationServerBase",
    "وسلو_ميساجينج_نوتيفي_ميدليوار_ريكويست_نوتيفير": "oslo_messaging.notify.middleware.RequestNotifier",
    "وسلو_ميساجينج_نوتيفي_ميدليوار_ريكويست_نوتيفير_بروسيس_ريسبونس": "oslo_messaging.notify.middleware.RequestNotifier.process_response",
    "وسلو_ميساجينج_نوتيفي_ميدليوار_ريكويست_نوتيفير_بروسيس_ريكويست": "oslo_messaging.notify.middleware.RequestNotifier.process_request",
    "وسلو_ميساجينج_نوتيفي_ميدليوار_ريكويست_نوتيفير_فاكتوري": "oslo_messaging.notify.middleware.RequestNotifier.factory",
    "وسلو_ميساجينج_نوتيفي_ميدليوار_ريكويست_نوتيفير_ينفيرون_إلى_قاموس": "oslo_messaging.notify.middleware.RequestNotifier.environ_to_dict",
    "وسلو_ميساجينج_نوتيفي_ميدليوار_سجل_اند_يجنور_خطأ": "oslo_messaging.notify.middleware.log_and_ignore_error",
    "وسلو_ميساجينج_نوتيفي_ميساجينج_ميساجينج_V_2_دريفير": "oslo_messaging.notify.messaging.MessagingV2Driver",
    "وسلو_ميساجينج_نوتيفي_ميساجينج_ميساجينج_دريفير": "oslo_messaging.notify.messaging.MessagingDriver",
    "وسلو_ميساجينج_نوتيفي_ميساجينج_ميساجينج_دريفير_نوتيفي": "oslo_messaging.notify.messaging.MessagingDriver.notify",
    "وسلو_ميساجينج_نوتيفي_نوتيفير_جلب_نوتيفيكاتيون_ترانسبورت": "oslo_messaging.notify.notifier.get_notification_transport",
    "وسلو_ميساجينج_نوتيفي_نوتيفير_دريفير": "oslo_messaging.notify.notifier.Driver",
    "وسلو_ميساجينج_نوتيفي_نوتيفير_دريفير_نوتيفي": "oslo_messaging.notify.notifier.Driver.notify",
    "وسلو_ميساجينج_نوتيفي_نوتيفير_نوتيفير": "oslo_messaging.notify.notifier.Notifier",
    "وسلو_ميساجينج_نوتيفي_نوتيفير_نوتيفير_اوديت": "oslo_messaging.notify.notifier.Notifier.audit",
    "وسلو_ميساجينج_نوتيفي_نوتيفير_نوتيفير_بريبار": "oslo_messaging.notify.notifier.Notifier.prepare",
    "وسلو_ميساجينج_نوتيفي_نوتيفير_نوتيفير_خطأ": "oslo_messaging.notify.notifier.Notifier.error",
    "وسلو_ميساجينج_نوتيفي_نوتيفير_نوتيفير_ديبوج": "oslo_messaging.notify.notifier.Notifier.debug",
    "وسلو_ميساجينج_نوتيفي_نوتيفير_نوتيفير_عينة": "oslo_messaging.notify.notifier.Notifier.sample",
    "وسلو_ميساجينج_نوتيفي_نوتيفير_نوتيفير_كريتيكال": "oslo_messaging.notify.notifier.Notifier.critical",
    "وسلو_ميساجينج_نوتيفي_نوتيفير_نوتيفير_معلومات": "oslo_messaging.notify.notifier.Notifier.info",
    "وسلو_ميساجينج_نوتيفي_نوتيفير_نوتيفير_هل_ينابليد": "oslo_messaging.notify.notifier.Notifier.is_enabled",
    "وسلو_ميساجينج_نوتيفي_نوتيفير_نوتيفير_وارن": "oslo_messaging.notify.notifier.Notifier.warn",
    "وسلو_ميساجينج_نوتيفي_نوتيفير_نوتيفير_وارنينج": "oslo_messaging.notify.notifier.Notifier.warning",
    "وسلو_ميساجينج_هاكينج_تشيكس_أساس_AST_تشيكير": "oslo_messaging.hacking.checks.BaseASTChecker",
    "وسلو_ميساجينج_هاكينج_تشيكس_أساس_AST_تشيكير_أضف_خطأ": "oslo_messaging.hacking.checks.BaseASTChecker.add_error",
    "وسلو_ميساجينج_هاكينج_تشيكس_أساس_AST_تشيكير_شغّل": "oslo_messaging.hacking.checks.BaseASTChecker.run",
    "وسلو_ميساجينج_هاكينج_تشيكس_تشيك_فور_تسجيل_يسويس": "oslo_messaging.hacking.checks.CheckForLoggingIssues",
    "وسلو_ميساجينج_هاكينج_تشيكس_تشيك_فور_تسجيل_يسويس_جينيريك_فيسيت": "oslo_messaging.hacking.checks.CheckForLoggingIssues.generic_visit",
    "وسلو_ميساجينج_هاكينج_تشيكس_تشيك_فور_تسجيل_يسويس_فيسيت_استدعاء": "oslo_messaging.hacking.checks.CheckForLoggingIssues.visit_Call",
    "وسلو_ميساجينج_هاكينج_تشيكس_تشيك_فور_تسجيل_يسويس_فيسيت_اسيجن": "oslo_messaging.hacking.checks.CheckForLoggingIssues.visit_Assign",
    "وسلو_ميساجينج_هاكينج_تشيكس_تشيك_فور_تسجيل_يسويس_فيسيت_يمبورت": "oslo_messaging.hacking.checks.CheckForLoggingIssues.visit_Import",
    "وسلو_ميساجينج_هاكينج_تشيكس_تشيك_فور_تسجيل_يسويس_فيسيت_يمبورت_فروم": "oslo_messaging.hacking.checks.CheckForLoggingIssues.visit_ImportFrom",
    "وسلو_ميساجينج_وبتس_ضبط_ديفاولتس": "oslo_messaging.opts.set_defaults",
    "وسلو_ميساجينج_وبتس_قائمة_وبتس": "oslo_messaging.opts.list_opts",
    "وسلو_ميساجينج_يكسيبتيونس_كونفيجوراتيون_خطأ": "oslo_messaging.exceptions.ConfigurationError",
    "وسلو_ميساجينج_يكسيبتيونس_ميساج_ديليفيري_فيلور": "oslo_messaging.exceptions.MessageDeliveryFailure",
    "وسلو_ميساجينج_يكسيبتيونس_ميساج_ونديليفيرابل": "oslo_messaging.exceptions.MessageUndeliverable",
    "وسلو_ميساجينج_يكسيبتيونس_ميساجينج_استثناء": "oslo_messaging.exceptions.MessagingException",
    "وسلو_ميساجينج_يكسيبتيونس_ميساجينج_مهلة": "oslo_messaging.exceptions.MessagingTimeout",
    "وسلو_ميساجينج_يكسيبتيونس_ينفاليد_تارجيت": "oslo_messaging.exceptions.InvalidTarget",
}

OSLO_MESSAGING_CONSTS = {
    "وسلو_ميساجينج_سيرفير_افتراضي_LOG_AFTER": "oslo_messaging.server.DEFAULT_LOG_AFTER",
    "وسلو_ميساجينج_نوتيفي_ديسباتشير_نوتيفيكاتيون_نتيجة_ريكويوي": "oslo_messaging.notify.dispatcher.NotificationResult.REQUEUE",
    "وسلو_ميساجينج_نوتيفي_ديسباتشير_نوتيفيكاتيون_نتيجة_هاندليد": "oslo_messaging.notify.dispatcher.NotificationResult.HANDLED",
    "وسلو_ميساجينج_هاكينج_تشيكس_تشيك_فور_تسجيل_يسويس_DEBUG_CHECK_DESC": "oslo_messaging.hacking.checks.CheckForLoggingIssues.DEBUG_CHECK_DESC",
    "وسلو_ميساجينج_هاكينج_تشيكس_تشيك_فور_تسجيل_يسويس_LOG_مودوليس": "oslo_messaging.hacking.checks.CheckForLoggingIssues.LOG_MODULES",
    "وسلو_ميساجينج_هاكينج_تشيكس_تشيك_فور_تسجيل_يسويس_نونديبوج_CHECK_DESC": "oslo_messaging.hacking.checks.CheckForLoggingIssues.NONDEBUG_CHECK_DESC",
    "وسلو_ميساجينج_هاكينج_تشيكس_تشيك_فور_تسجيل_يسويس_يكسيس_هيلبير_CHECK_DESC": "oslo_messaging.hacking.checks.CheckForLoggingIssues.EXCESS_HELPER_CHECK_DESC",
}

IMPORT_MODULES = ['oslo_messaging', 'oslo_messaging.conffixture', 'oslo_messaging.dispatcher', 'oslo_messaging.exceptions', 'oslo_messaging.hacking.checks', 'oslo_messaging.notify.dispatcher', 'oslo_messaging.notify.filter', 'oslo_messaging.notify.listener', 'oslo_messaging.notify.log_handler', 'oslo_messaging.notify.logger', 'oslo_messaging.notify.messaging', 'oslo_messaging.notify.middleware', 'oslo_messaging.notify.notifier', 'oslo_messaging.opts', 'oslo_messaging.rpc.client', 'oslo_messaging.rpc.dispatcher', 'oslo_messaging.rpc.server', 'oslo_messaging.rpc.transport', 'oslo_messaging.serializer', 'oslo_messaging.server', 'oslo_messaging.target', 'oslo_messaging.transport']
IMPORT_CHECK = r"(?<![\w.])(?:oslo_messaging)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OSLO_MESSAGING_HELP = [
    "# oslo_messaging - مكتبة oslo_messaging للغة APL",
]

_OSLO_MESSAGING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oslo_messaging_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OSLO_MESSAGING_CONSTS:
        return OSLO_MESSAGING_CONSTS[word]
    if word in OSLO_MESSAGING_FUNCS:
        return OSLO_MESSAGING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OSLO_MESSAGING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OSLO_MESSAGING_TOKEN.sub(_oslo_messaging_replace, text)
