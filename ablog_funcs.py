"""مولّد تلقائياً — مكتبة ablog لـ APL.

مكتبة ablog للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ablog، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ABLOG_FUNCS = {
    "إيه_بلوج_إعداد_ينيتيد": "ablog.config_inited",
    "إيه_بلوج_انتشور": "ablog.anchor",
    "إيه_بلوج_بدء_ابلوج_بدء": "ablog.start.ablog_start",
    "إيه_بلوج_بدء_اسك_وسير": "ablog.start.ask_user",
    "إيه_بلوج_بدء_جينيرات": "ablog.start.generate",
    "إيه_بلوج_بدء_و": "ablog.start.w",
    "إيه_بلوج_بلوج_بلوج": "ablog.blog.Blog",
    "إيه_بلوج_بلوج_بلوج_باج_ميكسين": "ablog.blog.BlogPageMixin",
    "إيه_بلوج_بلوج_بلوج_باج_ورل": "ablog.blog.Blog.page_url",
    "إيه_بلوج_بلوج_بلوج_باج_يد": "ablog.blog.Blog.page_id",
    "إيه_بلوج_بلوج_بلوج_ريجيستير": "ablog.blog.Blog.register",
    "إيه_بلوج_بلوج_بلوج_ريسينت": "ablog.blog.Blog.recent",
    "إيه_بلوج_بلوج_بوست": "ablog.blog.Post",
    "إيه_بلوج_بلوج_بوست_إلى_هتمل": "ablog.blog.Post.to_html",
    "إيه_بلوج_بلوج_ريفيس_بيندينج_كسريفس": "ablog.blog.revise_pending_xrefs",
    "إيه_بلوج_بلوج_ريكوير_إعداد_فول_اسم_لينك_قاموس": "ablog.blog.require_config_full_name_link_dict",
    "إيه_بلوج_بلوج_ريكوير_إعداد_نص_ور_قائمة_لوكوب": "ablog.blog.require_config_str_or_list_lookup",
    "إيه_بلوج_بلوج_ريكوير_إعداد_نوع": "ablog.blog.require_config_type",
    "إيه_بلوج_بلوج_سلوجيفي": "ablog.blog.slugify",
    "إيه_بلوج_بلوج_كاتالوج": "ablog.blog.Catalog",
    "إيه_بلوج_بلوج_كاتالوج_أضف": "ablog.blog.Catalog.add",
    "إيه_بلوج_بلوج_كوليكتيون": "ablog.blog.Collection",
    "إيه_بلوج_بلوج_كوليكتيون_أضف": "ablog.blog.Collection.add",
    "إيه_بلوج_بلوج_كوليكتيون_ريلسيز": "ablog.blog.Collection.relsize",
    "إيه_بلوج_بلوج_لينك_بوستس": "ablog.blog.link_posts",
    "إيه_بلوج_بلوج_هتمل_بويلدير_اكتب_دوك": "ablog.blog.html_builder_write_doc",
    "إيه_بلوج_بلوج_وس_مسار_اربط": "ablog.blog.os_path_join",
    "إيه_بلوج_بوست_بروسيس_بوستس": "ablog.post.process_posts",
    "إيه_بلوج_بوست_بروسيس_بوستليست": "ablog.post.process_postlist",
    "إيه_بلوج_بوست_بورج_بوستس": "ablog.post.purge_posts",
    "إيه_بلوج_بوست_بوست_ديريكتيف": "ablog.post.PostDirective",
    "إيه_بلوج_بوست_بوست_ديريكتيف_شغّل": "ablog.post.PostDirective.run",
    "إيه_بلوج_بوست_بوست_قائمة": "ablog.post.PostList",
    "إيه_بلوج_بوست_بوست_قائمة_ديريكتيف": "ablog.post.PostListDirective",
    "إيه_بلوج_بوست_بوست_قائمة_ديريكتيف_شغّل": "ablog.post.PostListDirective.run",
    "إيه_بلوج_بوست_بوست_نود": "ablog.post.PostNode",
    "إيه_بلوج_بوست_تشيك_فرونت_ماتير": "ablog.post.CheckFrontMatter",
    "إيه_بلوج_بوست_تشيك_فرونت_ماتير_ابلي": "ablog.post.CheckFrontMatter.apply",
    "إيه_بلوج_بوست_جينيرات_اتوم_فيدس": "ablog.post.generate_atom_feeds",
    "إيه_بلوج_بوست_جينيرات_ارتشيف_باجيس": "ablog.post.generate_archive_pages",
    "إيه_بلوج_بوست_حدّث_ديريكتيف": "ablog.post.UpdateDirective",
    "إيه_بلوج_بوست_حدّث_ديريكتيف_شغّل": "ablog.post.UpdateDirective.run",
    "إيه_بلوج_بوست_حدّث_نود": "ablog.post.UpdateNode",
    "إيه_بلوج_بوست_ريجيستير_بوستس": "ablog.post.register_posts",
    "إيه_بلوج_بوست_ميسينج_ريفيرينك": "ablog.post.missing_reference",
    "إيه_بلوج_بويلدير_سوبورت": "ablog.builder_support",
    "إيه_بلوج_بويلدير_ينيتيد": "ablog.builder_inited",
    "إيه_بلوج_جلب_هتمل_تيمبلاتيس_مسار": "ablog.get_html_templates_path",
    "إيه_بلوج_سيتوب": "ablog.setup",
    "إيه_بلوج_كوماندس_ابلوج_بوست": "ablog.commands.ablog_post",
    "إيه_بلوج_كوماندس_ابلوج_بويلد": "ablog.commands.ablog_build",
    "إيه_بلوج_كوماندس_ابلوج_ديبلوي": "ablog.commands.ablog_deploy",
    "إيه_بلوج_كوماندس_ابلوج_سيرف": "ablog.commands.ablog_serve",
    "إيه_بلوج_كوماندس_ابلوج_كلين": "ablog.commands.ablog_clean",
    "إيه_بلوج_كوماندس_ابلوج_مين": "ablog.commands.ablog_main",
    "إيه_بلوج_كوماندس_ارج": "ablog.commands.arg",
    "إيه_بلوج_كوماندس_ارج_دوكتريس": "ablog.commands.arg_doctrees",
    "إيه_بلوج_كوماندس_ارج_ويبسيت": "ablog.commands.arg_website",
    "إيه_بلوج_كوماندس_اقرأ_كونف": "ablog.commands.read_conf",
    "إيه_بلوج_كوماندس_جد_كونفدير": "ablog.commands.find_confdir",
    "إيه_بلوج_كوماندس_كمد": "ablog.commands.cmd",
    "إيه_بلوج_هتمل_باج_كونتيكست": "ablog.html_page_context",
}

ABLOG_CONSTS = {
    "إيه_بلوج_بدء_ABLOG_ABOUT": "ablog.start.ABLOG_ABOUT",
    "إيه_بلوج_بدء_ABLOG_CONF": "ablog.start.ABLOG_CONF",
    "إيه_بلوج_بدء_ABLOG_INDEX": "ablog.start.ABLOG_INDEX",
    "إيه_بلوج_بدء_ABLOG_POST": "ablog.start.ABLOG_POST",
    "إيه_بلوج_بكجدير": "ablog.PKGDIR",
    "إيه_بلوج_بلوج_DEBUG": "ablog.blog.DEBUG",
    "إيه_بلوج_بوست_ميساج_كاتالوج_NAME": "ablog.post.MESSAGE_CATALOG_NAME",
    "إيه_بلوج_كوماندس_POST_تيمبلات": "ablog.commands.POST_TEMPLATE",
    "إيه_بلوج_كوماندس_بويلدير": "ablog.commands.BUILDDIR",
    "إيه_بلوج_كوماندس_دوكتريس": "ablog.commands.DOCTREES",
    "إيه_بلوج_ميساج_كاتالوج_NAME": "ablog.MESSAGE_CATALOG_NAME",
}

IMPORT_MODULES = ['ablog', 'ablog.blog', 'ablog.commands', 'ablog.post', 'ablog.start']
IMPORT_CHECK = r"(?<![\w.])(?:ablog)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ABLOG_HELP = [
    "# ablog - مكتبة ablog للغة APL",
]

_ABLOG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ablog_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ABLOG_CONSTS:
        return ABLOG_CONSTS[word]
    if word in ABLOG_FUNCS:
        return ABLOG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ABLOG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ABLOG_TOKEN.sub(_ablog_replace, text)
