"""مولّد تلقائياً — مكتبة canoser لـ APL.

مكتبة canoser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية canoser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CANOSER_FUNCS = {
    "كانوسير_أساس_أساس": "canoser.base.Base",
    "كانوسير_أساس_أساس_ديسيرياليز": "canoser.base.Base.deserialize",
    "كانوسير_أساس_أساس_سيرياليز": "canoser.base.Base.serialize",
    "كانوسير_أنواع_مي_يمبورت": "canoser.types.my_import",
    "كانوسير_أنواع_نوع_مابينج": "canoser.types.type_mapping",
    "كانوسير_اري_ت_اري_T": "canoser.array_t.ArrayT",
    "كانوسير_اري_ت_اري_T_إلى_جسون_سيرياليزابل": "canoser.array_t.ArrayT.to_json_serializable",
    "كانوسير_اري_ت_اري_T_تشيك_قيمة": "canoser.array_t.ArrayT.check_value",
    "كانوسير_اري_ت_اري_T_ديكود": "canoser.array_t.ArrayT.decode",
    "كانوسير_اري_ت_اري_T_ينكود": "canoser.array_t.ArrayT.encode",
    "كانوسير_بايتات_ت_بايتات_T": "canoser.bytes_t.BytesT",
    "كانوسير_بايتات_ت_بايتات_T_إلى_جسون_سيرياليزابل": "canoser.bytes_t.BytesT.to_json_serializable",
    "كانوسير_بايتات_ت_بايتات_T_تشيك_قيمة": "canoser.bytes_t.BytesT.check_value",
    "كانوسير_بايتات_ت_بايتات_T_ديكود": "canoser.bytes_t.BytesT.decode",
    "كانوسير_بايتات_ت_بايتات_T_ينكود": "canoser.bytes_t.BytesT.encode",
    "كانوسير_بايتات_ت_بيت_اري_T": "canoser.bytes_t.ByteArrayT",
    "كانوسير_بايتات_ت_بيت_اري_T_إلى_جسون_سيرياليزابل": "canoser.bytes_t.ByteArrayT.to_json_serializable",
    "كانوسير_بايتات_ت_بيت_اري_T_تشيك_قيمة": "canoser.bytes_t.ByteArrayT.check_value",
    "كانوسير_بايتات_ت_بيت_اري_T_ديكود": "canoser.bytes_t.ByteArrayT.decode",
    "كانوسير_بايتات_ت_بيت_اري_T_ينكود": "canoser.bytes_t.ByteArrayT.encode",
    "كانوسير_ديليجات_ت_ديليجات_T": "canoser.delegate_t.DelegateT",
    "كانوسير_ديليجات_ت_ديليجات_T_إلى_جسون_سيرياليزابل": "canoser.delegate_t.DelegateT.to_json_serializable",
    "كانوسير_ديليجات_ت_ديليجات_T_تشيك_قيمة": "canoser.delegate_t.DelegateT.check_value",
    "كانوسير_ديليجات_ت_ديليجات_T_دتيب": "canoser.delegate_t.DelegateT.dtype",
    "كانوسير_ديليجات_ت_ديليجات_T_ديكود": "canoser.delegate_t.DelegateT.decode",
    "كانوسير_ديليجات_ت_ديليجات_T_ينكود": "canoser.delegate_t.DelegateT.encode",
    "كانوسير_روست_وبتيونال_روست_وبتيونال": "canoser.rust_optional.RustOptional",
    "كانوسير_روست_وبتيونال_روست_وبتيونال_إلى_جسون_سيرياليزابل": "canoser.rust_optional.RustOptional.to_json_serializable",
    "كانوسير_روست_وبتيونال_روست_وبتيونال_تشيك_قيمة": "canoser.rust_optional.RustOptional.check_value",
    "كانوسير_روست_وبتيونال_روست_وبتيونال_ديكود": "canoser.rust_optional.RustOptional.decode",
    "كانوسير_روست_وبتيونال_روست_وبتيونال_ينكود": "canoser.rust_optional.RustOptional.encode",
    "كانوسير_روست_ينوم_روست_ينوم": "canoser.rust_enum.RustEnum",
    "كانوسير_روست_ينوم_روست_ينوم_إلى_جسون": "canoser.rust_enum.RustEnum.to_json",
    "كانوسير_روست_ينوم_روست_ينوم_إلى_جسون_سيرياليزابل": "canoser.rust_enum.RustEnum.to_json_serializable",
    "كانوسير_روست_ينوم_روست_ينوم_تشيك_قيمة": "canoser.rust_enum.RustEnum.check_value",
    "كانوسير_روست_ينوم_روست_ينوم_جديد_ويث_فهرس_قيمة": "canoser.rust_enum.RustEnum.new_with_index_value",
    "كانوسير_روست_ينوم_روست_ينوم_جلب_فهرس": "canoser.rust_enum.RustEnum.get_index",
    "كانوسير_روست_ينوم_روست_ينوم_ديكود": "canoser.rust_enum.RustEnum.decode",
    "كانوسير_روست_ينوم_روست_ينوم_ينكود": "canoser.rust_enum.RustEnum.encode",
    "كانوسير_ستروكت_تيبيد_بروبيرتي": "canoser.struct.TypedProperty",
    "كانوسير_ستروكت_تيبيد_بروبيرتي_تشيك_نوع": "canoser.struct.TypedProperty.check_type",
    "كانوسير_ستروكت_ستروكت": "canoser.struct.Struct",
    "كانوسير_ستروكت_ستروكت_إلى_جسون": "canoser.struct.Struct.to_json",
    "كانوسير_ستروكت_ستروكت_إلى_جسون_سيرياليزابل": "canoser.struct.Struct.to_json_serializable",
    "كانوسير_ستروكت_ستروكت_تشيك_قيمة": "canoser.struct.Struct.check_value",
    "كانوسير_ستروكت_ستروكت_ديكود": "canoser.struct.Struct.decode",
    "كانوسير_ستروكت_ستروكت_ينكود": "canoser.struct.Struct.encode",
    "كانوسير_ستروكت_ستروكت_ينيتيليز_فيلدس_نوع": "canoser.struct.Struct.initailize_fields_type",
    "كانوسير_صحيح_نوع_صحيح_128": "canoser.int_type.Int128",
    "كانوسير_صحيح_نوع_صحيح_128_ينكود": "canoser.int_type.Int128.encode",
    "كانوسير_صحيح_نوع_صحيح_16": "canoser.int_type.Int16",
    "كانوسير_صحيح_نوع_صحيح_32": "canoser.int_type.Int32",
    "كانوسير_صحيح_نوع_صحيح_64": "canoser.int_type.Int64",
    "كانوسير_صحيح_نوع_صحيح_8": "canoser.int_type.Int8",
    "كانوسير_صحيح_نوع_صحيح_نوع": "canoser.int_type.IntType",
    "كانوسير_صحيح_نوع_صحيح_نوع_إلى_جسون_سيرياليزابل": "canoser.int_type.IntType.to_json_serializable",
    "كانوسير_صحيح_نوع_صحيح_نوع_تشيك_قيمة": "canoser.int_type.IntType.check_value",
    "كانوسير_صحيح_نوع_صحيح_نوع_تشيكيد_أضف": "canoser.int_type.IntType.checked_add",
    "كانوسير_صحيح_نوع_صحيح_نوع_ديكود": "canoser.int_type.IntType.decode",
    "كانوسير_صحيح_نوع_صحيح_نوع_ديكود_بايتات": "canoser.int_type.IntType.decode_bytes",
    "كانوسير_صحيح_نوع_صحيح_نوع_ديكود_بايتات_سلو": "canoser.int_type.IntType.decode_bytes_slow",
    "كانوسير_صحيح_نوع_صحيح_نوع_صحيح_ساف": "canoser.int_type.IntType.int_safe",
    "كانوسير_صحيح_نوع_صحيح_نوع_صحيح_ونساف": "canoser.int_type.IntType.int_unsafe",
    "كانوسير_صحيح_نوع_صحيح_نوع_عشوائي": "canoser.int_type.IntType.random",
    "كانوسير_صحيح_نوع_صحيح_نوع_ينكود": "canoser.int_type.IntType.encode",
    "كانوسير_صحيح_نوع_صحيح_نوع_ينكود_سلو": "canoser.int_type.IntType.encode_slow",
    "كانوسير_صحيح_نوع_وينت_128": "canoser.int_type.Uint128",
    "كانوسير_صحيح_نوع_وينت_128_ينكود": "canoser.int_type.Uint128.encode",
    "كانوسير_صحيح_نوع_وينت_16": "canoser.int_type.Uint16",
    "كانوسير_صحيح_نوع_وينت_32": "canoser.int_type.Uint32",
    "كانوسير_صحيح_نوع_وينت_32_بارس_وينت_32_فروم_وليب_128": "canoser.int_type.Uint32.parse_uint32_from_uleb128",
    "كانوسير_صحيح_نوع_وينت_32_سيرياليز_وينت_32_اس_وليب_128": "canoser.int_type.Uint32.serialize_uint32_as_uleb128",
    "كانوسير_صحيح_نوع_وينت_64": "canoser.int_type.Uint64",
    "كانوسير_صحيح_نوع_وينت_8": "canoser.int_type.Uint8",
    "كانوسير_صف_ت_صف_T": "canoser.tuple_t.TupleT",
    "كانوسير_صف_ت_صف_T_إلى_جسون_سيرياليزابل": "canoser.tuple_t.TupleT.to_json_serializable",
    "كانوسير_صف_ت_صف_T_تشيك_قيمة": "canoser.tuple_t.TupleT.check_value",
    "كانوسير_صف_ت_صف_T_ديكود": "canoser.tuple_t.TupleT.decode",
    "كانوسير_صف_ت_صف_T_ينكود": "canoser.tuple_t.TupleT.encode",
    "كانوسير_طبّق_ت_طبّق_T": "canoser.map_t.MapT",
    "كانوسير_طبّق_ت_طبّق_T_إلى_جسون_سيرياليزابل": "canoser.map_t.MapT.to_json_serializable",
    "كانوسير_طبّق_ت_طبّق_T_تشيك_قيمة": "canoser.map_t.MapT.check_value",
    "كانوسير_طبّق_ت_طبّق_T_ديكود": "canoser.map_t.MapT.decode",
    "كانوسير_طبّق_ت_طبّق_T_ينكود": "canoser.map_t.MapT.encode",
    "كانوسير_كورسور_كورسور": "canoser.cursor.Cursor",
    "كانوسير_كورسور_كورسور_اطّلع_بايتات": "canoser.cursor.Cursor.peek_bytes",
    "كانوسير_كورسور_كورسور_اقرأ_إلى_نهاية": "canoser.cursor.Cursor.read_to_end",
    "كانوسير_كورسور_كورسور_اقرأ_بايتات": "canoser.cursor.Cursor.read_bytes",
    "كانوسير_كورسور_كورسور_اقرأ_و_8": "canoser.cursor.Cursor.read_u8",
    "كانوسير_كورسور_كورسور_بوسيتيون": "canoser.cursor.Cursor.position",
    "كانوسير_كورسور_كورسور_هل_فينيشيد": "canoser.cursor.Cursor.is_finished",
    "كانوسير_منطقي_ت_منطقي_T": "canoser.bool_t.BoolT",
    "كانوسير_منطقي_ت_منطقي_T_إلى_جسون_سيرياليزابل": "canoser.bool_t.BoolT.to_json_serializable",
    "كانوسير_منطقي_ت_منطقي_T_تشيك_قيمة": "canoser.bool_t.BoolT.check_value",
    "كانوسير_منطقي_ت_منطقي_T_ديكود": "canoser.bool_t.BoolT.decode",
    "كانوسير_منطقي_ت_منطقي_T_ديكود_بايتات": "canoser.bool_t.BoolT.decode_bytes",
    "كانوسير_منطقي_ت_منطقي_T_ينكود": "canoser.bool_t.BoolT.encode",
    "كانوسير_نص_ت_نص_T": "canoser.str_t.StrT",
    "كانوسير_نص_ت_نص_T_إلى_جسون_سيرياليزابل": "canoser.str_t.StrT.to_json_serializable",
    "كانوسير_نص_ت_نص_T_تشيك_قيمة": "canoser.str_t.StrT.check_value",
    "كانوسير_نص_ت_نص_T_ديكود": "canoser.str_t.StrT.decode",
    "كانوسير_نص_ت_نص_T_ينكود": "canoser.str_t.StrT.encode",
    "كانوسير_وتيل_بايتات_إلى_صحيح_قائمة": "canoser.util.bytes_to_int_list",
    "كانوسير_وتيل_بايتات_إلى_هيكس": "canoser.util.bytes_to_hex",
    "كانوسير_وتيل_صحيح_قائمة_إلى_بايتات": "canoser.util.int_list_to_bytes",
    "كانوسير_وتيل_صحيح_قائمة_إلى_هيكس": "canoser.util.int_list_to_hex",
    "كانوسير_وتيل_هيكس_إلى_بايتات": "canoser.util.hex_to_bytes",
    "كانوسير_وتيل_هيكس_إلى_صحيح_قائمة": "canoser.util.hex_to_int_list",
}

CANOSER_CONSTS = {
}

IMPORT_MODULES = ['canoser', 'canoser.array_t', 'canoser.base', 'canoser.bool_t', 'canoser.bytes_t', 'canoser.cursor', 'canoser.delegate_t', 'canoser.int_type', 'canoser.map_t', 'canoser.rust_enum', 'canoser.rust_optional', 'canoser.str_t', 'canoser.struct', 'canoser.tuple_t', 'canoser.types', 'canoser.util']
IMPORT_CHECK = r"(?<![\w.])(?:canoser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CANOSER_HELP = [
    "# canoser - مكتبة canoser للغة APL",
]

_CANOSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _canoser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CANOSER_CONSTS:
        return CANOSER_CONSTS[word]
    if word in CANOSER_FUNCS:
        return CANOSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CANOSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CANOSER_TOKEN.sub(_canoser_replace, text)
