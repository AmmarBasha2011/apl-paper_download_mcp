"""مولّد تلقائياً — مكتبة paper_download_mcp لـ APL.

مكتبة paper_download_mcp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية paper_download_mcp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PAPER_DOWNLOAD_MCP_FUNCS = {
    "بابير_دونلود_مكب_ادابتيرس_كور_ريسولتس_كور_إلى_مكب_دونلود_نتيجة": "paper_download_mcp.adapters.core_results.core_to_mcp_download_result",
    "بابير_دونلود_مكب_رونتيم_جلب_رونتيم_إعداد": "paper_download_mcp.runtime.get_runtime_config",
    "بابير_دونلود_مكب_رونتيم_رونتيم_إعداد": "paper_download_mcp.runtime.RuntimeConfig",
    "بابير_دونلود_مكب_سيرفيسيس_دونلود_سيرفيك_دونلود_كثير_تزامن": "paper_download_mcp.services.download_service.download_many_sync",
    "بابير_دونلود_مكب_سيرفيسيس_ميتاداتا_سيرفيك_جلب_ميتاداتا_تزامن": "paper_download_mcp.services.metadata_service.get_metadata_sync",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_اوتو_تونينج_جلب_اوتو_تونينج_مسار": "paper_download_mcp.scihub_core.config.auto_tuning.get_auto_tuning_path",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_اوتو_تونينج_حمّل_اوتو_تونينج": "paper_download_mcp.scihub_core.config.auto_tuning.load_auto_tuning",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_اوتو_تونينج_ساف_اوتو_تونينج": "paper_download_mcp.scihub_core.config.auto_tuning.save_auto_tuning",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_سيتينجس_سيتينجس": "paper_download_mcp.scihub_core.config.settings.Settings",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_سيتينجس_سيتينجس_جلب_قاموس": "paper_download_mcp.scihub_core.config.settings.Settings.get_dict",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_سيتينجس_سيتينجس_حدّث": "paper_download_mcp.scihub_core.config.settings.Settings.update",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_ميرورس_ميرور_إعداد": "paper_download_mcp.scihub_core.config.mirrors.MirrorConfig",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_ميرورس_ميرور_إعداد_جلب_كل_ميرورس": "paper_download_mcp.scihub_core.config.mirrors.MirrorConfig.get_all_mirrors",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_ميرورس_ميرور_إعداد_جلب_ميرورس_حسب_تير": "paper_download_mcp.scihub_core.config.mirrors.MirrorConfig.get_mirrors_by_tier",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_ميرورس_ميرور_إعداد_جلب_هارد_ميرورس": "paper_download_mcp.scihub_core.config.mirrors.MirrorConfig.get_hard_mirrors",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_ميرورس_ميرور_إعداد_جلب_يسي_ميرورس": "paper_download_mcp.scihub_core.config.mirrors.MirrorConfig.get_easy_mirrors",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_ميرورس_ميرور_إعداد_هل_هارد_ميرور": "paper_download_mcp.scihub_core.config.mirrors.MirrorConfig.is_hard_mirror",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_ميرورس_ميرور_تير": "paper_download_mcp.scihub_core.config.mirrors.MirrorTier",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_وسير_إعداد_وسير_إعداد": "paper_download_mcp.scihub_core.config.user_config.UserConfig",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_وسير_إعداد_وسير_إعداد_جلب": "paper_download_mcp.scihub_core.config.user_config.UserConfig.get",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_وسير_إعداد_وسير_إعداد_جلب_إعداد_مسار": "paper_download_mcp.scihub_core.config.user_config.UserConfig.get_config_path",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_وسير_إعداد_وسير_إعداد_جلب_كور_ابي_مفتاح": "paper_download_mcp.scihub_core.config.user_config.UserConfig.get_core_api_key",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_وسير_إعداد_وسير_إعداد_جلب_وبيناليكس_ابي_مفتاح": "paper_download_mcp.scihub_core.config.user_config.UserConfig.get_openalex_api_key",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_وسير_إعداد_وسير_إعداد_جلب_يميل": "paper_download_mcp.scihub_core.config.user_config.UserConfig.get_email",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_وسير_إعداد_وسير_إعداد_حمّل": "paper_download_mcp.scihub_core.config.user_config.UserConfig.load",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_وسير_إعداد_وسير_إعداد_ساف": "paper_download_mcp.scihub_core.config.user_config.UserConfig.save",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_وسير_إعداد_وسير_إعداد_ضبط": "paper_download_mcp.scihub_core.config.user_config.UserConfig.set",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_وسير_إعداد_وسير_إعداد_ضبط_كور_ابي_مفتاح": "paper_download_mcp.scihub_core.config.user_config.UserConfig.set_core_api_key",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_وسير_إعداد_وسير_إعداد_ضبط_وبيناليكس_ابي_مفتاح": "paper_download_mcp.scihub_core.config.user_config.UserConfig.set_openalex_api_key",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_وسير_إعداد_وسير_إعداد_ضبط_يميل": "paper_download_mcp.scihub_core.config.user_config.UserConfig.set_email",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_وسير_إعداد_وسير_إعداد_يكسيستس": "paper_download_mcp.scihub_core.config.user_config.UserConfig.exists",
    "بابير_دونلود_مكب_سيهوب_كور_بويلد_نو_بيتيكود_بويلد_بي": "paper_download_mcp.scihub_core.build.NoBytecodeBuildPy",
    "بابير_دونلود_مكب_سيهوب_كور_بويلد_نو_بيتيكود_بويلد_بي_بيت_كومبيل": "paper_download_mcp.scihub_core.build.NoBytecodeBuildPy.byte_compile",
    "بابير_دونلود_مكب_سيهوب_كور_بويلد_نو_بيتيكود_بويلد_بي_شغّل": "paper_download_mcp.scihub_core.build.NoBytecodeBuildPy.run",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_أساس_بابير_ساورك": "paper_download_mcp.scihub_core.sources.base.PaperSource",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_أساس_بابير_ساورك_جلب_بدف_ورل": "paper_download_mcp.scihub_core.sources.base.PaperSource.get_pdf_url",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_أساس_بابير_ساورك_جلب_ميتاداتا": "paper_download_mcp.scihub_core.sources.base.PaperSource.get_metadata",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_أساس_بابير_ساورك_كان_هاندل": "paper_download_mcp.scihub_core.sources.base.PaperSource.can_handle",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_أساس_وي_ساورك_BASE_ساورك": "paper_download_mcp.scihub_core.sources.base_oai_source.BASESource",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_أساس_وي_ساورك_BASE_ساورك_جلب_بدف_ورل": "paper_download_mcp.scihub_core.sources.base_oai_source.BASESource.get_pdf_url",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_أساس_وي_ساورك_BASE_ساورك_جلب_ميتاداتا": "paper_download_mcp.scihub_core.sources.base_oai_source.BASESource.get_metadata",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_أساس_وي_ساورك_BASE_ساورك_كان_هاندل": "paper_download_mcp.scihub_core.sources.base_oai_source.BASESource.can_handle",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_اركسيف_ساورك_اركسيف_ساورك": "paper_download_mcp.scihub_core.sources.arxiv_source.ArxivSource",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_اركسيف_ساورك_اركسيف_ساورك_جلب_بدف_ورل": "paper_download_mcp.scihub_core.sources.arxiv_source.ArxivSource.get_pdf_url",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_اركسيف_ساورك_اركسيف_ساورك_جلب_ميتاداتا": "paper_download_mcp.scihub_core.sources.arxiv_source.ArxivSource.get_metadata",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_اركسيف_ساورك_اركسيف_ساورك_كان_هاندل": "paper_download_mcp.scihub_core.sources.arxiv_source.ArxivSource.can_handle",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_بمك_ساورك_PMC_ساورك": "paper_download_mcp.scihub_core.sources.pmc_source.PMCSource",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_بمك_ساورك_PMC_ساورك_جلب_بدف_ورل": "paper_download_mcp.scihub_core.sources.pmc_source.PMCSource.get_pdf_url",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_بمك_ساورك_PMC_ساورك_جلب_ميتاداتا": "paper_download_mcp.scihub_core.sources.pmc_source.PMCSource.get_metadata",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_بمك_ساورك_PMC_ساورك_كان_هاندل": "paper_download_mcp.scihub_core.sources.pmc_source.PMCSource.can_handle",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_ديريكت_بدف_ساورك_ديريكت_PDF_ساورك": "paper_download_mcp.scihub_core.sources.direct_pdf_source.DirectPDFSource",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_ديريكت_بدف_ساورك_ديريكت_PDF_ساورك_جلب_بدف_ورل": "paper_download_mcp.scihub_core.sources.direct_pdf_source.DirectPDFSource.get_pdf_url",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_ديريكت_بدف_ساورك_ديريكت_PDF_ساورك_كان_هاندل": "paper_download_mcp.scihub_core.sources.direct_pdf_source.DirectPDFSource.can_handle",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_سيمانتيك_ستشولار_ساورك_سيمانتيك_ستشولار_ساورك": "paper_download_mcp.scihub_core.sources.semantic_scholar_source.SemanticScholarSource",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_سيمانتيك_ستشولار_ساورك_سيمانتيك_ستشولار_ساورك_جلب_بدف_ورل": "paper_download_mcp.scihub_core.sources.semantic_scholar_source.SemanticScholarSource.get_pdf_url",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_سيمانتيك_ستشولار_ساورك_سيمانتيك_ستشولار_ساورك_جلب_ميتاداتا": "paper_download_mcp.scihub_core.sources.semantic_scholar_source.SemanticScholarSource.get_metadata",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_سيمانتيك_ستشولار_ساورك_سيمانتيك_ستشولار_ساورك_كان_هاندل": "paper_download_mcp.scihub_core.sources.semantic_scholar_source.SemanticScholarSource.can_handle",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_سيهوب_ساورك_سي_هوب_ساورك": "paper_download_mcp.scihub_core.sources.scihub_source.SciHubSource",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_سيهوب_ساورك_سي_هوب_ساورك_جلب_بدف_ورل": "paper_download_mcp.scihub_core.sources.scihub_source.SciHubSource.get_pdf_url",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_سيهوب_ساورك_سي_هوب_ساورك_كان_هاندل": "paper_download_mcp.scihub_core.sources.scihub_source.SciHubSource.can_handle",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_كور_ساورك_CORE_ساورك": "paper_download_mcp.scihub_core.sources.core_source.CORESource",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_كور_ساورك_CORE_ساورك_جلب_بدف_ورل": "paper_download_mcp.scihub_core.sources.core_source.CORESource.get_pdf_url",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_كور_ساورك_CORE_ساورك_جلب_بدف_ورل_ويث_ميتاداتا": "paper_download_mcp.scihub_core.sources.core_source.CORESource.get_pdf_url_with_metadata",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_كور_ساورك_CORE_ساورك_جلب_ميتاداتا": "paper_download_mcp.scihub_core.sources.core_source.CORESource.get_metadata",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_كور_ساورك_CORE_ساورك_كان_هاندل": "paper_download_mcp.scihub_core.sources.core_source.CORESource.can_handle",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_هتمل_لاندينج_ساورك_HTML_لاندينج_ساورك": "paper_download_mcp.scihub_core.sources.html_landing_source.HTMLLandingSource",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_هتمل_لاندينج_ساورك_HTML_لاندينج_ساورك_جلب_بدف_ورل": "paper_download_mcp.scihub_core.sources.html_landing_source.HTMLLandingSource.get_pdf_url",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_هتمل_لاندينج_ساورك_HTML_لاندينج_ساورك_كان_هاندل": "paper_download_mcp.scihub_core.sources.html_landing_source.HTMLLandingSource.can_handle",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_وبيناليكس_ساورك_افتح_اليكس_ساورك": "paper_download_mcp.scihub_core.sources.openalex_source.OpenAlexSource",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_وبيناليكس_ساورك_افتح_اليكس_ساورك_جلب_بدف_ورل": "paper_download_mcp.scihub_core.sources.openalex_source.OpenAlexSource.get_pdf_url",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_وبيناليكس_ساورك_افتح_اليكس_ساورك_جلب_مخزّن_ميتاداتا": "paper_download_mcp.scihub_core.sources.openalex_source.OpenAlexSource.get_cached_metadata",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_وبيناليكس_ساورك_افتح_اليكس_ساورك_جلب_ميتاداتا": "paper_download_mcp.scihub_core.sources.openalex_source.OpenAlexSource.get_metadata",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_وبيناليكس_ساورك_افتح_اليكس_ساورك_كان_هاندل": "paper_download_mcp.scihub_core.sources.openalex_source.OpenAlexSource.can_handle",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_وبينير_ساورك_افتح_ير_ساورك": "paper_download_mcp.scihub_core.sources.openaire_source.OpenAireSource",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_وبينير_ساورك_افتح_ير_ساورك_جلب_بدف_ورل": "paper_download_mcp.scihub_core.sources.openaire_source.OpenAireSource.get_pdf_url",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_وبينير_ساورك_افتح_ير_ساورك_جلب_ميتاداتا": "paper_download_mcp.scihub_core.sources.openaire_source.OpenAireSource.get_metadata",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_وبينير_ساورك_افتح_ير_ساورك_كان_هاندل": "paper_download_mcp.scihub_core.sources.openaire_source.OpenAireSource.can_handle",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_وستي_ساورك_OSTI_ساورك": "paper_download_mcp.scihub_core.sources.osti_source.OSTISource",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_وستي_ساورك_OSTI_ساورك_جلب_بدف_ورل": "paper_download_mcp.scihub_core.sources.osti_source.OSTISource.get_pdf_url",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_وستي_ساورك_OSTI_ساورك_كان_هاندل": "paper_download_mcp.scihub_core.sources.osti_source.OSTISource.can_handle",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_ونبيوال_ساورك_ونبيوال_ساورك": "paper_download_mcp.scihub_core.sources.unpaywall_source.UnpaywallSource",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_ونبيوال_ساورك_ونبيوال_ساورك_جلب_بدف_ورل": "paper_download_mcp.scihub_core.sources.unpaywall_source.UnpaywallSource.get_pdf_url",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_ونبيوال_ساورك_ونبيوال_ساورك_جلب_مخزّن_ميتاداتا": "paper_download_mcp.scihub_core.sources.unpaywall_source.UnpaywallSource.get_cached_metadata",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_ونبيوال_ساورك_ونبيوال_ساورك_جلب_ميتاداتا": "paper_download_mcp.scihub_core.sources.unpaywall_source.UnpaywallSource.get_metadata",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_ونبيوال_ساورك_ونبيوال_ساورك_كان_هاندل": "paper_download_mcp.scihub_core.sources.unpaywall_source.UnpaywallSource.can_handle",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_يوروب_بمك_ساورك_يوروب_PMC_ساورك": "paper_download_mcp.scihub_core.sources.europe_pmc_source.EuropePMCSource",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_يوروب_بمك_ساورك_يوروب_PMC_ساورك_جلب_بدف_ورل": "paper_download_mcp.scihub_core.sources.europe_pmc_source.EuropePMCSource.get_pdf_url",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_يوروب_بمك_ساورك_يوروب_PMC_ساورك_جلب_ميتاداتا": "paper_download_mcp.scihub_core.sources.europe_pmc_source.EuropePMCSource.get_metadata",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_يوروب_بمك_ساورك_يوروب_PMC_ساورك_كان_هاندل": "paper_download_mcp.scihub_core.sources.europe_pmc_source.EuropePMCSource.can_handle",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_يوروب_بمك_و_ساورك_يوروب_PMCOA_ساورك": "paper_download_mcp.scihub_core.sources.europe_pmc_oa_source.EuropePMCOASource",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_يوروب_بمك_و_ساورك_يوروب_PMCOA_ساورك_جلب_بدف_ورل": "paper_download_mcp.scihub_core.sources.europe_pmc_oa_source.EuropePMCOASource.get_pdf_url",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_يوروب_بمك_و_ساورك_يوروب_PMCOA_ساورك_جلب_ميتاداتا": "paper_download_mcp.scihub_core.sources.europe_pmc_oa_source.EuropePMCOASource.get_metadata",
    "بابير_دونلود_مكب_سيهوب_كور_ساورسيس_يوروب_بمك_و_ساورك_يوروب_PMCOA_ساورك_كان_هاندل": "paper_download_mcp.scihub_core.sources.europe_pmc_oa_source.EuropePMCOASource.can_handle",
    "بابير_دونلود_مكب_سيهوب_كور_سيهوب_دل_ريفاكتوريد_سي_هوب_دونلودير": "paper_download_mcp.scihub_core.scihub_dl_refactored.SciHubDownloader",
    "بابير_دونلود_مكب_سيهوب_كور_سيهوب_دل_ريفاكتوريد_سي_هوب_دونلودير_دونلود_بابير": "paper_download_mcp.scihub_core.scihub_dl_refactored.SciHubDownloader.download_paper",
    "بابير_دونلود_مكب_سيهوب_كور_سيهوب_دل_ريفاكتوريد_سي_هوب_دونلودير_دونلود_فروم_ملف": "paper_download_mcp.scihub_core.scihub_dl_refactored.SciHubDownloader.download_from_file",
    "بابير_دونلود_مكب_سيهوب_كور_سيهوب_دل_ريفاكتوريد_مين": "paper_download_mcp.scihub_core.scihub_dl_refactored.main",
    "بابير_دونلود_مكب_سيهوب_كور_كلينت_سي_هوب_كلينت": "paper_download_mcp.scihub_core.client.SciHubClient",
    "بابير_دونلود_مكب_سيهوب_كور_كلينت_سي_هوب_كلينت_دونلود_بابير": "paper_download_mcp.scihub_core.client.SciHubClient.download_paper",
    "بابير_دونلود_مكب_سيهوب_كور_كلينت_سي_هوب_كلينت_دونلود_فروم_ملف": "paper_download_mcp.scihub_core.client.SciHubClient.download_from_file",
    "بابير_دونلود_مكب_سيهوب_كور_كور_بارسير_كونتينت_بارسير": "paper_download_mcp.scihub_core.core.parser.ContentParser",
    "بابير_دونلود_مكب_سيهوب_كور_كور_بارسير_كونتينت_بارسير_يكستراكت_دونلود_ورل": "paper_download_mcp.scihub_core.core.parser.ContentParser.extract_download_url",
    "بابير_دونلود_مكب_سيهوب_كور_كور_بدف_لينك_يكستراكتور_ديريف_بوبليشير_بدف_كانديداتيس": "paper_download_mcp.scihub_core.core.pdf_link_extractor.derive_publisher_pdf_candidates",
    "بابير_دونلود_مكب_سيهوب_كور_كور_بدف_لينك_يكستراكتور_شاولد_تري_هتمل_لاندينج": "paper_download_mcp.scihub_core.core.pdf_link_extractor.should_try_html_landing",
    "بابير_دونلود_مكب_سيهوب_كور_كور_بدف_لينك_يكستراكتور_يكستراكت_بدف_كانديداتيس": "paper_download_mcp.scihub_core.core.pdf_link_extractor.extract_pdf_candidates",
    "بابير_دونلود_مكب_سيهوب_كور_كور_بدف_لينك_يكستراكتور_يكستراكت_رانكيد_بدف_كانديداتيس": "paper_download_mcp.scihub_core.core.pdf_link_extractor.extract_ranked_pdf_candidates",
    "بابير_دونلود_مكب_سيهوب_كور_كور_دونلودير_HTML_ريسبونس_خطأ": "paper_download_mcp.scihub_core.core.downloader.HTMLResponseError",
    "بابير_دونلود_مكب_سيهوب_كور_كور_دونلودير_ملف_دونلودير": "paper_download_mcp.scihub_core.core.downloader.FileDownloader",
    "بابير_دونلود_مكب_سيهوب_كور_كور_دونلودير_ملف_دونلودير_امسح_تراك_كونتيكست": "paper_download_mcp.scihub_core.core.downloader.FileDownloader.clear_trace_context",
    "بابير_دونلود_مكب_سيهوب_كور_كور_دونلودير_ملف_دونلودير_بروب_بدف_ورل": "paper_download_mcp.scihub_core.core.downloader.FileDownloader.probe_pdf_url",
    "بابير_دونلود_مكب_سيهوب_كور_كور_دونلودير_ملف_دونلودير_بوش_تراك_كونتيكست": "paper_download_mcp.scihub_core.core.downloader.FileDownloader.push_trace_context",
    "بابير_دونلود_مكب_سيهوب_كور_كور_دونلودير_ملف_دونلودير_جلب_باج_كونتينت": "paper_download_mcp.scihub_core.core.downloader.FileDownloader.get_page_content",
    "بابير_دونلود_مكب_سيهوب_كور_كور_دونلودير_ملف_دونلودير_دونلود_ملف": "paper_download_mcp.scihub_core.core.downloader.FileDownloader.download_file",
    "بابير_دونلود_مكب_سيهوب_كور_كور_دوي_بروسيسور_DOI_بروسيسور": "paper_download_mcp.scihub_core.core.doi_processor.DOIProcessor",
    "بابير_دونلود_مكب_سيهوب_كور_كور_دوي_بروسيسور_DOI_بروسيسور_فورمات_دوي_فور_ورل": "paper_download_mcp.scihub_core.core.doi_processor.DOIProcessor.format_doi_for_url",
    "بابير_دونلود_مكب_سيهوب_كور_كور_دوي_بروسيسور_DOI_بروسيسور_نورماليز_دوي": "paper_download_mcp.scihub_core.core.doi_processor.DOIProcessor.normalize_doi",
    "بابير_دونلود_مكب_سيهوب_كور_كور_ساورك_ماناجير_ساورك_ماناجير": "paper_download_mcp.scihub_core.core.source_manager.SourceManager",
    "بابير_دونلود_مكب_سيهوب_كور_كور_ساورك_ماناجير_ساورك_ماناجير_جلب_بدف_ورل": "paper_download_mcp.scihub_core.core.source_manager.SourceManager.get_pdf_url",
    "بابير_دونلود_مكب_سيهوب_كور_كور_ساورك_ماناجير_ساورك_ماناجير_جلب_بدف_ورل_ويث_ميتاداتا": "paper_download_mcp.scihub_core.core.source_manager.SourceManager.get_pdf_url_with_metadata",
    "بابير_دونلود_مكب_سيهوب_كور_كور_ساورك_ماناجير_ساورك_ماناجير_جلب_بدف_ورل_ويث_ميتاداتا_اند_تراك": "paper_download_mcp.scihub_core.core.source_manager.SourceManager.get_pdf_url_with_metadata_and_trace",
    "بابير_دونلود_مكب_سيهوب_كور_كور_ساورك_ماناجير_ساورك_ماناجير_جلب_ساورك_سلسلة": "paper_download_mcp.scihub_core.core.source_manager.SourceManager.get_source_chain",
    "بابير_دونلود_مكب_سيهوب_كور_كور_سنة_ديتيكتور_سنة_ديتيكتور": "paper_download_mcp.scihub_core.core.year_detector.YearDetector",
    "بابير_دونلود_مكب_سيهوب_كور_كور_سنة_ديتيكتور_سنة_ديتيكتور_جلب_سنة": "paper_download_mcp.scihub_core.core.year_detector.YearDetector.get_year",
    "بابير_دونلود_مكب_سيهوب_كور_كور_ملف_ماناجير_ملف_ماناجير": "paper_download_mcp.scihub_core.core.file_manager.FileManager",
    "بابير_دونلود_مكب_سيهوب_كور_كور_ملف_ماناجير_ملف_ماناجير_جلب_اوتبوت_مسار": "paper_download_mcp.scihub_core.core.file_manager.FileManager.get_output_path",
    "بابير_دونلود_مكب_سيهوب_كور_كور_ملف_ماناجير_ملف_ماناجير_جينيرات_فيلينام": "paper_download_mcp.scihub_core.core.file_manager.FileManager.generate_filename",
    "بابير_دونلود_مكب_سيهوب_كور_كور_ملف_ماناجير_ملف_ماناجير_جينيرات_فيلينام_فروم_ورل": "paper_download_mcp.scihub_core.core.file_manager.FileManager.generate_filename_from_url",
    "بابير_دونلود_مكب_سيهوب_كور_كور_ملف_ماناجير_ملف_ماناجير_فاليدات_ملف": "paper_download_mcp.scihub_core.core.file_manager.FileManager.validate_file",
    "بابير_دونلود_مكب_سيهوب_كور_كور_ميرور_ماناجير_ميرور_ماناجير": "paper_download_mcp.scihub_core.core.mirror_manager.MirrorManager",
    "بابير_دونلود_مكب_سيهوب_كور_كور_ميرور_ماناجير_ميرور_ماناجير_تيست_كل_ميرورس": "paper_download_mcp.scihub_core.core.mirror_manager.MirrorManager.test_all_mirrors",
    "بابير_دونلود_مكب_سيهوب_كور_كور_ميرور_ماناجير_ميرور_ماناجير_جلب_وركينج_ميرور": "paper_download_mcp.scihub_core.core.mirror_manager.MirrorManager.get_working_mirror",
    "بابير_دونلود_مكب_سيهوب_كور_كور_ميرور_ماناجير_ميرور_ماناجير_مارك_فيليد": "paper_download_mcp.scihub_core.core.mirror_manager.MirrorManager.mark_failed",
    "بابير_دونلود_مكب_سيهوب_كور_كور_ميرور_ماناجير_ميرور_ماناجير_ينفاليدات_ذاكرة_مؤقتة": "paper_download_mcp.scihub_core.core.mirror_manager.MirrorManager.invalidate_cache",
    "بابير_دونلود_مكب_سيهوب_كور_كونفيرتيرس_بدف_إلى_مد_بدف_إلى_ماركدون_كونفيرتير": "paper_download_mcp.scihub_core.converters.pdf_to_md.PdfToMarkdownConverter",
    "بابير_دونلود_مكب_سيهوب_كور_كونفيرتيرس_بدف_إلى_مد_بدف_إلى_ماركدون_كونفيرتير_كونفيرت": "paper_download_mcp.scihub_core.converters.pdf_to_md.PdfToMarkdownConverter.convert",
    "بابير_دونلود_مكب_سيهوب_كور_كونفيرتيرس_بدف_إلى_مد_ماركدون_كونفيرت_خيارات": "paper_download_mcp.scihub_core.converters.pdf_to_md.MarkdownConvertOptions",
    "بابير_دونلود_مكب_سيهوب_كور_كونفيرتيرس_بيموبدف_4_لم_كونفيرتير_بيموبدف_4_لم_كونفيرتير": "paper_download_mcp.scihub_core.converters.pymupdf4llm_converter.Pymupdf4llmConverter",
    "بابير_دونلود_مكب_سيهوب_كور_كونفيرتيرس_بيموبدف_4_لم_كونفيرتير_بيموبدف_4_لم_كونفيرتير_كونفيرت": "paper_download_mcp.scihub_core.converters.pymupdf4llm_converter.Pymupdf4llmConverter.convert",
    "بابير_دونلود_مكب_سيهوب_كور_موديلس_دونلود_بروجريس": "paper_download_mcp.scihub_core.models.DownloadProgress",
    "بابير_دونلود_مكب_سيهوب_كور_موديلس_دونلود_نتيجة": "paper_download_mcp.scihub_core.models.DownloadResult",
    "بابير_دونلود_مكب_سيهوب_كور_ميتاداتا_وتيلس_جينيرات_فيلينام_فروم_ميتاداتا": "paper_download_mcp.scihub_core.metadata_utils.generate_filename_from_metadata",
    "بابير_دونلود_مكب_سيهوب_كور_ميتاداتا_وتيلس_يكستراكت_ميتاداتا": "paper_download_mcp.scihub_core.metadata_utils.extract_metadata",
    "بابير_دونلود_مكب_سيهوب_كور_نيتورك_سيسيون_باسيك_سيسيون": "paper_download_mcp.scihub_core.network.session.BasicSession",
    "بابير_دونلود_مكب_سيهوب_كور_نيتورك_سيسيون_باسيك_سيسيون_جلب": "paper_download_mcp.scihub_core.network.session.BasicSession.get",
    "بابير_دونلود_مكب_سيهوب_كور_نيتورك_سيسيون_ستيلث_إعداد": "paper_download_mcp.scihub_core.network.session.StealthConfig",
    "بابير_دونلود_مكب_سيهوب_كور_نيتورك_سيسيون_ستيلث_سيسيون": "paper_download_mcp.scihub_core.network.session.StealthSession",
    "بابير_دونلود_مكب_سيهوب_كور_نيتورك_سيسيون_ستيلث_سيسيون_جلب": "paper_download_mcp.scihub_core.network.session.StealthSession.get",
    "بابير_دونلود_مكب_فورماتيرس_فورمات_باتش_ريسولتس": "paper_download_mcp.formatters.format_batch_results",
    "بابير_دونلود_مكب_فورماتيرس_فورمات_دونلود_نتيجة": "paper_download_mcp.formatters.format_download_result",
    "بابير_دونلود_مكب_فورماتيرس_فورمات_ميتاداتا": "paper_download_mcp.formatters.format_metadata",
    "بابير_دونلود_مكب_موديلس_باتش_دونلود_ينبوت": "paper_download_mcp.models.BatchDownloadInput",
    "بابير_دونلود_مكب_موديلس_جلب_ميتاداتا_ينبوت": "paper_download_mcp.models.GetMetadataInput",
    "بابير_دونلود_مكب_موديلس_دونلود_بابير_ينبوت": "paper_download_mcp.models.DownloadPaperInput",
    "بابير_دونلود_مكب_موديلس_دونلود_نتيجة": "paper_download_mcp.models.DownloadResult",
    "بابير_دونلود_مكب_موديلس_دونلود_نتيجة_إلى_قاموس": "paper_download_mcp.models.DownloadResult.to_dict",
}

PAPER_DOWNLOAD_MCP_CONSTS = {
    "بابير_دونلود_مكب_رونتيم_فالباك_اوتبوت_DIR": "paper_download_mcp.runtime.FALLBACK_OUTPUT_DIR",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_سيتينجس_سيتينجس_CHUNK_SIZE": "paper_download_mcp.scihub_core.config.settings.Settings.CHUNK_SIZE",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_سيتينجس_سيتينجس_LOG_فورمات": "paper_download_mcp.scihub_core.config.settings.Settings.LOG_FORMAT",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_سيتينجس_سيتينجس_MAX_TITLE_طول": "paper_download_mcp.scihub_core.config.settings.Settings.MAX_TITLE_LENGTH",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_سيتينجس_سيتينجس_MAX_فيلينام_طول": "paper_download_mcp.scihub_core.config.settings.Settings.MAX_FILENAME_LENGTH",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_سيتينجس_سيتينجس_MIN_FILE_SIZE": "paper_download_mcp.scihub_core.config.settings.Settings.MIN_FILE_SIZE",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_سيتينجس_سيتينجس_YEAR_ثريشولد": "paper_download_mcp.scihub_core.config.settings.Settings.YEAR_THRESHOLD",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_سيتينجس_سيتينجس_افتراضي_اوتبوت_DIR": "paper_download_mcp.scihub_core.config.settings.Settings.DEFAULT_OUTPUT_DIR",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_سيتينجس_سيتينجس_افتراضي_باراليل": "paper_download_mcp.scihub_core.config.settings.Settings.DEFAULT_PARALLEL",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_سيتينجس_سيتينجس_افتراضي_ريتريس": "paper_download_mcp.scihub_core.config.settings.Settings.DEFAULT_RETRIES",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_سيتينجس_سيتينجس_افتراضي_مهلة": "paper_download_mcp.scihub_core.config.settings.Settings.DEFAULT_TIMEOUT",
    "بابير_دونلود_مكب_سيهوب_كور_إعداد_سيتينجس_سيتينجس_ينابل_YEAR_راوتينج": "paper_download_mcp.scihub_core.config.settings.Settings.ENABLE_YEAR_ROUTING",
    "بابير_دونلود_مكب_سيهوب_كور_كور_دوي_بروسيسور_DOI_بروسيسور_DOI_باتيرن": "paper_download_mcp.scihub_core.core.doi_processor.DOIProcessor.DOI_PATTERN",
    "بابير_دونلود_مكب_سيهوب_كور_كور_ساورك_ماناجير_باراليل_QUERY_وركيرس": "paper_download_mcp.scihub_core.core.source_manager.PARALLEL_QUERY_WORKERS",
    "بابير_دونلود_مكب_سيهوب_كور_كور_ساورك_ماناجير_باراليل_QUERY_ينابليد": "paper_download_mcp.scihub_core.core.source_manager.PARALLEL_QUERY_ENABLED",
    "بابير_دونلود_مكب_سيهوب_كور_كور_ميرور_ماناجير_ميرور_TEST_مهلة": "paper_download_mcp.scihub_core.core.mirror_manager.MIRROR_TEST_TIMEOUT",
    "بابير_دونلود_مكب_سيهوب_كور_نيتورك_سيسيون_ستيلث_إعداد_BURST_DELAY": "paper_download_mcp.scihub_core.network.session.StealthConfig.BURST_DELAY",
    "بابير_دونلود_مكب_سيهوب_كور_نيتورك_سيسيون_ستيلث_إعداد_MAX_DELAY": "paper_download_mcp.scihub_core.network.session.StealthConfig.MAX_DELAY",
    "بابير_دونلود_مكب_سيهوب_كور_نيتورك_سيسيون_ستيلث_إعداد_MAX_ريكويستس_PER_دقيقة": "paper_download_mcp.scihub_core.network.session.StealthConfig.MAX_REQUESTS_PER_MINUTE",
    "بابير_دونلود_مكب_سيهوب_كور_نيتورك_سيسيون_ستيلث_إعداد_MAX_ريكويستس_PER_سيسيون": "paper_download_mcp.scihub_core.network.session.StealthConfig.MAX_REQUESTS_PER_SESSION",
    "بابير_دونلود_مكب_سيهوب_كور_نيتورك_سيسيون_ستيلث_إعداد_MIN_DELAY": "paper_download_mcp.scihub_core.network.session.StealthConfig.MIN_DELAY",
    "بابير_دونلود_مكب_سيهوب_كور_نيتورك_سيسيون_ستيلث_إعداد_سيسيون_كولدون": "paper_download_mcp.scihub_core.network.session.StealthConfig.SESSION_COOLDOWN",
}

IMPORT_MODULES = ['paper_download_mcp', 'paper_download_mcp.adapters.core_results', 'paper_download_mcp.formatters', 'paper_download_mcp.models', 'paper_download_mcp.runtime', 'paper_download_mcp.scihub_core.build', 'paper_download_mcp.scihub_core.client', 'paper_download_mcp.scihub_core.config.auto_tuning', 'paper_download_mcp.scihub_core.config.mirrors', 'paper_download_mcp.scihub_core.config.settings', 'paper_download_mcp.scihub_core.config.user_config', 'paper_download_mcp.scihub_core.converters.pdf_to_md', 'paper_download_mcp.scihub_core.converters.pymupdf4llm_converter', 'paper_download_mcp.scihub_core.core.doi_processor', 'paper_download_mcp.scihub_core.core.downloader', 'paper_download_mcp.scihub_core.core.file_manager', 'paper_download_mcp.scihub_core.core.mirror_manager', 'paper_download_mcp.scihub_core.core.parser', 'paper_download_mcp.scihub_core.core.pdf_link_extractor', 'paper_download_mcp.scihub_core.core.source_manager', 'paper_download_mcp.scihub_core.core.year_detector', 'paper_download_mcp.scihub_core.metadata_utils', 'paper_download_mcp.scihub_core.models', 'paper_download_mcp.scihub_core.network.session', 'paper_download_mcp.scihub_core.scihub_dl_refactored', 'paper_download_mcp.scihub_core.sources.arxiv_source', 'paper_download_mcp.scihub_core.sources.base', 'paper_download_mcp.scihub_core.sources.base_oai_source', 'paper_download_mcp.scihub_core.sources.core_source', 'paper_download_mcp.scihub_core.sources.direct_pdf_source', 'paper_download_mcp.scihub_core.sources.europe_pmc_oa_source', 'paper_download_mcp.scihub_core.sources.europe_pmc_source', 'paper_download_mcp.scihub_core.sources.html_landing_source', 'paper_download_mcp.scihub_core.sources.openaire_source', 'paper_download_mcp.scihub_core.sources.openalex_source', 'paper_download_mcp.scihub_core.sources.osti_source', 'paper_download_mcp.scihub_core.sources.pmc_source', 'paper_download_mcp.scihub_core.sources.scihub_source', 'paper_download_mcp.scihub_core.sources.semantic_scholar_source', 'paper_download_mcp.scihub_core.sources.unpaywall_source', 'paper_download_mcp.services.download_service', 'paper_download_mcp.services.metadata_service']
IMPORT_CHECK = r"(?<![\w.])(?:paper_download_mcp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PAPER_DOWNLOAD_MCP_HELP = [
    "# paper_download_mcp - مكتبة paper_download_mcp للغة APL",
]

_PAPER_DOWNLOAD_MCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _paper_download_mcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PAPER_DOWNLOAD_MCP_CONSTS:
        return PAPER_DOWNLOAD_MCP_CONSTS[word]
    if word in PAPER_DOWNLOAD_MCP_FUNCS:
        return PAPER_DOWNLOAD_MCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PAPER_DOWNLOAD_MCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PAPER_DOWNLOAD_MCP_TOKEN.sub(_paper_download_mcp_replace, text)
