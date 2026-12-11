"""مولّد تلقائياً — مكتبة scrapinghub_entrypoint_scrapy لـ APL.

مكتبة sh_scrapy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sh_scrapy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCRAPINGHUB_ENTRYPOINT_SCRAPY_FUNCS = {
    "ش_سكرابي_إحصاءات_هوب_ستوراج_إحصاءات_كوليكتور": "sh_scrapy.stats.HubStorageStatsCollector",
    "ش_سكرابي_إحصاءات_هوب_ستوراج_إحصاءات_كوليكتور_أغلق_سبيدير": "sh_scrapy.stats.HubStorageStatsCollector.close_spider",
    "ش_سكرابي_إحصاءات_هوب_ستوراج_إحصاءات_كوليكتور_افتح_سبيدير": "sh_scrapy.stats.HubStorageStatsCollector.open_spider",
    "ش_سكرابي_ديسكوتا_ديسك_كوتا": "sh_scrapy.diskquota.DiskQuota",
    "ش_سكرابي_ديسكوتا_ديسك_كوتا_دونلودير_ميدليوار": "sh_scrapy.diskquota.DiskQuotaDownloaderMiddleware",
    "ش_سكرابي_ديسكوتا_ديسك_كوتا_دونلودير_ميدليوار_بروسيس_استثناء": "sh_scrapy.diskquota.DiskQuotaDownloaderMiddleware.process_exception",
    "ش_سكرابي_ديسكوتا_ديسك_كوتا_سبيدير_ميدليوار": "sh_scrapy.diskquota.DiskQuotaSpiderMiddleware",
    "ش_سكرابي_ديسكوتا_ديسك_كوتا_سبيدير_ميدليوار_بروسيس_سبيدير_استثناء": "sh_scrapy.diskquota.DiskQuotaSpiderMiddleware.process_spider_exception",
    "ش_سكرابي_ديسكوتا_ديسك_كوتا_فروم_كراولير": "sh_scrapy.diskquota.DiskQuota.from_crawler",
    "ش_سكرابي_سجل_ستداوت_لوجير": "sh_scrapy.log.StdoutLogger",
    "ش_سكرابي_سجل_ستداوت_لوجير_اكتب": "sh_scrapy.log.StdoutLogger.write",
    "ش_سكرابي_سجل_ستداوت_لوجير_وريتيلينيس": "sh_scrapy.log.StdoutLogger.writelines",
    "ش_سكرابي_سجل_هوبستوراج_سجل_هاندلير": "sh_scrapy.log.HubstorageLogHandler",
    "ش_سكرابي_سجل_هوبستوراج_سجل_هاندلير_هاندل_خطأ": "sh_scrapy.log.HubstorageLogHandler.handleError",
    "ش_سكرابي_سجل_هوبستوراج_سجل_هاندلير_يميت": "sh_scrapy.log.HubstorageLogHandler.emit",
    "ش_سكرابي_سجل_هوبستوراج_سجل_وبسيرفير": "sh_scrapy.log.HubstorageLogObserver",
    "ش_سكرابي_سجل_هوبستوراج_سجل_وبسيرفير_يميت": "sh_scrapy.log.HubstorageLogObserver.emit",
    "ش_سكرابي_سجل_ينيتياليز_تسجيل": "sh_scrapy.log.initialize_logging",
    "ش_سكرابي_سيتينجس_بوبولات_سيتينجس": "sh_scrapy.settings.populate_settings",
    "ش_سكرابي_سيتينجس_ينتريبوينت_سيتينجس": "sh_scrapy.settings.EntrypointSettings",
    "ش_سكرابي_سيتينجس_ينتريبوينت_سيتينجس_انسخ_إلى_قاموس": "sh_scrapy.settings.EntrypointSettings.copy_to_dict",
    "ش_سكرابي_سيتينجس_ينتريبوينت_سيتينجس_ضبط": "sh_scrapy.settings.EntrypointSettings.set",
    "ش_سكرابي_كراول_شوب_يماج_معلومات": "sh_scrapy.crawl.shub_image_info",
    "ش_سكرابي_كراول_قائمة_سبيديرس": "sh_scrapy.crawl.list_spiders",
    "ش_سكرابي_كراول_مين": "sh_scrapy.crawl.main",
    "ش_سكرابي_كراول_يجنور_وارنينجس": "sh_scrapy.crawl.ignore_warnings",
    "ش_سكرابي_كوماندس_شوب_يماج_معلومات_كوماند": "sh_scrapy.commands.shub_image_info.Command",
    "ش_سكرابي_كوماندس_شوب_يماج_معلومات_كوماند_أضف_خيارات": "sh_scrapy.commands.shub_image_info.Command.add_options",
    "ش_سكرابي_كوماندس_شوب_يماج_معلومات_كوماند_شغّل": "sh_scrapy.commands.shub_image_info.Command.run",
    "ش_سكرابي_كوماندس_شوب_يماج_معلومات_كوماند_شورت_ديسك": "sh_scrapy.commands.shub_image_info.Command.short_desc",
    "ش_سكرابي_كومبات_إلى_بايتات": "sh_scrapy.compat.to_bytes",
    "ش_سكرابي_كومبات_إلى_ناتيف_نص": "sh_scrapy.compat.to_native_str",
    "ش_سكرابي_كومبات_إلى_ونيكود": "sh_scrapy.compat.to_unicode",
    "ش_سكرابي_كومبات_هل_نص": "sh_scrapy.compat.is_string",
    "ش_سكرابي_ميدليواريس_هوبستوراج_دونلودير_ميدليوار": "sh_scrapy.middlewares.HubstorageDownloaderMiddleware",
    "ش_سكرابي_ميدليواريس_هوبستوراج_دونلودير_ميدليوار_بروسيس_ريسبونس": "sh_scrapy.middlewares.HubstorageDownloaderMiddleware.process_response",
    "ش_سكرابي_ميدليواريس_هوبستوراج_دونلودير_ميدليوار_بروسيس_ريكويست": "sh_scrapy.middlewares.HubstorageDownloaderMiddleware.process_request",
    "ش_سكرابي_ميدليواريس_هوبستوراج_دونلودير_ميدليوار_فروم_كراولير": "sh_scrapy.middlewares.HubstorageDownloaderMiddleware.from_crawler",
    "ش_سكرابي_ميدليواريس_هوبستوراج_سبيدير_ميدليوار": "sh_scrapy.middlewares.HubstorageSpiderMiddleware",
    "ش_سكرابي_ميدليواريس_هوبستوراج_سبيدير_ميدليوار_بروسيس_سبيدير_اوتبوت": "sh_scrapy.middlewares.HubstorageSpiderMiddleware.process_spider_output",
    "ش_سكرابي_ميدليواريس_هوبستوراج_سبيدير_ميدليوار_بروسيس_سبيدير_اوتبوت_اسينك": "sh_scrapy.middlewares.HubstorageSpiderMiddleware.process_spider_output_async",
    "ش_سكرابي_وتيلس_جلب_بروجيكت_سيتينجس": "sh_scrapy.utils.get_project_settings",
    "ش_سكرابي_يكستينسيون_هل_عنصر": "sh_scrapy.extension.is_item",
    "ش_سكرابي_يكستينسيون_هوبستوراج_ميدليوار": "sh_scrapy.extension.HubstorageMiddleware",
    "ش_سكرابي_يكستينسيون_هوبستوراج_يكستينسيون": "sh_scrapy.extension.HubstorageExtension",
    "ش_سكرابي_يكستينسيون_هوبستوراج_يكستينسيون_سبيدير_كلوسيد": "sh_scrapy.extension.HubstorageExtension.spider_closed",
    "ش_سكرابي_يكستينسيون_هوبستوراج_يكستينسيون_عنصر_سكرابيد": "sh_scrapy.extension.HubstorageExtension.item_scraped",
    "ش_سكرابي_يكستينسيون_هوبستوراج_يكستينسيون_فروم_كراولير": "sh_scrapy.extension.HubstorageExtension.from_crawler",
    "ش_سكرابي_يكسيبتيونس_SH_سكرابي_ديبريكاتيون_وارنينج": "sh_scrapy.exceptions.SHScrapyDeprecationWarning",
    "ش_سكرابي_ينف_جلب_ارجس_اند_ينف": "sh_scrapy.env.get_args_and_env",
    "ش_سكرابي_ينف_ديكود_وري": "sh_scrapy.env.decode_uri",
    "ش_سكرابي_ينف_سيتوب_ينفيرونمينت": "sh_scrapy.env.setup_environment",
}

SCRAPINGHUB_ENTRYPOINT_SCRAPY_CONSTS = {
    "ش_سكرابي_إحصاءات_هوب_ستوراج_إحصاءات_كوليكتور_ينتيرفال": "sh_scrapy.stats.HubStorageStatsCollector.INTERVAL",
    "ش_سكرابي_سيتينجس_سليبوت_DUPE_صفّي": "sh_scrapy.settings.SLYBOT_DUPE_FILTER",
    "ش_سكرابي_سيتينجس_سليبوت_سبيدير_ماناجير": "sh_scrapy.settings.SLYBOT_SPIDER_MANAGER",
    "ش_سكرابي_كراول_سكرابي_سيتينجس_ينتريبوينت_NOT_FOUND": "sh_scrapy.crawl.SCRAPY_SETTINGS_ENTRYPOINT_NOT_FOUND",
    "ش_سكرابي_كوماندس_شوب_يماج_معلومات_كوماند_IMAGE_INFO_CMD": "sh_scrapy.commands.shub_image_info.Command.IMAGE_INFO_CMD",
    "ش_سكرابي_كومبات_IS_بيثون2": "sh_scrapy.compat.IS_PYTHON2",
    "ش_سكرابي_ميدليواريس_HS_بارينت_ID_KEY": "sh_scrapy.middlewares.HS_PARENT_ID_KEY",
    "ش_سكرابي_ميدليواريس_HS_ريكويست_ID_KEY": "sh_scrapy.middlewares.HS_REQUEST_ID_KEY",
    "ش_سكرابي_يكستينسيون_HS_بارينت_ID_KEY": "sh_scrapy.extension.HS_PARENT_ID_KEY",
}

IMPORT_MODULES = ['sh_scrapy', 'sh_scrapy.commands.shub_image_info', 'sh_scrapy.compat', 'sh_scrapy.crawl', 'sh_scrapy.diskquota', 'sh_scrapy.env', 'sh_scrapy.exceptions', 'sh_scrapy.extension', 'sh_scrapy.log', 'sh_scrapy.middlewares', 'sh_scrapy.settings', 'sh_scrapy.stats', 'sh_scrapy.utils']
IMPORT_CHECK = r"(?<![\w.])(?:sh_scrapy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCRAPINGHUB_ENTRYPOINT_SCRAPY_HELP = [
    "# scrapinghub_entrypoint_scrapy - مكتبة sh_scrapy للغة APL",
]

_SCRAPINGHUB_ENTRYPOINT_SCRAPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _scrapinghub_entrypoint_scrapy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCRAPINGHUB_ENTRYPOINT_SCRAPY_CONSTS:
        return SCRAPINGHUB_ENTRYPOINT_SCRAPY_CONSTS[word]
    if word in SCRAPINGHUB_ENTRYPOINT_SCRAPY_FUNCS:
        return SCRAPINGHUB_ENTRYPOINT_SCRAPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCRAPINGHUB_ENTRYPOINT_SCRAPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCRAPINGHUB_ENTRYPOINT_SCRAPY_TOKEN.sub(_scrapinghub_entrypoint_scrapy_replace, text)
