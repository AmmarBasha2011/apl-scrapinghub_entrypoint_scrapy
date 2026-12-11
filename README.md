# مكتبة scrapinghub_entrypoint_scrapy للغة APL

مكتبة sh_scrapy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sh_scrapy`.

## التثبيت

```
عمار مكتبة تحميل scrapinghub_entrypoint_scrapy
```

أو من داخل مشروعك:

```apl
استورد sh_scrapy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sh_scrapy`، فلازم تكون متسطبة:

```
pip install scrapinghub-entrypoint-scrapy
```

## الكلمات اللي بتضيفها

**61 عنصراً عربياً** (الدوال: 52، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ش_سكرابي_إحصاءات_هوب_ستوراج_إحصاءات_كوليكتور` | `sh_scrapy.stats.HubStorageStatsCollector` | دالة |
| `ش_سكرابي_إحصاءات_هوب_ستوراج_إحصاءات_كوليكتور_أغلق_سبيدير` | `sh_scrapy.stats.HubStorageStatsCollector.close_spider` | دالة |
| `ش_سكرابي_إحصاءات_هوب_ستوراج_إحصاءات_كوليكتور_افتح_سبيدير` | `sh_scrapy.stats.HubStorageStatsCollector.open_spider` | دالة |
| `ش_سكرابي_ديسكوتا_ديسك_كوتا` | `sh_scrapy.diskquota.DiskQuota` | دالة |
| `ش_سكرابي_ديسكوتا_ديسك_كوتا_دونلودير_ميدليوار` | `sh_scrapy.diskquota.DiskQuotaDownloaderMiddleware` | دالة |
| `ش_سكرابي_ديسكوتا_ديسك_كوتا_دونلودير_ميدليوار_بروسيس_استثناء` | `sh_scrapy.diskquota.DiskQuotaDownloaderMiddleware.process_exception` | دالة |
| `ش_سكرابي_ديسكوتا_ديسك_كوتا_سبيدير_ميدليوار` | `sh_scrapy.diskquota.DiskQuotaSpiderMiddleware` | دالة |
| `ش_سكرابي_ديسكوتا_ديسك_كوتا_سبيدير_ميدليوار_بروسيس_سبيدير_استثناء` | `sh_scrapy.diskquota.DiskQuotaSpiderMiddleware.process_spider_exception` | دالة |
| `ش_سكرابي_ديسكوتا_ديسك_كوتا_فروم_كراولير` | `sh_scrapy.diskquota.DiskQuota.from_crawler` | دالة |
| `ش_سكرابي_سجل_ستداوت_لوجير` | `sh_scrapy.log.StdoutLogger` | دالة |
| `ش_سكرابي_سجل_ستداوت_لوجير_اكتب` | `sh_scrapy.log.StdoutLogger.write` | دالة |
| `ش_سكرابي_سجل_ستداوت_لوجير_وريتيلينيس` | `sh_scrapy.log.StdoutLogger.writelines` | دالة |
| `ش_سكرابي_سجل_هوبستوراج_سجل_هاندلير` | `sh_scrapy.log.HubstorageLogHandler` | دالة |
| `ش_سكرابي_سجل_هوبستوراج_سجل_هاندلير_هاندل_خطأ` | `sh_scrapy.log.HubstorageLogHandler.handleError` | دالة |
| `ش_سكرابي_سجل_هوبستوراج_سجل_هاندلير_يميت` | `sh_scrapy.log.HubstorageLogHandler.emit` | دالة |
| `ش_سكرابي_سجل_هوبستوراج_سجل_وبسيرفير` | `sh_scrapy.log.HubstorageLogObserver` | دالة |
| `ش_سكرابي_سجل_هوبستوراج_سجل_وبسيرفير_يميت` | `sh_scrapy.log.HubstorageLogObserver.emit` | دالة |
| `ش_سكرابي_سجل_ينيتياليز_تسجيل` | `sh_scrapy.log.initialize_logging` | دالة |
| `ش_سكرابي_سيتينجس_بوبولات_سيتينجس` | `sh_scrapy.settings.populate_settings` | دالة |
| `ش_سكرابي_سيتينجس_ينتريبوينت_سيتينجس` | `sh_scrapy.settings.EntrypointSettings` | دالة |
| `ش_سكرابي_سيتينجس_ينتريبوينت_سيتينجس_انسخ_إلى_قاموس` | `sh_scrapy.settings.EntrypointSettings.copy_to_dict` | دالة |
| `ش_سكرابي_سيتينجس_ينتريبوينت_سيتينجس_ضبط` | `sh_scrapy.settings.EntrypointSettings.set` | دالة |
| `ش_سكرابي_كراول_شوب_يماج_معلومات` | `sh_scrapy.crawl.shub_image_info` | دالة |
| `ش_سكرابي_كراول_قائمة_سبيديرس` | `sh_scrapy.crawl.list_spiders` | دالة |
| `ش_سكرابي_كراول_مين` | `sh_scrapy.crawl.main` | دالة |
| `ش_سكرابي_كراول_يجنور_وارنينجس` | `sh_scrapy.crawl.ignore_warnings` | دالة |
| `ش_سكرابي_كوماندس_شوب_يماج_معلومات_كوماند` | `sh_scrapy.commands.shub_image_info.Command` | دالة |
| `ش_سكرابي_كوماندس_شوب_يماج_معلومات_كوماند_أضف_خيارات` | `sh_scrapy.commands.shub_image_info.Command.add_options` | دالة |
| `ش_سكرابي_كوماندس_شوب_يماج_معلومات_كوماند_شغّل` | `sh_scrapy.commands.shub_image_info.Command.run` | دالة |
| `ش_سكرابي_كوماندس_شوب_يماج_معلومات_كوماند_شورت_ديسك` | `sh_scrapy.commands.shub_image_info.Command.short_desc` | دالة |
| `ش_سكرابي_كومبات_إلى_بايتات` | `sh_scrapy.compat.to_bytes` | دالة |
| `ش_سكرابي_كومبات_إلى_ناتيف_نص` | `sh_scrapy.compat.to_native_str` | دالة |
| `ش_سكرابي_كومبات_إلى_ونيكود` | `sh_scrapy.compat.to_unicode` | دالة |
| `ش_سكرابي_كومبات_هل_نص` | `sh_scrapy.compat.is_string` | دالة |
| `ش_سكرابي_ميدليواريس_هوبستوراج_دونلودير_ميدليوار` | `sh_scrapy.middlewares.HubstorageDownloaderMiddleware` | دالة |
| `ش_سكرابي_ميدليواريس_هوبستوراج_دونلودير_ميدليوار_بروسيس_ريسبونس` | `sh_scrapy.middlewares.HubstorageDownloaderMiddleware.process_response` | دالة |
| `ش_سكرابي_ميدليواريس_هوبستوراج_دونلودير_ميدليوار_بروسيس_ريكويست` | `sh_scrapy.middlewares.HubstorageDownloaderMiddleware.process_request` | دالة |
| `ش_سكرابي_ميدليواريس_هوبستوراج_دونلودير_ميدليوار_فروم_كراولير` | `sh_scrapy.middlewares.HubstorageDownloaderMiddleware.from_crawler` | دالة |
| `ش_سكرابي_ميدليواريس_هوبستوراج_سبيدير_ميدليوار` | `sh_scrapy.middlewares.HubstorageSpiderMiddleware` | دالة |
| `ش_سكرابي_ميدليواريس_هوبستوراج_سبيدير_ميدليوار_بروسيس_سبيدير_اوتبوت` | `sh_scrapy.middlewares.HubstorageSpiderMiddleware.process_spider_output` | دالة |
| `ش_سكرابي_ميدليواريس_هوبستوراج_سبيدير_ميدليوار_بروسيس_سبيدير_اوتبوت_اسينك` | `sh_scrapy.middlewares.HubstorageSpiderMiddleware.process_spider_output_async` | دالة |
| `ش_سكرابي_وتيلس_جلب_بروجيكت_سيتينجس` | `sh_scrapy.utils.get_project_settings` | دالة |
| `ش_سكرابي_يكستينسيون_هل_عنصر` | `sh_scrapy.extension.is_item` | دالة |
| `ش_سكرابي_يكستينسيون_هوبستوراج_ميدليوار` | `sh_scrapy.extension.HubstorageMiddleware` | دالة |
| `ش_سكرابي_يكستينسيون_هوبستوراج_يكستينسيون` | `sh_scrapy.extension.HubstorageExtension` | دالة |
| `ش_سكرابي_يكستينسيون_هوبستوراج_يكستينسيون_سبيدير_كلوسيد` | `sh_scrapy.extension.HubstorageExtension.spider_closed` | دالة |
| `ش_سكرابي_يكستينسيون_هوبستوراج_يكستينسيون_عنصر_سكرابيد` | `sh_scrapy.extension.HubstorageExtension.item_scraped` | دالة |
| `ش_سكرابي_يكستينسيون_هوبستوراج_يكستينسيون_فروم_كراولير` | `sh_scrapy.extension.HubstorageExtension.from_crawler` | دالة |
| `ش_سكرابي_يكسيبتيونس_SH_سكرابي_ديبريكاتيون_وارنينج` | `sh_scrapy.exceptions.SHScrapyDeprecationWarning` | دالة |
| `ش_سكرابي_ينف_جلب_ارجس_اند_ينف` | `sh_scrapy.env.get_args_and_env` | دالة |
| `ش_سكرابي_ينف_ديكود_وري` | `sh_scrapy.env.decode_uri` | دالة |
| `ش_سكرابي_ينف_سيتوب_ينفيرونمينت` | `sh_scrapy.env.setup_environment` | دالة |
| `ش_سكرابي_إحصاءات_هوب_ستوراج_إحصاءات_كوليكتور_ينتيرفال` | `sh_scrapy.stats.HubStorageStatsCollector.INTERVAL` | ثابت |
| `ش_سكرابي_سيتينجس_سليبوت_DUPE_صفّي` | `sh_scrapy.settings.SLYBOT_DUPE_FILTER` | ثابت |
| `ش_سكرابي_سيتينجس_سليبوت_سبيدير_ماناجير` | `sh_scrapy.settings.SLYBOT_SPIDER_MANAGER` | ثابت |
| `ش_سكرابي_كراول_سكرابي_سيتينجس_ينتريبوينت_NOT_FOUND` | `sh_scrapy.crawl.SCRAPY_SETTINGS_ENTRYPOINT_NOT_FOUND` | ثابت |
| `ش_سكرابي_كوماندس_شوب_يماج_معلومات_كوماند_IMAGE_INFO_CMD` | `sh_scrapy.commands.shub_image_info.Command.IMAGE_INFO_CMD` | ثابت |
| `ش_سكرابي_كومبات_IS_بيثون2` | `sh_scrapy.compat.IS_PYTHON2` | ثابت |
| `ش_سكرابي_ميدليواريس_HS_بارينت_ID_KEY` | `sh_scrapy.middlewares.HS_PARENT_ID_KEY` | ثابت |
| `ش_سكرابي_ميدليواريس_HS_ريكويست_ID_KEY` | `sh_scrapy.middlewares.HS_REQUEST_ID_KEY` | ثابت |
| `ش_سكرابي_يكستينسيون_HS_بارينت_ID_KEY` | `sh_scrapy.extension.HS_PARENT_ID_KEY` | ثابت |
