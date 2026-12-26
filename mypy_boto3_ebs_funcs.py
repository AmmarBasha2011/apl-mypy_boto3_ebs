"""مولّد تلقائياً — مكتبة mypy_boto3_ebs لـ APL.

مكتبة mypy_boto3_ebs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mypy_boto3_ebs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MYPY_BOTO3_EBS_FUNCS = {
    "مكتبة_كلينت_EBS_كلينت": "mypy_boto3_ebs.client.EBSClient",
    "مكتبة_كلينت_EBS_كلينت_بدء_سنابشوت": "mypy_boto3_ebs.client.EBSClient.start_snapshot",
    "مكتبة_كلينت_EBS_كلينت_بوت_سنابشوت_بلوك": "mypy_boto3_ebs.client.EBSClient.put_snapshot_block",
    "مكتبة_كلينت_EBS_كلينت_جلب_سنابشوت_بلوك": "mypy_boto3_ebs.client.EBSClient.get_snapshot_block",
    "مكتبة_كلينت_EBS_كلينت_جينيرات_بريسيجنيد_ورل": "mypy_boto3_ebs.client.EBSClient.generate_presigned_url",
    "مكتبة_كلينت_EBS_كلينت_قائمة_تشانجيد_بلوكس": "mypy_boto3_ebs.client.EBSClient.list_changed_blocks",
    "مكتبة_كلينت_EBS_كلينت_قائمة_سنابشوت_بلوكس": "mypy_boto3_ebs.client.EBSClient.list_snapshot_blocks",
    "مكتبة_كلينت_EBS_كلينت_كان_باجينات": "mypy_boto3_ebs.client.EBSClient.can_paginate",
    "مكتبة_كلينت_EBS_كلينت_كومبليت_سنابشوت": "mypy_boto3_ebs.client.EBSClient.complete_snapshot",
    "مكتبة_كلينت_يكسيبتيونس": "mypy_boto3_ebs.client.Exceptions",
    "مكتبة_نوع_ديفس_بدء_سنابشوت_ريسبونس_نوع_ديف": "mypy_boto3_ebs.type_defs.StartSnapshotResponseTypeDef",
    "مكتبة_نوع_ديفس_بدء_سنابشوت_ريكويست_نوع_ديف": "mypy_boto3_ebs.type_defs.StartSnapshotRequestTypeDef",
    "مكتبة_نوع_ديفس_بلوك_نوع_ديف": "mypy_boto3_ebs.type_defs.BlockTypeDef",
    "مكتبة_نوع_ديفس_بوت_سنابشوت_بلوك_ريسبونس_نوع_ديف": "mypy_boto3_ebs.type_defs.PutSnapshotBlockResponseTypeDef",
    "مكتبة_نوع_ديفس_بوت_سنابشوت_بلوك_ريكويست_نوع_ديف": "mypy_boto3_ebs.type_defs.PutSnapshotBlockRequestTypeDef",
    "مكتبة_نوع_ديفس_تاج_نوع_ديف": "mypy_boto3_ebs.type_defs.TagTypeDef",
    "مكتبة_نوع_ديفس_تشانجيد_بلوك_نوع_ديف": "mypy_boto3_ebs.type_defs.ChangedBlockTypeDef",
    "مكتبة_نوع_ديفس_جلب_سنابشوت_بلوك_ريسبونس_نوع_ديف": "mypy_boto3_ebs.type_defs.GetSnapshotBlockResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_سنابشوت_بلوك_ريكويست_نوع_ديف": "mypy_boto3_ebs.type_defs.GetSnapshotBlockRequestTypeDef",
    "مكتبة_نوع_ديفس_ريسبونس_ميتاداتا_نوع_ديف": "mypy_boto3_ebs.type_defs.ResponseMetadataTypeDef",
    "مكتبة_نوع_ديفس_قائمة_تشانجيد_بلوكس_ريسبونس_نوع_ديف": "mypy_boto3_ebs.type_defs.ListChangedBlocksResponseTypeDef",
    "مكتبة_نوع_ديفس_قائمة_تشانجيد_بلوكس_ريكويست_نوع_ديف": "mypy_boto3_ebs.type_defs.ListChangedBlocksRequestTypeDef",
    "مكتبة_نوع_ديفس_قائمة_سنابشوت_بلوكس_ريسبونس_نوع_ديف": "mypy_boto3_ebs.type_defs.ListSnapshotBlocksResponseTypeDef",
    "مكتبة_نوع_ديفس_قائمة_سنابشوت_بلوكس_ريكويست_نوع_ديف": "mypy_boto3_ebs.type_defs.ListSnapshotBlocksRequestTypeDef",
    "مكتبة_نوع_ديفس_كومبليت_سنابشوت_ريسبونس_نوع_ديف": "mypy_boto3_ebs.type_defs.CompleteSnapshotResponseTypeDef",
    "مكتبة_نوع_ديفس_كومبليت_سنابشوت_ريكويست_نوع_ديف": "mypy_boto3_ebs.type_defs.CompleteSnapshotRequestTypeDef",
}

MYPY_BOTO3_EBS_CONSTS = {
}

IMPORT_MODULES = ['mypy_boto3_ebs', 'mypy_boto3_ebs.client', 'mypy_boto3_ebs.type_defs']
IMPORT_CHECK = r"(?<![\w.])(?:mypy_boto3_ebs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MYPY_BOTO3_EBS_HELP = [
    "# mypy_boto3_ebs - مكتبة mypy_boto3_ebs للغة APL",
]

_MYPY_BOTO3_EBS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mypy_boto3_ebs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MYPY_BOTO3_EBS_CONSTS:
        return MYPY_BOTO3_EBS_CONSTS[word]
    if word in MYPY_BOTO3_EBS_FUNCS:
        return MYPY_BOTO3_EBS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MYPY_BOTO3_EBS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MYPY_BOTO3_EBS_TOKEN.sub(_mypy_boto3_ebs_replace, text)
