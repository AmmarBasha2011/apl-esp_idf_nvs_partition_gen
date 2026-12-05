"""مولّد تلقائياً — مكتبة esp_idf_nvs_partition_gen لـ APL.

مكتبة esp_idf_nvs_partition_gen للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية esp_idf_nvs_partition_gen، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ESP_IDF_NVS_PARTITION_GEN_FUNCS = {
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_NVS": "esp_idf_nvs_partition_gen.nvs_partition_gen.NVS",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_NVS_إنشاء_جديد_باج": "esp_idf_nvs_partition_gen.nvs_partition_gen.NVS.create_new_page",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_NVS_اكتب_ناميسباك": "esp_idf_nvs_partition_gen.nvs_partition_gen.NVS.write_namespace",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_NVS_اكتب_ناميسباك_ونساف": "esp_idf_nvs_partition_gen.nvs_partition_gen.NVS.write_namespace_unsafe",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_NVS_اكتب_ينتري": "esp_idf_nvs_partition_gen.nvs_partition_gen.NVS.write_entry",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_NVS_جلب_بيناري_بيانات": "esp_idf_nvs_partition_gen.nvs_partition_gen.NVS.get_binary_data",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_NVS_جلب_ناميسباك_عدد": "esp_idf_nvs_partition_gen.nvs_partition_gen.NVS.get_namespace_count",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_NVS_جلب_ناميسباك_يدكس": "esp_idf_nvs_partition_gen.nvs_partition_gen.NVS.get_namespace_idx",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_NVS_ضبط_ناميسباك_يدكس": "esp_idf_nvs_partition_gen.nvs_partition_gen.NVS.set_namespace_idx",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_NVS_ضبط_ناميسباك_يدكس_ونساف": "esp_idf_nvs_partition_gen.nvs_partition_gen.NVS.set_namespace_idx_unsafe",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_اعكس_هيكسبيتيس": "esp_idf_nvs_partition_gen.nvs_partition_gen.reverse_hexbytes",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_اكتب_ينتري": "esp_idf_nvs_partition_gen.nvs_partition_gen.write_entry",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_إنشاء_بيتماب_اري": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.create_bitmap_array",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_اكتب_بريميتيف_بيانات": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.write_primitive_data",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_اكتب_بيتماباري": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.write_bitmaparray",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_اكتب_سينجل_باج_ينتري": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.write_single_page_entry",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_اكتب_فارلين_بيانات": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.write_varlen_data",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_اكتب_فارلين_بيناري_بيانات": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.write_varlen_binary_data",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_اكتب_ينتري_إلى_بوف": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.write_entry_to_buf",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_جلب_بيانات": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.get_data",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_ضبط_كرك_هيدير": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.set_crc_header",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_ضبط_هيدير": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.set_header",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_فول_خطأ": "esp_idf_nvs_partition_gen.nvs_partition_gen.PageFullError",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_ينكريبت_بيانات": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.encrypt_data",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_ينكريبت_ينتري": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.encrypt_entry",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_بكدف_2_شا_1": "esp_idf_nvs_partition_gen.nvs_partition_gen.pbkdf2_sha1",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_تشيك_حجم": "esp_idf_nvs_partition_gen.nvs_partition_gen.check_size",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_جلب_ناميسباك_عدد": "esp_idf_nvs_partition_gen.nvs_partition_gen.get_namespace_count",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_جلب_ناميسباك_يدكس": "esp_idf_nvs_partition_gen.nvs_partition_gen.get_namespace_idx",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_جينيرات": "esp_idf_nvs_partition_gen.nvs_partition_gen.generate",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_جينيرات_مفتاح": "esp_idf_nvs_partition_gen.nvs_partition_gen.generate_key",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_ديكريبت": "esp_idf_nvs_partition_gen.nvs_partition_gen.decrypt",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_ديكريبت_بيانات": "esp_idf_nvs_partition_gen.nvs_partition_gen.decrypt_data",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_ضبط_تارجيت_فيليباث": "esp_idf_nvs_partition_gen.nvs_partition_gen.set_target_filepath",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_ضبط_ناميسباك_يدكس": "esp_idf_nvs_partition_gen.nvs_partition_gen.set_namespace_idx",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_ضبط_ناميسباك_يدكس_ونساف": "esp_idf_nvs_partition_gen.nvs_partition_gen.set_namespace_idx_unsafe",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_مين": "esp_idf_nvs_partition_gen.nvs_partition_gen.main",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_نفس_أغلق": "esp_idf_nvs_partition_gen.nvs_partition_gen.nvs_close",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_نفس_افتح": "esp_idf_nvs_partition_gen.nvs_partition_gen.nvs_open",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_ينبوت_خطأ": "esp_idf_nvs_partition_gen.nvs_partition_gen.InputError",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_ينسوفيسينت_حجم_خطأ": "esp_idf_nvs_partition_gen.nvs_partition_gen.InsufficientSizeError",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_ينكريبت": "esp_idf_nvs_partition_gen.nvs_partition_gen.encrypt",
}

ESP_IDF_NVS_PARTITION_GEN_CONSTS = {
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_BLOB": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.BLOB",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_BLOB_DATA": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.BLOB_DATA",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_BLOB_IDX": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.BLOB_IDX",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_CHUNK_ANY": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.CHUNK_ANY",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_FIRST_ENTRY_وفسيت": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.FIRST_ENTRY_OFFSET",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_FLOAT": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.FLOAT",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_FULL": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.FULL",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_I16": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.I16",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_I32": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.I32",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_I64": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.I64",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_I8": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.I8",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_SZ": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.SZ",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_U16": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.U16",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_U32": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.U32",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_U64": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.U64",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_U8": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.U8",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_اكتيف": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.ACTIVE",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_بيتماباري_SIZE_IN_BYTES": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.BITMAPARRAY_SIZE_IN_BYTES",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_بيتماباري_وفسيت": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.BITMAPARRAY_OFFSET",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_داوبل": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.DOUBLE",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_سينجل_ENTRY_SIZE": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.SINGLE_ENTRY_SIZE",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_فيرسيون1": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.VERSION1",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_فيرسيون2": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.VERSION2",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_هيدير_SIZE": "esp_idf_nvs_partition_gen.nvs_partition_gen.Page.HEADER_SIZE",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_فيرسيون1_PRINT": "esp_idf_nvs_partition_gen.nvs_partition_gen.VERSION1_PRINT",
    "يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_فيرسيون2_PRINT": "esp_idf_nvs_partition_gen.nvs_partition_gen.VERSION2_PRINT",
}

IMPORT_MODULES = ['esp_idf_nvs_partition_gen', 'esp_idf_nvs_partition_gen.nvs_partition_gen']
IMPORT_CHECK = r"(?<![\w.])(?:esp_idf_nvs_partition_gen)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ESP_IDF_NVS_PARTITION_GEN_HELP = [
    "# esp_idf_nvs_partition_gen - مكتبة esp_idf_nvs_partition_gen للغة APL",
]

_ESP_IDF_NVS_PARTITION_GEN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _esp_idf_nvs_partition_gen_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ESP_IDF_NVS_PARTITION_GEN_CONSTS:
        return ESP_IDF_NVS_PARTITION_GEN_CONSTS[word]
    if word in ESP_IDF_NVS_PARTITION_GEN_FUNCS:
        return ESP_IDF_NVS_PARTITION_GEN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ESP_IDF_NVS_PARTITION_GEN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ESP_IDF_NVS_PARTITION_GEN_TOKEN.sub(_esp_idf_nvs_partition_gen_replace, text)
