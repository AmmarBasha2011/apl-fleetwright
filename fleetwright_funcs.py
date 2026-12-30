"""مولّد تلقائياً — مكتبة fleetwright لـ APL.

مكتبة fleetwright للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fleetwright، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLEETWRIGHT_FUNCS = {
    "مكتبة_إعداد_ابلي": "fleetwright.config.apply",
    "مكتبة_إعداد_حمّل": "fleetwright.config.load",
    "مكتبة_إعداد_ونيتس_فور": "fleetwright.config.units_for",
    "مكتبة_داشبورد_باج": "fleetwright.dashboard.page",
    "مكتبة_داشبورد_جديد_توكين": "fleetwright.dashboard.new_token",
    "مكتبة_داشبورد_سنابشوت": "fleetwright.dashboard.snapshot",
    "مكتبة_داشبورد_سيرف": "fleetwright.dashboard.serve",
    "مكتبة_ديمو_مين": "fleetwright.demo.main",
    "مكتبة_سكيل_نص": "fleetwright.skill_text",
    "مكتبة_شاب_بارس": "fleetwright.shape.parse",
    "مكتبة_شاب_تشيك": "fleetwright.shape.check",
    "مكتبة_شاب_ديسكريب": "fleetwright.shape.describe",
    "مكتبة_كلي_بويلد_بارسير": "fleetwright.cli.build_parser",
    "مكتبة_كلي_ريسولف_دب": "fleetwright.cli.resolve_db",
    "مكتبة_كلي_مين": "fleetwright.cli.main",
    "مكتبة_ليسيس_أضف": "fleetwright.leases.add",
    "مكتبة_ليسيس_إحصاءات": "fleetwright.leases.stats",
    "مكتبة_ليسيس_إعادة_محاولة": "fleetwright.leases.retry",
    "مكتبة_ليسيس_اوتستاندينج": "fleetwright.leases.outstanding",
    "مكتبة_ليسيس_باكوب": "fleetwright.leases.backup",
    "مكتبة_ليسيس_بدء_شغّل": "fleetwright.leases.start_run",
    "مكتبة_ليسيس_بروجريس": "fleetwright.leases.progress",
    "مكتبة_ليسيس_بريف_فور": "fleetwright.leases.brief_for",
    "مكتبة_ليسيس_تكرار_ريسولتس": "fleetwright.leases.iter_results",
    "مكتبة_ليسيس_تيميلين": "fleetwright.leases.timeline",
    "مكتبة_ليسيس_ثيس_وركير": "fleetwright.leases.this_worker",
    "مكتبة_ليسيس_جراف": "fleetwright.leases.graph",
    "مكتبة_ليسيس_حالة": "fleetwright.leases.state",
    "مكتبة_ليسيس_ديفين": "fleetwright.leases.define",
    "مكتبة_ليسيس_رونس": "fleetwright.leases.runs",
    "مكتبة_ليسيس_ريجيستير_سكيل": "fleetwright.leases.register_skill",
    "مكتبة_ليسيس_ريسولتس": "fleetwright.leases.results",
    "مكتبة_ليسيس_ريسولف_سكيلس": "fleetwright.leases.resolve_skills",
    "مكتبة_ليسيس_ريكليم": "fleetwright.leases.reclaim",
    "مكتبة_ليسيس_ريليس": "fleetwright.leases.release",
    "مكتبة_ليسيس_سبيك": "fleetwright.leases.spec",
    "مكتبة_ليسيس_سكيلس": "fleetwright.leases.skills",
    "مكتبة_ليسيس_شغّل": "fleetwright.leases.run",
    "مكتبة_ليسيس_فلو": "fleetwright.leases.flow",
    "مكتبة_ليسيس_فيل": "fleetwright.leases.fail",
    "مكتبة_ليسيس_فيلوريس": "fleetwright.leases.failures",
    "مكتبة_ليسيس_فينيش": "fleetwright.leases.finish",
    "مكتبة_ليسيس_كانسيل": "fleetwright.leases.cancel",
    "مكتبة_ليسيس_كليم": "fleetwright.leases.claim",
    "مكتبة_ليسيس_كونيكت": "fleetwright.leases.connect",
    "مكتبة_ليسيس_كونيكت_ريدونلي": "fleetwright.leases.connect_readonly",
    "مكتبة_ليسيس_كيند_ديجيست": "fleetwright.leases.kind_digest",
    "مكتبة_ليسيس_كيند_فيرسيونس": "fleetwright.leases.kind_versions",
    "مكتبة_ليسيس_ليسيد": "fleetwright.leases.leased",
    "مكتبة_ليسيس_لينيج": "fleetwright.leases.lineage",
    "مكتبة_ليسيس_هيرتبيت": "fleetwright.leases.heartbeat",
    "مكتبة_ليسيس_وركير_برومبت": "fleetwright.leases.worker_prompt",
    "مكتبة_ليسيس_ونيت": "fleetwright.leases.Unit",
    "مكتبة_ليسيس_ونيت_بريف": "fleetwright.leases.Unit.brief",
    "مكتبة_ليسيس_ونيت_يد": "fleetwright.leases.unit_id",
    "مكتبة_ليسيس_ونيتس": "fleetwright.leases.units",
    "مكتبة_مكب_سيرفير": "fleetwright.mcp.Server",
    "مكتبة_مكب_سيرفير_أضف_جوبس": "fleetwright.mcp.Server.add_jobs",
    "مكتبة_مكب_سيرفير_بدء_شغّل": "fleetwright.mcp.Server.start_run",
    "مكتبة_مكب_سيرفير_بروجيكت_حالة": "fleetwright.mcp.Server.project_state",
    "مكتبة_مكب_سيرفير_جوب_ريسولتس": "fleetwright.mcp.Server.job_results",
    "مكتبة_مكب_سيرفير_جوب_ستاتوس": "fleetwright.mcp.Server.job_status",
    "مكتبة_مكب_سيرفير_ديفين_كيند": "fleetwright.mcp.Server.define_kind",
    "مكتبة_مكب_سيرفير_ريجيستير_سكيل": "fleetwright.mcp.Server.register_skill",
    "مكتبة_مكب_سيرفير_ريليس_جوب": "fleetwright.mcp.Server.release_job",
    "مكتبة_مكب_سيرفير_سيرف": "fleetwright.mcp.Server.serve",
    "مكتبة_مكب_سيرفير_فيل_جوب": "fleetwright.mcp.Server.fail_job",
    "مكتبة_مكب_سيرفير_فينيش_جوب": "fleetwright.mcp.Server.finish_job",
    "مكتبة_مكب_سيرفير_قائمة_رونس": "fleetwright.mcp.Server.list_runs",
    "مكتبة_مكب_سيرفير_قائمة_سكيلس": "fleetwright.mcp.Server.list_skills",
    "مكتبة_مكب_سيرفير_كليم_جوب": "fleetwright.mcp.Server.claim_job",
    "مكتبة_مكب_سيرفير_هاندل": "fleetwright.mcp.Server.handle",
    "مكتبة_مكب_سيرفير_هيرتبيت_جوب": "fleetwright.mcp.Server.heartbeat_job",
    "مكتبة_مكب_سيرفير_وركير_برومبت": "fleetwright.mcp.Server.worker_prompt",
}

FLEETWRIGHT_CONSTS = {
    "مكتبة_ANY": "fleetwright.ANY",
    "مكتبة_DONE": "fleetwright.DONE",
    "مكتبة_MAX_محاولات": "fleetwright.MAX_ATTEMPTS",
    "مكتبة_OPEN": "fleetwright.OPEN",
    "مكتبة_إعداد_يكسامبل": "fleetwright.config.EXAMPLE",
    "مكتبة_افتراضي_LEASE": "fleetwright.DEFAULT_LEASE",
    "مكتبة_داشبورد_MIN_TOKEN": "fleetwright.dashboard.MIN_TOKEN",
    "مكتبة_داشبورد_PAGE": "fleetwright.dashboard.PAGE",
    "مكتبة_داشبورد_باليت": "fleetwright.dashboard.PALETTE",
    "مكتبة_داشبورد_سيسيون_ثوانٍ": "fleetwright.dashboard.SESSION_SECONDS",
    "مكتبة_داشبورد_كوكي": "fleetwright.dashboard.COOKIE",
    "مكتبة_داشبورد_لوكاوت_AFTER": "fleetwright.dashboard.LOCKOUT_AFTER",
    "مكتبة_داشبورد_لوكاوت_نافذة": "fleetwright.dashboard.LOCKOUT_WINDOW",
    "مكتبة_فيليد": "fleetwright.FAILED",
    "مكتبة_كانسيليد": "fleetwright.CANCELLED",
    "مكتبة_كلي_DB_ENV": "fleetwright.cli.DB_ENV",
    "مكتبة_كلي_فارياديك": "fleetwright.cli._VARIADIC",
    "مكتبة_ليسيد": "fleetwright.LEASED",
    "مكتبة_ليسيس_ANY": "fleetwright.leases.ANY",
    "مكتبة_ليسيس_DONE": "fleetwright.leases.DONE",
    "مكتبة_ليسيس_MAX_محاولات": "fleetwright.leases.MAX_ATTEMPTS",
    "مكتبة_ليسيس_OPEN": "fleetwright.leases.OPEN",
    "مكتبة_ليسيس_افتراضي_LEASE": "fleetwright.leases.DEFAULT_LEASE",
    "مكتبة_ليسيس_ستشيما": "fleetwright.leases.SCHEMA",
    "مكتبة_ليسيس_فيليد": "fleetwright.leases.FAILED",
    "مكتبة_ليسيس_كانسيليد": "fleetwright.leases.CANCELLED",
    "مكتبة_ليسيس_ليسيد_2": "fleetwright.leases.LEASED",
    "مكتبة_ليسيس_وركير_برومبت_2": "fleetwright.leases.WORKER_PROMPT",
    "مكتبة_ليسيس_ينديكسيس": "fleetwright.leases.INDEXES",
    "مكتبة_مكب_بروتوكول": "fleetwright.mcp.PROTOCOL",
    "مكتبة_مكب_سبوكين": "fleetwright.mcp.SPOKEN",
}

IMPORT_MODULES = ['fleetwright', 'fleetwright.cli', 'fleetwright.config', 'fleetwright.dashboard', 'fleetwright.demo', 'fleetwright.leases', 'fleetwright.mcp', 'fleetwright.shape']
IMPORT_CHECK = r"(?<![\w.])(?:fleetwright)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLEETWRIGHT_HELP = [
    "# fleetwright - مكتبة fleetwright للغة APL",
]

_FLEETWRIGHT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fleetwright_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLEETWRIGHT_CONSTS:
        return FLEETWRIGHT_CONSTS[word]
    if word in FLEETWRIGHT_FUNCS:
        return FLEETWRIGHT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLEETWRIGHT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLEETWRIGHT_TOKEN.sub(_fleetwright_replace, text)
