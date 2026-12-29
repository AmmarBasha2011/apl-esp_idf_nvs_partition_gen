Last updated: 2026-12-05

# مكتبة esp_idf_nvs_partition_gen للغة APL

مكتبة esp_idf_nvs_partition_gen للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `esp_idf_nvs_partition_gen`.

## التثبيت

```
عمار مكتبة تحميل esp_idf_nvs_partition_gen
```

أو من داخل مشروعك:

```apl
استورد esp_idf_nvs_partition_gen
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `esp_idf_nvs_partition_gen`، فلازم تكون متسطبة:

```
pip install esp_idf_nvs_partition_gen
```

## الكلمات اللي بتضيفها

**69 عنصراً عربياً** (الدوال: 43، الثوابت: 26).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_NVS` | `esp_idf_nvs_partition_gen.nvs_partition_gen.NVS` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_NVS_إنشاء_جديد_باج` | `esp_idf_nvs_partition_gen.nvs_partition_gen.NVS.create_new_page` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_NVS_اكتب_ناميسباك` | `esp_idf_nvs_partition_gen.nvs_partition_gen.NVS.write_namespace` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_NVS_اكتب_ناميسباك_ونساف` | `esp_idf_nvs_partition_gen.nvs_partition_gen.NVS.write_namespace_unsafe` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_NVS_اكتب_ينتري` | `esp_idf_nvs_partition_gen.nvs_partition_gen.NVS.write_entry` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_NVS_جلب_بيناري_بيانات` | `esp_idf_nvs_partition_gen.nvs_partition_gen.NVS.get_binary_data` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_NVS_جلب_ناميسباك_عدد` | `esp_idf_nvs_partition_gen.nvs_partition_gen.NVS.get_namespace_count` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_NVS_جلب_ناميسباك_يدكس` | `esp_idf_nvs_partition_gen.nvs_partition_gen.NVS.get_namespace_idx` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_NVS_ضبط_ناميسباك_يدكس` | `esp_idf_nvs_partition_gen.nvs_partition_gen.NVS.set_namespace_idx` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_NVS_ضبط_ناميسباك_يدكس_ونساف` | `esp_idf_nvs_partition_gen.nvs_partition_gen.NVS.set_namespace_idx_unsafe` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_اعكس_هيكسبيتيس` | `esp_idf_nvs_partition_gen.nvs_partition_gen.reverse_hexbytes` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_اكتب_ينتري` | `esp_idf_nvs_partition_gen.nvs_partition_gen.write_entry` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_إنشاء_بيتماب_اري` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.create_bitmap_array` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_اكتب_بريميتيف_بيانات` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.write_primitive_data` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_اكتب_بيتماباري` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.write_bitmaparray` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_اكتب_سينجل_باج_ينتري` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.write_single_page_entry` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_اكتب_فارلين_بيانات` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.write_varlen_data` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_اكتب_فارلين_بيناري_بيانات` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.write_varlen_binary_data` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_اكتب_ينتري_إلى_بوف` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.write_entry_to_buf` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_جلب_بيانات` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.get_data` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_ضبط_كرك_هيدير` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.set_crc_header` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_ضبط_هيدير` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.set_header` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_فول_خطأ` | `esp_idf_nvs_partition_gen.nvs_partition_gen.PageFullError` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_ينكريبت_بيانات` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.encrypt_data` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_ينكريبت_ينتري` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.encrypt_entry` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_بكدف_2_شا_1` | `esp_idf_nvs_partition_gen.nvs_partition_gen.pbkdf2_sha1` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_تشيك_حجم` | `esp_idf_nvs_partition_gen.nvs_partition_gen.check_size` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_جلب_ناميسباك_عدد` | `esp_idf_nvs_partition_gen.nvs_partition_gen.get_namespace_count` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_جلب_ناميسباك_يدكس` | `esp_idf_nvs_partition_gen.nvs_partition_gen.get_namespace_idx` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_جينيرات` | `esp_idf_nvs_partition_gen.nvs_partition_gen.generate` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_جينيرات_مفتاح` | `esp_idf_nvs_partition_gen.nvs_partition_gen.generate_key` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_ديكريبت` | `esp_idf_nvs_partition_gen.nvs_partition_gen.decrypt` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_ديكريبت_بيانات` | `esp_idf_nvs_partition_gen.nvs_partition_gen.decrypt_data` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_ضبط_تارجيت_فيليباث` | `esp_idf_nvs_partition_gen.nvs_partition_gen.set_target_filepath` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_ضبط_ناميسباك_يدكس` | `esp_idf_nvs_partition_gen.nvs_partition_gen.set_namespace_idx` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_ضبط_ناميسباك_يدكس_ونساف` | `esp_idf_nvs_partition_gen.nvs_partition_gen.set_namespace_idx_unsafe` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_مين` | `esp_idf_nvs_partition_gen.nvs_partition_gen.main` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_نفس_أغلق` | `esp_idf_nvs_partition_gen.nvs_partition_gen.nvs_close` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_نفس_افتح` | `esp_idf_nvs_partition_gen.nvs_partition_gen.nvs_open` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_ينبوت_خطأ` | `esp_idf_nvs_partition_gen.nvs_partition_gen.InputError` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_ينسوفيسينت_حجم_خطأ` | `esp_idf_nvs_partition_gen.nvs_partition_gen.InsufficientSizeError` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_ينكريبت` | `esp_idf_nvs_partition_gen.nvs_partition_gen.encrypt` | دالة |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_BLOB` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.BLOB` | ثابت |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_BLOB_DATA` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.BLOB_DATA` | ثابت |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_BLOB_IDX` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.BLOB_IDX` | ثابت |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_CHUNK_ANY` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.CHUNK_ANY` | ثابت |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_FIRST_ENTRY_وفسيت` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.FIRST_ENTRY_OFFSET` | ثابت |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_FLOAT` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.FLOAT` | ثابت |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_FULL` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.FULL` | ثابت |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_I16` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.I16` | ثابت |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_I32` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.I32` | ثابت |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_I64` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.I64` | ثابت |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_I8` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.I8` | ثابت |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_SZ` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.SZ` | ثابت |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_U16` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.U16` | ثابت |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_U32` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.U32` | ثابت |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_U64` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.U64` | ثابت |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_U8` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.U8` | ثابت |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_اكتيف` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.ACTIVE` | ثابت |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_بيتماباري_SIZE_IN_BYTES` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.BITMAPARRAY_SIZE_IN_BYTES` | ثابت |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_بيتماباري_وفسيت` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.BITMAPARRAY_OFFSET` | ثابت |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_داوبل` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.DOUBLE` | ثابت |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_سينجل_ENTRY_SIZE` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.SINGLE_ENTRY_SIZE` | ثابت |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_فيرسيون1` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.VERSION1` | ثابت |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_فيرسيون2` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.VERSION2` | ثابت |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_باج_هيدير_SIZE` | `esp_idf_nvs_partition_gen.nvs_partition_gen.Page.HEADER_SIZE` | ثابت |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_فيرسيون1_PRINT` | `esp_idf_nvs_partition_gen.nvs_partition_gen.VERSION1_PRINT` | ثابت |
| `يسب_يدف_نفس_قسّم_جين_نفس_قسّم_جين_فيرسيون2_PRINT` | `esp_idf_nvs_partition_gen.nvs_partition_gen.VERSION2_PRINT` | ثابت |
