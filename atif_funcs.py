"""مولّد تلقائياً — مكتبة atif لـ APL.

مكتبة atif للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية atif، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ATIF_FUNCS = {
    "اتيف_اجينت_اجينت": "atif.agent.Agent",
    "اتيف_تراجيكتوري_تراجيكتوري": "atif.trajectory.Trajectory",
    "اتيف_تراجيكتوري_تراجيكتوري_إلى_جسون_قاموس": "atif.trajectory.Trajectory.to_json_dict",
    "اتيف_تراجيكتوري_تراجيكتوري_يملك_مولتيمودال_كونتينت": "atif.trajectory.Trajectory.has_multimodal_content",
    "اتيف_تول_استدعاء_تول_استدعاء": "atif.tool_call.ToolCall",
    "اتيف_ستيب_ستيب": "atif.step.Step",
    "اتيف_سوباجينت_تراجيكتوري_ريف_سوباجينت_تراجيكتوري_ريف": "atif.subagent_trajectory_ref.SubagentTrajectoryRef",
    "اتيف_فينال_ميتريكس_فينال_ميتريكس": "atif.final_metrics.FinalMetrics",
    "اتيف_كونتينت_اوديو_ساورك": "atif.content.AudioSource",
    "اتيف_كونتينت_كونتينت_جزء": "atif.content.ContentPart",
    "اتيف_كونتينت_يماج_ساورك": "atif.content.ImageSource",
    "اتيف_ميتريكس_ميتريكس": "atif.metrics.Metrics",
    "اتيف_وبسيرفاتيون_نتيجة_وبسيرفاتيون_نتيجة": "atif.observation_result.ObservationResult",
    "اتيف_وبسيرفاتيون_وبسيرفاتيون": "atif.observation.Observation",
}

ATIF_CONSTS = {
}

IMPORT_MODULES = ['atif', 'atif.agent', 'atif.content', 'atif.final_metrics', 'atif.metrics', 'atif.observation', 'atif.observation_result', 'atif.step', 'atif.subagent_trajectory_ref', 'atif.tool_call', 'atif.trajectory']
IMPORT_CHECK = r"(?<![\w.])(?:atif)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ATIF_HELP = [
    "# atif - مكتبة atif للغة APL",
]

_ATIF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _atif_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ATIF_CONSTS:
        return ATIF_CONSTS[word]
    if word in ATIF_FUNCS:
        return ATIF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ATIF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ATIF_TOKEN.sub(_atif_replace, text)
