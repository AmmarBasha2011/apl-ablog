Last updated: 2026-12-18

# مكتبة ablog للغة APL

مكتبة ablog للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ablog`.

## التثبيت

```
عمار مكتبة تحميل ablog
```

أو من داخل مشروعك:

```apl
استورد ablog
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ablog`، فلازم تكون متسطبة:

```
pip install ablog
```

## الكلمات اللي بتضيفها

**73 عنصراً عربياً** (الدوال: 62، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `إيه_بلوج_إعداد_ينيتيد` | `ablog.config_inited` | دالة |
| `إيه_بلوج_انتشور` | `ablog.anchor` | دالة |
| `إيه_بلوج_بدء_ابلوج_بدء` | `ablog.start.ablog_start` | دالة |
| `إيه_بلوج_بدء_اسك_وسير` | `ablog.start.ask_user` | دالة |
| `إيه_بلوج_بدء_جينيرات` | `ablog.start.generate` | دالة |
| `إيه_بلوج_بدء_و` | `ablog.start.w` | دالة |
| `إيه_بلوج_بلوج_بلوج` | `ablog.blog.Blog` | دالة |
| `إيه_بلوج_بلوج_بلوج_باج_ميكسين` | `ablog.blog.BlogPageMixin` | دالة |
| `إيه_بلوج_بلوج_بلوج_باج_ورل` | `ablog.blog.Blog.page_url` | دالة |
| `إيه_بلوج_بلوج_بلوج_باج_يد` | `ablog.blog.Blog.page_id` | دالة |
| `إيه_بلوج_بلوج_بلوج_ريجيستير` | `ablog.blog.Blog.register` | دالة |
| `إيه_بلوج_بلوج_بلوج_ريسينت` | `ablog.blog.Blog.recent` | دالة |
| `إيه_بلوج_بلوج_بوست` | `ablog.blog.Post` | دالة |
| `إيه_بلوج_بلوج_بوست_إلى_هتمل` | `ablog.blog.Post.to_html` | دالة |
| `إيه_بلوج_بلوج_ريفيس_بيندينج_كسريفس` | `ablog.blog.revise_pending_xrefs` | دالة |
| `إيه_بلوج_بلوج_ريكوير_إعداد_فول_اسم_لينك_قاموس` | `ablog.blog.require_config_full_name_link_dict` | دالة |
| `إيه_بلوج_بلوج_ريكوير_إعداد_نص_ور_قائمة_لوكوب` | `ablog.blog.require_config_str_or_list_lookup` | دالة |
| `إيه_بلوج_بلوج_ريكوير_إعداد_نوع` | `ablog.blog.require_config_type` | دالة |
| `إيه_بلوج_بلوج_سلوجيفي` | `ablog.blog.slugify` | دالة |
| `إيه_بلوج_بلوج_كاتالوج` | `ablog.blog.Catalog` | دالة |
| `إيه_بلوج_بلوج_كاتالوج_أضف` | `ablog.blog.Catalog.add` | دالة |
| `إيه_بلوج_بلوج_كوليكتيون` | `ablog.blog.Collection` | دالة |
| `إيه_بلوج_بلوج_كوليكتيون_أضف` | `ablog.blog.Collection.add` | دالة |
| `إيه_بلوج_بلوج_كوليكتيون_ريلسيز` | `ablog.blog.Collection.relsize` | دالة |
| `إيه_بلوج_بلوج_لينك_بوستس` | `ablog.blog.link_posts` | دالة |
| `إيه_بلوج_بلوج_هتمل_بويلدير_اكتب_دوك` | `ablog.blog.html_builder_write_doc` | دالة |
| `إيه_بلوج_بلوج_وس_مسار_اربط` | `ablog.blog.os_path_join` | دالة |
| `إيه_بلوج_بوست_بروسيس_بوستس` | `ablog.post.process_posts` | دالة |
| `إيه_بلوج_بوست_بروسيس_بوستليست` | `ablog.post.process_postlist` | دالة |
| `إيه_بلوج_بوست_بورج_بوستس` | `ablog.post.purge_posts` | دالة |
| `إيه_بلوج_بوست_بوست_ديريكتيف` | `ablog.post.PostDirective` | دالة |
| `إيه_بلوج_بوست_بوست_ديريكتيف_شغّل` | `ablog.post.PostDirective.run` | دالة |
| `إيه_بلوج_بوست_بوست_قائمة` | `ablog.post.PostList` | دالة |
| `إيه_بلوج_بوست_بوست_قائمة_ديريكتيف` | `ablog.post.PostListDirective` | دالة |
| `إيه_بلوج_بوست_بوست_قائمة_ديريكتيف_شغّل` | `ablog.post.PostListDirective.run` | دالة |
| `إيه_بلوج_بوست_بوست_نود` | `ablog.post.PostNode` | دالة |
| `إيه_بلوج_بوست_تشيك_فرونت_ماتير` | `ablog.post.CheckFrontMatter` | دالة |
| `إيه_بلوج_بوست_تشيك_فرونت_ماتير_ابلي` | `ablog.post.CheckFrontMatter.apply` | دالة |
| `إيه_بلوج_بوست_جينيرات_اتوم_فيدس` | `ablog.post.generate_atom_feeds` | دالة |
| `إيه_بلوج_بوست_جينيرات_ارتشيف_باجيس` | `ablog.post.generate_archive_pages` | دالة |
| `إيه_بلوج_بوست_حدّث_ديريكتيف` | `ablog.post.UpdateDirective` | دالة |
| `إيه_بلوج_بوست_حدّث_ديريكتيف_شغّل` | `ablog.post.UpdateDirective.run` | دالة |
| `إيه_بلوج_بوست_حدّث_نود` | `ablog.post.UpdateNode` | دالة |
| `إيه_بلوج_بوست_ريجيستير_بوستس` | `ablog.post.register_posts` | دالة |
| `إيه_بلوج_بوست_ميسينج_ريفيرينك` | `ablog.post.missing_reference` | دالة |
| `إيه_بلوج_بويلدير_سوبورت` | `ablog.builder_support` | دالة |
| `إيه_بلوج_بويلدير_ينيتيد` | `ablog.builder_inited` | دالة |
| `إيه_بلوج_جلب_هتمل_تيمبلاتيس_مسار` | `ablog.get_html_templates_path` | دالة |
| `إيه_بلوج_سيتوب` | `ablog.setup` | دالة |
| `إيه_بلوج_كوماندس_ابلوج_بوست` | `ablog.commands.ablog_post` | دالة |
| `إيه_بلوج_كوماندس_ابلوج_بويلد` | `ablog.commands.ablog_build` | دالة |
| `إيه_بلوج_كوماندس_ابلوج_ديبلوي` | `ablog.commands.ablog_deploy` | دالة |
| `إيه_بلوج_كوماندس_ابلوج_سيرف` | `ablog.commands.ablog_serve` | دالة |
| `إيه_بلوج_كوماندس_ابلوج_كلين` | `ablog.commands.ablog_clean` | دالة |
| `إيه_بلوج_كوماندس_ابلوج_مين` | `ablog.commands.ablog_main` | دالة |
| `إيه_بلوج_كوماندس_ارج` | `ablog.commands.arg` | دالة |
| `إيه_بلوج_كوماندس_ارج_دوكتريس` | `ablog.commands.arg_doctrees` | دالة |
| `إيه_بلوج_كوماندس_ارج_ويبسيت` | `ablog.commands.arg_website` | دالة |
| `إيه_بلوج_كوماندس_اقرأ_كونف` | `ablog.commands.read_conf` | دالة |
| `إيه_بلوج_كوماندس_جد_كونفدير` | `ablog.commands.find_confdir` | دالة |
| `إيه_بلوج_كوماندس_كمد` | `ablog.commands.cmd` | دالة |
| `إيه_بلوج_هتمل_باج_كونتيكست` | `ablog.html_page_context` | دالة |
| `إيه_بلوج_بدء_ABLOG_ABOUT` | `ablog.start.ABLOG_ABOUT` | ثابت |
| `إيه_بلوج_بدء_ABLOG_CONF` | `ablog.start.ABLOG_CONF` | ثابت |
| `إيه_بلوج_بدء_ABLOG_INDEX` | `ablog.start.ABLOG_INDEX` | ثابت |
| `إيه_بلوج_بدء_ABLOG_POST` | `ablog.start.ABLOG_POST` | ثابت |
| `إيه_بلوج_بكجدير` | `ablog.PKGDIR` | ثابت |
| `إيه_بلوج_بلوج_DEBUG` | `ablog.blog.DEBUG` | ثابت |
| `إيه_بلوج_بوست_ميساج_كاتالوج_NAME` | `ablog.post.MESSAGE_CATALOG_NAME` | ثابت |
| `إيه_بلوج_كوماندس_POST_تيمبلات` | `ablog.commands.POST_TEMPLATE` | ثابت |
| `إيه_بلوج_كوماندس_بويلدير` | `ablog.commands.BUILDDIR` | ثابت |
| `إيه_بلوج_كوماندس_دوكتريس` | `ablog.commands.DOCTREES` | ثابت |
| `إيه_بلوج_ميساج_كاتالوج_NAME` | `ablog.MESSAGE_CATALOG_NAME` | ثابت |
