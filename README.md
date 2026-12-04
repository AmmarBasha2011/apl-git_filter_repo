# مكتبة git_filter_repo للغة APL

مكتبة git_filter_repo للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `git_filter_repo`.

## التثبيت

```
عمار مكتبة تحميل git_filter_repo
```

أو من داخل مشروعك:

```apl
استورد git_filter_repo
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `git_filter_repo`، فلازم تكون متسطبة:

```
pip install git-filter-repo
```

## الكلمات اللي بتضيفها

**117 عنصراً عربياً** (الدوال: 117، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جيت_صفّي_ريبو_LFS_وبجيكت_تراكير` | `git_filter_repo.LFSObjectTracker` | دالة |
| `جيت_صفّي_ريبو_LFS_وبجيكت_تراكير_تشيك_اوتبوت_وبجيكت` | `git_filter_repo.LFSObjectTracker.check_output_object` | دالة |
| `جيت_صفّي_ريبو_LFS_وبجيكت_تراكير_تشيك_بلوب_بيانات` | `git_filter_repo.LFSObjectTracker.check_blob_data` | دالة |
| `جيت_صفّي_ريبو_LFS_وبجيكت_تراكير_تشيك_ملف_تشانج_بيانات` | `git_filter_repo.LFSObjectTracker.check_file_change_data` | دالة |
| `جيت_صفّي_ريبو_LFS_وبجيكت_تراكير_جد_كل_لفس_وبجيكتس_ين_ريبو` | `git_filter_repo.LFSObjectTracker.find_all_lfs_objects_in_repo` | دالة |
| `جيت_صفّي_ريبو_الياس` | `git_filter_repo.Alias` | دالة |
| `جيت_صفّي_ريبو_الياس_فرّغ` | `git_filter_repo.Alias.dump` | دالة |
| `جيت_صفّي_ريبو_انسيستري_جراف` | `git_filter_repo.AncestryGraph` | دالة |
| `جيت_صفّي_ريبو_انسيستري_جراف_أضف_كوميت_اند_بارينتس` | `git_filter_repo.AncestryGraph.add_commit_and_parents` | دالة |
| `جيت_صفّي_ريبو_انسيستري_جراف_جلب_بارينت_هاشيس` | `git_filter_repo.AncestryGraph.get_parent_hashes` | دالة |
| `جيت_صفّي_ريبو_انسيستري_جراف_ريكورد_هاش` | `git_filter_repo.AncestryGraph.record_hash` | دالة |
| `جيت_صفّي_ريبو_انسيستري_جراف_ريكورد_يكستيرنال_كوميتس` | `git_filter_repo.AncestryGraph.record_external_commits` | دالة |
| `جيت_صفّي_ريبو_انسيستري_جراف_طبّق_إلى_هاش` | `git_filter_repo.AncestryGraph.map_to_hash` | دالة |
| `جيت_صفّي_ريبو_انسيستري_جراف_هل_انسيستور` | `git_filter_repo.AncestryGraph.is_ancestor` | دالة |
| `جيت_صفّي_ريبو_بروجريس` | `git_filter_repo.Progress` | دالة |
| `جيت_صفّي_ريبو_بروجريس_فرّغ` | `git_filter_repo.Progress.dump` | دالة |
| `جيت_صفّي_ريبو_بروجريس_وريتير` | `git_filter_repo.ProgressWriter` | دالة |
| `جيت_صفّي_ريبو_بروجريس_وريتير_شو` | `git_filter_repo.ProgressWriter.show` | دالة |
| `جيت_صفّي_ريبو_بروجريس_وريتير_فينيش` | `git_filter_repo.ProgressWriter.finish` | دالة |
| `جيت_صفّي_ريبو_بلوب` | `git_filter_repo.Blob` | دالة |
| `جيت_صفّي_ريبو_بلوب_فرّغ` | `git_filter_repo.Blob.dump` | دالة |
| `جيت_صفّي_ريبو_تاج` | `git_filter_repo.Tag` | دالة |
| `جيت_صفّي_ريبو_تاج_فرّغ` | `git_filter_repo.Tag.dump` | دالة |
| `جيت_صفّي_ريبو_تاريخ_إلى_نص` | `git_filter_repo.date_to_string` | دالة |
| `جيت_صفّي_ريبو_تشيكبوينت` | `git_filter_repo.Checkpoint` | دالة |
| `جيت_صفّي_ريبو_تشيكبوينت_فرّغ` | `git_filter_repo.Checkpoint.dump` | دالة |
| `جيت_صفّي_ريبو_ثابت_وقت_زون` | `git_filter_repo.FixedTimeZone` | دالة |
| `جيت_صفّي_ريبو_ثابت_وقت_زون_تزنام` | `git_filter_repo.FixedTimeZone.tzname` | دالة |
| `جيت_صفّي_ريبو_ثابت_وقت_زون_دست` | `git_filter_repo.FixedTimeZone.dst` | دالة |
| `جيت_صفّي_ريبو_ثابت_وقت_زون_وتكوفسيت` | `git_filter_repo.FixedTimeZone.utcoffset` | دالة |
| `جيت_صفّي_ريبو_جلوب_إلى_ريجيكس` | `git_filter_repo.glob_to_regex` | دالة |
| `جيت_صفّي_ريبو_جيت_وتيلس` | `git_filter_repo.GitUtils` | دالة |
| `جيت_صفّي_ريبو_جيت_وتيلس_برينت_مي_فيرسيون` | `git_filter_repo.GitUtils.print_my_version` | دالة |
| `جيت_صفّي_ريبو_جيت_وتيلس_جلب_إجمالي_وبجيكتس` | `git_filter_repo.GitUtils.get_total_objects` | دالة |
| `جيت_صفّي_ريبو_جيت_وتيلس_جلب_إعداد_سيتينجس` | `git_filter_repo.GitUtils.get_config_settings` | دالة |
| `جيت_صفّي_ريبو_جيت_وتيلس_جلب_بلوب_سيزيس` | `git_filter_repo.GitUtils.get_blob_sizes` | دالة |
| `جيت_صفّي_ريبو_جيت_وتيلس_جلب_ريفس` | `git_filter_repo.GitUtils.get_refs` | دالة |
| `جيت_صفّي_ريبو_جيت_وتيلس_جلب_كوميت_عدد` | `git_filter_repo.GitUtils.get_commit_count` | دالة |
| `جيت_صفّي_ريبو_جيت_وتيلس_جلب_ملف_تشانجيس` | `git_filter_repo.GitUtils.get_file_changes` | دالة |
| `جيت_صفّي_ريبو_جيت_وتيلس_ديتيرمين_جيت_دير` | `git_filter_repo.GitUtils.determine_git_dir` | دالة |
| `جيت_صفّي_ريبو_جيت_وتيلس_هل_ريبوسيتوري_بار` | `git_filter_repo.GitUtils.is_repository_bare` | دالة |
| `جيت_صفّي_ريبو_جيتيكست_بويسون` | `git_filter_repo.gettext_poison` | دالة |
| `جيت_صفّي_ريبو_دوال_ملف_وريتير` | `git_filter_repo.DualFileWriter` | دالة |
| `جيت_صفّي_ريبو_دوال_ملف_وريتير_أغلق` | `git_filter_repo.DualFileWriter.close` | دالة |
| `جيت_صفّي_ريبو_دوال_ملف_وريتير_اكتب` | `git_filter_repo.DualFileWriter.write` | دالة |
| `جيت_صفّي_ريبو_دوال_ملف_وريتير_فلوش` | `git_filter_repo.DualFileWriter.flush` | دالة |
| `جيت_صفّي_ريبو_ديكود` | `git_filter_repo.decode` | دالة |
| `جيت_صفّي_ريبو_ريبو_اناليز` | `git_filter_repo.RepoAnalyze` | دالة |
| `جيت_صفّي_ريبو_ريبو_اناليز_اكتب_ريبورت` | `git_filter_repo.RepoAnalyze.write_report` | دالة |
| `جيت_صفّي_ريبو_ريبو_اناليز_اناليز_كوميت` | `git_filter_repo.RepoAnalyze.analyze_commit` | دالة |
| `جيت_صفّي_ريبو_ريبو_اناليز_جاثير_بيانات` | `git_filter_repo.RepoAnalyze.gather_data` | دالة |
| `جيت_صفّي_ريبو_ريبو_اناليز_سيتوب_ور_حدّث_رينام_هيستوري` | `git_filter_repo.RepoAnalyze.setup_or_update_rename_history` | دالة |
| `جيت_صفّي_ريبو_ريبو_اناليز_سيتوب_يكويفالينك_فور_رينام` | `git_filter_repo.RepoAnalyze.setup_equivalence_for_rename` | دالة |
| `جيت_صفّي_ريبو_ريبو_اناليز_شغّل` | `git_filter_repo.RepoAnalyze.run` | دالة |
| `جيت_صفّي_ريبو_ريبو_اناليز_هاندل_ريناميس` | `git_filter_repo.RepoAnalyze.handle_renames` | دالة |
| `جيت_صفّي_ريبو_ريبو_اناليز_هاندل_ملف` | `git_filter_repo.RepoAnalyze.handle_file` | دالة |
| `جيت_صفّي_ريبو_ريبو_اناليز_يكويف_كلاس` | `git_filter_repo.RepoAnalyze.equiv_class` | دالة |
| `جيت_صفّي_ريبو_ريبو_صفّي` | `git_filter_repo.RepoFilter` | دالة |
| `جيت_صفّي_ريبو_ريبو_صفّي_أدرج` | `git_filter_repo.RepoFilter.insert` | دالة |
| `جيت_صفّي_ريبو_ريبو_صفّي_جلب_يكسبورتيد_اند_يمبورتيد_ريفس` | `git_filter_repo.RepoFilter.get_exported_and_imported_refs` | دالة |
| `جيت_صفّي_ريبو_ريبو_صفّي_رد_نداء_ميتاداتا` | `git_filter_repo.RepoFilter.callback_metadata` | دالة |
| `جيت_صفّي_ريبو_ريبو_صفّي_ريسولتس_تمب_دير` | `git_filter_repo.RepoFilter.results_tmp_dir` | دالة |
| `جيت_صفّي_ريبو_ريبو_صفّي_سانيتي_تشيك` | `git_filter_repo.RepoFilter.sanity_check` | دالة |
| `جيت_صفّي_ريبو_ريبو_صفّي_شغّل` | `git_filter_repo.RepoFilter.run` | دالة |
| `جيت_صفّي_ريبو_ريبو_صفّي_ضبط_اوتبوت` | `git_filter_repo.RepoFilter.set_output` | دالة |
| `جيت_صفّي_ريبو_ريبو_صفّي_فينيش` | `git_filter_repo.RepoFilter.finish` | دالة |
| `جيت_صفّي_ريبو_ريبو_صفّي_كلينوب` | `git_filter_repo.RepoFilter.cleanup` | دالة |
| `جيت_صفّي_ريبو_ريبو_صفّي_لوس_وبجيكتس_ار_ريبلاك_ريفس` | `git_filter_repo.RepoFilter.loose_objects_are_replace_refs` | دالة |
| `جيت_صفّي_ريبو_ريبو_صفّي_يمبورتير_فقط` | `git_filter_repo.RepoFilter.importer_only` | دالة |
| `جيت_صفّي_ريبو_ريسيت` | `git_filter_repo.Reset` | دالة |
| `جيت_صفّي_ريبو_ريسيت_فرّغ` | `git_filter_repo.Reset.dump` | دالة |
| `جيت_صفّي_ريبو_ريكورد_يد_رينام` | `git_filter_repo.record_id_rename` | دالة |
| `جيت_صفّي_ريبو_سوبروسيس_غلاف` | `git_filter_repo.SubprocessWrapper` | دالة |
| `جيت_صفّي_ريبو_سوبروسيس_غلاف_استدعاء` | `git_filter_repo.SubprocessWrapper.call` | دالة |
| `جيت_صفّي_ريبو_سوبروسيس_غلاف_بوبين` | `git_filter_repo.SubprocessWrapper.Popen` | دالة |
| `جيت_صفّي_ريبو_سوبروسيس_غلاف_تشيك_استدعاء` | `git_filter_repo.SubprocessWrapper.check_call` | دالة |
| `جيت_صفّي_ريبو_سوبروسيس_غلاف_تشيك_اوتبوت` | `git_filter_repo.SubprocessWrapper.check_output` | دالة |
| `جيت_صفّي_ريبو_سوبروسيس_غلاف_ديكوديفي` | `git_filter_repo.SubprocessWrapper.decodify` | دالة |
| `جيت_صفّي_ريبو_سيتوب_جيتيكست` | `git_filter_repo.setup_gettext` | دالة |
| `جيت_صفّي_ريبو_فاست_يكسبورت_بارسير` | `git_filter_repo.FastExportParser` | دالة |
| `جيت_صفّي_ريبو_فاست_يكسبورت_بارسير_أدرج` | `git_filter_repo.FastExportParser.insert` | دالة |
| `جيت_صفّي_ريبو_فاست_يكسبورت_بارسير_جلب_يكسبورتيد_اند_يمبورتيد_ريفس` | `git_filter_repo.FastExportParser.get_exported_and_imported_refs` | دالة |
| `جيت_صفّي_ريبو_فاست_يكسبورت_بارسير_شغّل` | `git_filter_repo.FastExportParser.run` | دالة |
| `جيت_صفّي_ريبو_فيلتيرينج_خيارات` | `git_filter_repo.FilteringOptions` | دالة |
| `جيت_صفّي_ريبو_فيلتيرينج_خيارات_إنشاء_ارج_بارسير` | `git_filter_repo.FilteringOptions.create_arg_parser` | دالة |
| `جيت_صفّي_ريبو_فيلتيرينج_خيارات_افتراضي_خيارات` | `git_filter_repo.FilteringOptions.default_options` | دالة |
| `جيت_صفّي_ريبو_فيلتيرينج_خيارات_بارس_ارجس` | `git_filter_repo.FilteringOptions.parse_args` | دالة |
| `جيت_صفّي_ريبو_فيلتيرينج_خيارات_جلب_باثس_فروم_ملف` | `git_filter_repo.FilteringOptions.get_paths_from_file` | دالة |
| `جيت_صفّي_ريبو_فيلتيرينج_خيارات_جلب_ريبلاك_نص` | `git_filter_repo.FilteringOptions.get_replace_text` | دالة |
| `جيت_صفّي_ريبو_فيلتيرينج_خيارات_سانيتي_تشيك_ارجس` | `git_filter_repo.FilteringOptions.sanity_check_args` | دالة |
| `جيت_صفّي_ريبو_كوميت` | `git_filter_repo.Commit` | دالة |
| `جيت_صفّي_ريبو_كوميت_أول_بارينت` | `git_filter_repo.Commit.first_parent` | دالة |
| `جيت_صفّي_ريبو_كوميت_سكيب` | `git_filter_repo.Commit.skip` | دالة |
| `جيت_صفّي_ريبو_كوميت_فرّغ` | `git_filter_repo.Commit.dump` | دالة |
| `جيت_صفّي_ريبو_ليتيرال_كوماند` | `git_filter_repo.LiteralCommand` | دالة |
| `جيت_صفّي_ريبو_ليتيرال_كوماند_فرّغ` | `git_filter_repo.LiteralCommand.dump` | دالة |
| `جيت_صفّي_ريبو_مسار_كوتينج` | `git_filter_repo.PathQuoting` | دالة |
| `جيت_صفّي_ريبو_مسار_كوتينج_ديكوت` | `git_filter_repo.PathQuoting.dequote` | دالة |
| `جيت_صفّي_ريبو_مسار_كوتينج_ونيسكاب_تسلسل` | `git_filter_repo.PathQuoting.unescape_sequence` | دالة |
| `جيت_صفّي_ريبو_مسار_كوتينج_ينكوت` | `git_filter_repo.PathQuoting.enquote` | دالة |
| `جيت_صفّي_ريبو_ملف_تشانج` | `git_filter_repo.FileChange` | دالة |
| `جيت_صفّي_ريبو_ملف_تشانج_فرّغ` | `git_filter_repo.FileChange.dump` | دالة |
| `جيت_صفّي_ريبو_ملف_معلومات_قيمة_هيلبير` | `git_filter_repo.FileInfoValueHelper` | دالة |
| `جيت_صفّي_ريبو_ملف_معلومات_قيمة_هيلبير_أدرج_ملف_ويث_كونتينتس` | `git_filter_repo.FileInfoValueHelper.insert_file_with_contents` | دالة |
| `جيت_صفّي_ريبو_ملف_معلومات_قيمة_هيلبير_ابلي_ريبلاك_نص` | `git_filter_repo.FileInfoValueHelper.apply_replace_text` | دالة |
| `جيت_صفّي_ريبو_ملف_معلومات_قيمة_هيلبير_جلب_حجم_حسب_يدينتيفير` | `git_filter_repo.FileInfoValueHelper.get_size_by_identifier` | دالة |
| `جيت_صفّي_ريبو_ملف_معلومات_قيمة_هيلبير_جلب_كونتينتس_حسب_يدينتيفير` | `git_filter_repo.FileInfoValueHelper.get_contents_by_identifier` | دالة |
| `جيت_صفّي_ريبو_ملف_معلومات_قيمة_هيلبير_فيناليز` | `git_filter_repo.FileInfoValueHelper.finalize` | دالة |
| `جيت_صفّي_ريبو_ملف_معلومات_قيمة_هيلبير_هل_بيناري` | `git_filter_repo.FileInfoValueHelper.is_binary` | دالة |
| `جيت_صفّي_ريبو_ميلماب_معلومات` | `git_filter_repo.MailmapInfo` | دالة |
| `جيت_صفّي_ريبو_ميلماب_معلومات_ترانسلات` | `git_filter_repo.MailmapInfo.translate` | دالة |
| `جيت_صفّي_ريبو_مين` | `git_filter_repo.main` | دالة |
| `جيت_صفّي_ريبو_نص_إلى_تاريخ` | `git_filter_repo.string_to_date` | دالة |
| `جيت_صفّي_ريبو_ينبوت_ملف_باكوب` | `git_filter_repo.InputFileBackup` | دالة |
| `جيت_صفّي_ريبو_ينبوت_ملف_باكوب_أغلق` | `git_filter_repo.InputFileBackup.close` | دالة |
| `جيت_صفّي_ريبو_ينبوت_ملف_باكوب_اقرأ` | `git_filter_repo.InputFileBackup.read` | دالة |
| `جيت_صفّي_ريبو_ينبوت_ملف_باكوب_ريدلين` | `git_filter_repo.InputFileBackup.readline` | دالة |
