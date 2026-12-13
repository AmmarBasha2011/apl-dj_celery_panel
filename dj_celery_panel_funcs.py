"""مولّد تلقائياً — مكتبة dj_celery_panel لـ APL.

مكتبة dj_celery_panel للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dj_celery_panel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJ_CELERY_PANEL_FUNCS = {
    "دج_سيليري_بانيل_ابس_دج_سيليري_بانيل_إعداد": "dj_celery_panel.apps.DjCeleryPanelConfig",
    "دج_سيليري_بانيل_سيليري_وتيلس_أساس_سيليري_مجرد_ينتيرفاك": "dj_celery_panel.celery_utils.base.CeleryAbstractInterface",
    "دج_سيليري_بانيل_سيليري_وتيلس_أساس_سيليري_مجرد_ينتيرفاك_جلب_باكيند_معلومات": "dj_celery_panel.celery_utils.base.CeleryAbstractInterface.get_backend_info",
    "دج_سيليري_بانيل_سيليري_وتيلس_بيريوديك_تاسكس_بيريوديك_تاسك_قائمة_باج": "dj_celery_panel.celery_utils.periodic_tasks.PeriodicTaskListPage",
    "دج_سيليري_بانيل_سيليري_وتيلس_بيريوديك_تاسكس_سيليري_بيريوديك_تاسكس_إعداد_باكيند": "dj_celery_panel.celery_utils.periodic_tasks.CeleryPeriodicTasksConfigBackend",
    "دج_سيليري_بانيل_سيليري_وتيلس_بيريوديك_تاسكس_سيليري_بيريوديك_تاسكس_إعداد_باكيند_جلب_بيريوديك_تاسكس": "dj_celery_panel.celery_utils.periodic_tasks.CeleryPeriodicTasksConfigBackend.get_periodic_tasks",
    "دج_سيليري_بانيل_سيليري_وتيلس_بيريوديك_تاسكس_سيليري_بيريوديك_تاسكس_دجانجو_سيليري_بيت_باكيند": "dj_celery_panel.celery_utils.periodic_tasks.CeleryPeriodicTasksDjangoCeleryBeatBackend",
    "دج_سيليري_بانيل_سيليري_وتيلس_بيريوديك_تاسكس_سيليري_بيريوديك_تاسكس_دجانجو_سيليري_بيت_باكيند_جلب_بيريوديك_تاسكس": "dj_celery_panel.celery_utils.periodic_tasks.CeleryPeriodicTasksDjangoCeleryBeatBackend.get_periodic_tasks",
    "دج_سيليري_بانيل_سيليري_وتيلس_بيريوديك_تاسكس_سيليري_بيريوديك_تاسكس_ينتيرفاك": "dj_celery_panel.celery_utils.periodic_tasks.CeleryPeriodicTasksInterface",
    "دج_سيليري_بانيل_سيليري_وتيلس_بيريوديك_تاسكس_سيليري_بيريوديك_تاسكس_ينتيرفاك_جلب_بيريوديك_تاسكس": "dj_celery_panel.celery_utils.periodic_tasks.CeleryPeriodicTasksInterface.get_periodic_tasks",
    "دج_سيليري_بانيل_سيليري_وتيلس_تاسكس_تاسك_ديتيل_باج": "dj_celery_panel.celery_utils.tasks.TaskDetailPage",
    "دج_سيليري_بانيل_سيليري_وتيلس_تاسكس_تاسك_قائمة_باج": "dj_celery_panel.celery_utils.tasks.TaskListPage",
    "دج_سيليري_بانيل_سيليري_وتيلس_تاسكس_سيليري_تاسكس_دجانجو_سيليري_ريسولتس_باكيند": "dj_celery_panel.celery_utils.tasks.CeleryTasksDjangoCeleryResultsBackend",
    "دج_سيليري_بانيل_سيليري_وتيلس_تاسكس_سيليري_تاسكس_دجانجو_سيليري_ريسولتس_باكيند_جلب_تاسك_ديتيل": "dj_celery_panel.celery_utils.tasks.CeleryTasksDjangoCeleryResultsBackend.get_task_detail",
    "دج_سيليري_بانيل_سيليري_وتيلس_تاسكس_سيليري_تاسكس_دجانجو_سيليري_ريسولتس_باكيند_جلب_تاسكس": "dj_celery_panel.celery_utils.tasks.CeleryTasksDjangoCeleryResultsBackend.get_tasks",
    "دج_سيليري_بانيل_سيليري_وتيلس_تاسكس_سيليري_تاسكس_ينتيرفاك": "dj_celery_panel.celery_utils.tasks.CeleryTasksInterface",
    "دج_سيليري_بانيل_سيليري_وتيلس_تاسكس_سيليري_تاسكس_ينتيرفاك_جلب_افتراضي_صفّي": "dj_celery_panel.celery_utils.tasks.CeleryTasksInterface.get_default_filter",
    "دج_سيليري_بانيل_سيليري_وتيلس_تاسكس_سيليري_تاسكس_ينتيرفاك_جلب_افيلابل_فيلتيرس": "dj_celery_panel.celery_utils.tasks.CeleryTasksInterface.get_available_filters",
    "دج_سيليري_بانيل_سيليري_وتيلس_تاسكس_سيليري_تاسكس_ينتيرفاك_جلب_تاسك_ديتيل": "dj_celery_panel.celery_utils.tasks.CeleryTasksInterface.get_task_detail",
    "دج_سيليري_بانيل_سيليري_وتيلس_تاسكس_سيليري_تاسكس_ينتيرفاك_جلب_تاسكس": "dj_celery_panel.celery_utils.tasks.CeleryTasksInterface.get_tasks",
    "دج_سيليري_بانيل_سيليري_وتيلس_تاسكس_سيليري_تاسكس_ينسبيكت_باكيند": "dj_celery_panel.celery_utils.tasks.CeleryTasksInspectBackend",
    "دج_سيليري_بانيل_سيليري_وتيلس_تاسكس_سيليري_تاسكس_ينسبيكت_باكيند_جلب_تاسك_ديتيل": "dj_celery_panel.celery_utils.tasks.CeleryTasksInspectBackend.get_task_detail",
    "دج_سيليري_بانيل_سيليري_وتيلس_تاسكس_سيليري_تاسكس_ينسبيكت_باكيند_جلب_تاسكس": "dj_celery_panel.celery_utils.tasks.CeleryTasksInspectBackend.get_tasks",
    "دج_سيليري_بانيل_سيليري_وتيلس_كويويس_سيليري_كويويس_ينتيرفاك": "dj_celery_panel.celery_utils.queues.CeleryQueuesInterface",
    "دج_سيليري_بانيل_سيليري_وتيلس_كويويس_سيليري_كويويس_ينتيرفاك_جلب_كويوي_ديتيل": "dj_celery_panel.celery_utils.queues.CeleryQueuesInterface.get_queue_detail",
    "دج_سيليري_بانيل_سيليري_وتيلس_كويويس_سيليري_كويويس_ينتيرفاك_جلب_كويويس": "dj_celery_panel.celery_utils.queues.CeleryQueuesInterface.get_queues",
    "دج_سيليري_بانيل_سيليري_وتيلس_كويويس_سيليري_كويويس_ينسبيكت_باكيند": "dj_celery_panel.celery_utils.queues.CeleryQueuesInspectBackend",
    "دج_سيليري_بانيل_سيليري_وتيلس_كويويس_سيليري_كويويس_ينسبيكت_باكيند_جلب_كويوي_ديتيل": "dj_celery_panel.celery_utils.queues.CeleryQueuesInspectBackend.get_queue_detail",
    "دج_سيليري_بانيل_سيليري_وتيلس_كويويس_سيليري_كويويس_ينسبيكت_باكيند_جلب_كويويس": "dj_celery_panel.celery_utils.queues.CeleryQueuesInspectBackend.get_queues",
    "دج_سيليري_بانيل_سيليري_وتيلس_كويويس_كويوي_ديتيل_باج": "dj_celery_panel.celery_utils.queues.QueueDetailPage",
    "دج_سيليري_بانيل_سيليري_وتيلس_كويويس_كويوي_قائمة_باج": "dj_celery_panel.celery_utils.queues.QueueListPage",
    "دج_سيليري_بانيل_سيليري_وتيلس_وركيرس_سيليري_وركيرس_ينتيرفاك": "dj_celery_panel.celery_utils.workers.CeleryWorkersInterface",
    "دج_سيليري_بانيل_سيليري_وتيلس_وركيرس_سيليري_وركيرس_ينتيرفاك_جلب_وركير_ديتيل": "dj_celery_panel.celery_utils.workers.CeleryWorkersInterface.get_worker_detail",
    "دج_سيليري_بانيل_سيليري_وتيلس_وركيرس_سيليري_وركيرس_ينتيرفاك_جلب_وركيرس": "dj_celery_panel.celery_utils.workers.CeleryWorkersInterface.get_workers",
    "دج_سيليري_بانيل_سيليري_وتيلس_وركيرس_سيليري_وركيرس_ينسبيكت_باكيند": "dj_celery_panel.celery_utils.workers.CeleryWorkersInspectBackend",
    "دج_سيليري_بانيل_سيليري_وتيلس_وركيرس_سيليري_وركيرس_ينسبيكت_باكيند_جلب_وركير_ديتيل": "dj_celery_panel.celery_utils.workers.CeleryWorkersInspectBackend.get_worker_detail",
    "دج_سيليري_بانيل_سيليري_وتيلس_وركيرس_سيليري_وركيرس_ينسبيكت_باكيند_جلب_وركيرس": "dj_celery_panel.celery_utils.workers.CeleryWorkersInspectBackend.get_workers",
    "دج_سيليري_بانيل_سيليري_وتيلس_وركيرس_وركير_ديتيل_باج": "dj_celery_panel.celery_utils.workers.WorkerDetailPage",
    "دج_سيليري_بانيل_سيليري_وتيلس_وركيرس_وركير_قائمة_باج": "dj_celery_panel.celery_utils.workers.WorkerListPage",
    "دج_سيليري_بانيل_سيليري_وتيلس_ينسبيكتور_سيليري_ينسبيكتور": "dj_celery_panel.celery_utils.inspector.CeleryInspector",
    "دج_سيليري_بانيل_سيليري_وتيلس_ينسبيكتور_سيليري_ينسبيكتور_جلب_اكتيف_تاسكس": "dj_celery_panel.celery_utils.inspector.CeleryInspector.get_active_tasks",
    "دج_سيليري_بانيل_سيليري_وتيلس_ينسبيكتور_سيليري_ينسبيكتور_جلب_بيريوديك_تاسكس": "dj_celery_panel.celery_utils.inspector.CeleryInspector.get_periodic_tasks",
    "دج_سيليري_بانيل_سيليري_وتيلس_ينسبيكتور_سيليري_ينسبيكتور_جلب_تاسك_ستاتوس": "dj_celery_panel.celery_utils.inspector.CeleryInspector.get_task_status",
    "دج_سيليري_بانيل_سيليري_وتيلس_ينسبيكتور_سيليري_ينسبيكتور_جلب_تاسك_هيستوري": "dj_celery_panel.celery_utils.inspector.CeleryInspector.get_task_history",
    "دج_سيليري_بانيل_سيليري_وتيلس_ينسبيكتور_سيليري_ينسبيكتور_جلب_ريجيستيريد_تاسكس": "dj_celery_panel.celery_utils.inspector.CeleryInspector.get_registered_tasks",
    "دج_سيليري_بانيل_سيليري_وتيلس_ينسبيكتور_سيليري_ينسبيكتور_جلب_ستاتوس": "dj_celery_panel.celery_utils.inspector.CeleryInspector.get_status",
    "دج_سيليري_بانيل_سيليري_وتيلس_ينسبيكتور_سيليري_ينسبيكتور_جلب_ستشيدوليد_تاسكس": "dj_celery_panel.celery_utils.inspector.CeleryInspector.get_scheduled_tasks",
    "دج_سيليري_بانيل_سيليري_وتيلس_ينسبيكتور_سيليري_ينسبيكتور_جلب_كونفيجوراتيون_معلومات": "dj_celery_panel.celery_utils.inspector.CeleryInspector.get_configuration_info",
    "دج_سيليري_بانيل_سيليري_وتيلس_ينسبيكتور_سيليري_ينسبيكتور_جلب_كويويس": "dj_celery_panel.celery_utils.inspector.CeleryInspector.get_queues",
    "دج_سيليري_بانيل_سيليري_وتيلس_ينسبيكتور_سيليري_ينسبيكتور_جلب_وركيرس": "dj_celery_panel.celery_utils.inspector.CeleryInspector.get_workers",
    "دج_سيليري_بانيل_سيليري_وتيلس_ينسبيكتور_فورمات_نتيجة_ينتهي": "dj_celery_panel.celery_utils.inspector.format_result_expires",
    "دج_سيليري_بانيل_سيليري_وتيلس_ينسبيكتور_كلاسيفي_بروكير_نوع": "dj_celery_panel.celery_utils.inspector.classify_broker_type",
    "دج_سيليري_بانيل_سيليري_وتيلس_ينسبيكتور_كلاسيفي_نتيجة_باكيند_نوع": "dj_celery_panel.celery_utils.inspector.classify_result_backend_type",
}

DJ_CELERY_PANEL_CONSTS = {
    "دج_سيليري_بانيل_سيليري_وتيلس_بيريوديك_تاسكس_سيليري_بيريوديك_تاسكس_إعداد_باكيند_DATA_ساورك": "dj_celery_panel.celery_utils.periodic_tasks.CeleryPeriodicTasksConfigBackend.DATA_SOURCE",
    "دج_سيليري_بانيل_سيليري_وتيلس_بيريوديك_تاسكس_سيليري_بيريوديك_تاسكس_إعداد_باكيند_باكيند_ديسكريبتيون": "dj_celery_panel.celery_utils.periodic_tasks.CeleryPeriodicTasksConfigBackend.BACKEND_DESCRIPTION",
    "دج_سيليري_بانيل_سيليري_وتيلس_بيريوديك_تاسكس_سيليري_بيريوديك_تاسكس_دجانجو_سيليري_بيت_باكيند_DATA_ساورك": "dj_celery_panel.celery_utils.periodic_tasks.CeleryPeriodicTasksDjangoCeleryBeatBackend.DATA_SOURCE",
    "دج_سيليري_بانيل_سيليري_وتيلس_بيريوديك_تاسكس_سيليري_بيريوديك_تاسكس_دجانجو_سيليري_بيت_باكيند_باكيند_ديسكريبتيون": "dj_celery_panel.celery_utils.periodic_tasks.CeleryPeriodicTasksDjangoCeleryBeatBackend.BACKEND_DESCRIPTION",
    "دج_سيليري_بانيل_سيليري_وتيلس_بيريوديك_تاسكس_سيليري_بيريوديك_تاسكس_ينتيرفاك_افتراضي_باكيند": "dj_celery_panel.celery_utils.periodic_tasks.CeleryPeriodicTasksInterface.DEFAULT_BACKEND",
    "دج_سيليري_بانيل_سيليري_وتيلس_بيريوديك_تاسكس_سيليري_بيريوديك_تاسكس_ينتيرفاك_باكيند_KEY": "dj_celery_panel.celery_utils.periodic_tasks.CeleryPeriodicTasksInterface.BACKEND_KEY",
    "دج_سيليري_بانيل_سيليري_وتيلس_تاسكس_سيليري_تاسكس_دجانجو_سيليري_ريسولتس_باكيند_DATA_ساورك": "dj_celery_panel.celery_utils.tasks.CeleryTasksDjangoCeleryResultsBackend.DATA_SOURCE",
    "دج_سيليري_بانيل_سيليري_وتيلس_تاسكس_سيليري_تاسكس_دجانجو_سيليري_ريسولتس_باكيند_باكيند_ديسكريبتيون": "dj_celery_panel.celery_utils.tasks.CeleryTasksDjangoCeleryResultsBackend.BACKEND_DESCRIPTION",
    "دج_سيليري_بانيل_سيليري_وتيلس_تاسكس_سيليري_تاسكس_ينتيرفاك_افتراضي_باكيند": "dj_celery_panel.celery_utils.tasks.CeleryTasksInterface.DEFAULT_BACKEND",
    "دج_سيليري_بانيل_سيليري_وتيلس_تاسكس_سيليري_تاسكس_ينتيرفاك_باكيند_KEY": "dj_celery_panel.celery_utils.tasks.CeleryTasksInterface.BACKEND_KEY",
    "دج_سيليري_بانيل_سيليري_وتيلس_تاسكس_سيليري_تاسكس_ينسبيكت_باكيند_DATA_ساورك": "dj_celery_panel.celery_utils.tasks.CeleryTasksInspectBackend.DATA_SOURCE",
    "دج_سيليري_بانيل_سيليري_وتيلس_تاسكس_سيليري_تاسكس_ينسبيكت_باكيند_افتراضي_صفّي": "dj_celery_panel.celery_utils.tasks.CeleryTasksInspectBackend.DEFAULT_FILTER",
    "دج_سيليري_بانيل_سيليري_وتيلس_تاسكس_سيليري_تاسكس_ينسبيكت_باكيند_باكيند_ديسكريبتيون": "dj_celery_panel.celery_utils.tasks.CeleryTasksInspectBackend.BACKEND_DESCRIPTION",
    "دج_سيليري_بانيل_سيليري_وتيلس_كويويس_سيليري_كويويس_ينتيرفاك_افتراضي_باكيند": "dj_celery_panel.celery_utils.queues.CeleryQueuesInterface.DEFAULT_BACKEND",
    "دج_سيليري_بانيل_سيليري_وتيلس_كويويس_سيليري_كويويس_ينتيرفاك_باكيند_KEY": "dj_celery_panel.celery_utils.queues.CeleryQueuesInterface.BACKEND_KEY",
    "دج_سيليري_بانيل_سيليري_وتيلس_كويويس_سيليري_كويويس_ينسبيكت_باكيند_DATA_ساورك": "dj_celery_panel.celery_utils.queues.CeleryQueuesInspectBackend.DATA_SOURCE",
    "دج_سيليري_بانيل_سيليري_وتيلس_كويويس_سيليري_كويويس_ينسبيكت_باكيند_باكيند_ديسكريبتيون": "dj_celery_panel.celery_utils.queues.CeleryQueuesInspectBackend.BACKEND_DESCRIPTION",
    "دج_سيليري_بانيل_سيليري_وتيلس_وركيرس_سيليري_وركيرس_ينتيرفاك_افتراضي_باكيند": "dj_celery_panel.celery_utils.workers.CeleryWorkersInterface.DEFAULT_BACKEND",
    "دج_سيليري_بانيل_سيليري_وتيلس_وركيرس_سيليري_وركيرس_ينتيرفاك_باكيند_KEY": "dj_celery_panel.celery_utils.workers.CeleryWorkersInterface.BACKEND_KEY",
    "دج_سيليري_بانيل_سيليري_وتيلس_وركيرس_سيليري_وركيرس_ينسبيكت_باكيند_DATA_ساورك": "dj_celery_panel.celery_utils.workers.CeleryWorkersInspectBackend.DATA_SOURCE",
    "دج_سيليري_بانيل_سيليري_وتيلس_وركيرس_سيليري_وركيرس_ينسبيكت_باكيند_باكيند_ديسكريبتيون": "dj_celery_panel.celery_utils.workers.CeleryWorkersInspectBackend.BACKEND_DESCRIPTION",
}

IMPORT_MODULES = ['dj_celery_panel', 'dj_celery_panel.apps', 'dj_celery_panel.celery_utils.base', 'dj_celery_panel.celery_utils.inspector', 'dj_celery_panel.celery_utils.periodic_tasks', 'dj_celery_panel.celery_utils.queues', 'dj_celery_panel.celery_utils.tasks', 'dj_celery_panel.celery_utils.workers']
IMPORT_CHECK = r"(?<![\w.])(?:dj_celery_panel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJ_CELERY_PANEL_HELP = [
    "# dj_celery_panel - مكتبة dj_celery_panel للغة APL",
]

_DJ_CELERY_PANEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dj_celery_panel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJ_CELERY_PANEL_CONSTS:
        return DJ_CELERY_PANEL_CONSTS[word]
    if word in DJ_CELERY_PANEL_FUNCS:
        return DJ_CELERY_PANEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJ_CELERY_PANEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJ_CELERY_PANEL_TOKEN.sub(_dj_celery_panel_replace, text)
