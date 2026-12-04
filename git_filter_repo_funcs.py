"""مولّد تلقائياً — مكتبة git_filter_repo لـ APL.

مكتبة git_filter_repo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية git_filter_repo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GIT_FILTER_REPO_FUNCS = {
    "جيت_صفّي_ريبو_LFS_وبجيكت_تراكير": "git_filter_repo.LFSObjectTracker",
    "جيت_صفّي_ريبو_LFS_وبجيكت_تراكير_تشيك_اوتبوت_وبجيكت": "git_filter_repo.LFSObjectTracker.check_output_object",
    "جيت_صفّي_ريبو_LFS_وبجيكت_تراكير_تشيك_بلوب_بيانات": "git_filter_repo.LFSObjectTracker.check_blob_data",
    "جيت_صفّي_ريبو_LFS_وبجيكت_تراكير_تشيك_ملف_تشانج_بيانات": "git_filter_repo.LFSObjectTracker.check_file_change_data",
    "جيت_صفّي_ريبو_LFS_وبجيكت_تراكير_جد_كل_لفس_وبجيكتس_ين_ريبو": "git_filter_repo.LFSObjectTracker.find_all_lfs_objects_in_repo",
    "جيت_صفّي_ريبو_الياس": "git_filter_repo.Alias",
    "جيت_صفّي_ريبو_الياس_فرّغ": "git_filter_repo.Alias.dump",
    "جيت_صفّي_ريبو_انسيستري_جراف": "git_filter_repo.AncestryGraph",
    "جيت_صفّي_ريبو_انسيستري_جراف_أضف_كوميت_اند_بارينتس": "git_filter_repo.AncestryGraph.add_commit_and_parents",
    "جيت_صفّي_ريبو_انسيستري_جراف_جلب_بارينت_هاشيس": "git_filter_repo.AncestryGraph.get_parent_hashes",
    "جيت_صفّي_ريبو_انسيستري_جراف_ريكورد_هاش": "git_filter_repo.AncestryGraph.record_hash",
    "جيت_صفّي_ريبو_انسيستري_جراف_ريكورد_يكستيرنال_كوميتس": "git_filter_repo.AncestryGraph.record_external_commits",
    "جيت_صفّي_ريبو_انسيستري_جراف_طبّق_إلى_هاش": "git_filter_repo.AncestryGraph.map_to_hash",
    "جيت_صفّي_ريبو_انسيستري_جراف_هل_انسيستور": "git_filter_repo.AncestryGraph.is_ancestor",
    "جيت_صفّي_ريبو_بروجريس": "git_filter_repo.Progress",
    "جيت_صفّي_ريبو_بروجريس_فرّغ": "git_filter_repo.Progress.dump",
    "جيت_صفّي_ريبو_بروجريس_وريتير": "git_filter_repo.ProgressWriter",
    "جيت_صفّي_ريبو_بروجريس_وريتير_شو": "git_filter_repo.ProgressWriter.show",
    "جيت_صفّي_ريبو_بروجريس_وريتير_فينيش": "git_filter_repo.ProgressWriter.finish",
    "جيت_صفّي_ريبو_بلوب": "git_filter_repo.Blob",
    "جيت_صفّي_ريبو_بلوب_فرّغ": "git_filter_repo.Blob.dump",
    "جيت_صفّي_ريبو_تاج": "git_filter_repo.Tag",
    "جيت_صفّي_ريبو_تاج_فرّغ": "git_filter_repo.Tag.dump",
    "جيت_صفّي_ريبو_تاريخ_إلى_نص": "git_filter_repo.date_to_string",
    "جيت_صفّي_ريبو_تشيكبوينت": "git_filter_repo.Checkpoint",
    "جيت_صفّي_ريبو_تشيكبوينت_فرّغ": "git_filter_repo.Checkpoint.dump",
    "جيت_صفّي_ريبو_ثابت_وقت_زون": "git_filter_repo.FixedTimeZone",
    "جيت_صفّي_ريبو_ثابت_وقت_زون_تزنام": "git_filter_repo.FixedTimeZone.tzname",
    "جيت_صفّي_ريبو_ثابت_وقت_زون_دست": "git_filter_repo.FixedTimeZone.dst",
    "جيت_صفّي_ريبو_ثابت_وقت_زون_وتكوفسيت": "git_filter_repo.FixedTimeZone.utcoffset",
    "جيت_صفّي_ريبو_جلوب_إلى_ريجيكس": "git_filter_repo.glob_to_regex",
    "جيت_صفّي_ريبو_جيت_وتيلس": "git_filter_repo.GitUtils",
    "جيت_صفّي_ريبو_جيت_وتيلس_برينت_مي_فيرسيون": "git_filter_repo.GitUtils.print_my_version",
    "جيت_صفّي_ريبو_جيت_وتيلس_جلب_إجمالي_وبجيكتس": "git_filter_repo.GitUtils.get_total_objects",
    "جيت_صفّي_ريبو_جيت_وتيلس_جلب_إعداد_سيتينجس": "git_filter_repo.GitUtils.get_config_settings",
    "جيت_صفّي_ريبو_جيت_وتيلس_جلب_بلوب_سيزيس": "git_filter_repo.GitUtils.get_blob_sizes",
    "جيت_صفّي_ريبو_جيت_وتيلس_جلب_ريفس": "git_filter_repo.GitUtils.get_refs",
    "جيت_صفّي_ريبو_جيت_وتيلس_جلب_كوميت_عدد": "git_filter_repo.GitUtils.get_commit_count",
    "جيت_صفّي_ريبو_جيت_وتيلس_جلب_ملف_تشانجيس": "git_filter_repo.GitUtils.get_file_changes",
    "جيت_صفّي_ريبو_جيت_وتيلس_ديتيرمين_جيت_دير": "git_filter_repo.GitUtils.determine_git_dir",
    "جيت_صفّي_ريبو_جيت_وتيلس_هل_ريبوسيتوري_بار": "git_filter_repo.GitUtils.is_repository_bare",
    "جيت_صفّي_ريبو_جيتيكست_بويسون": "git_filter_repo.gettext_poison",
    "جيت_صفّي_ريبو_دوال_ملف_وريتير": "git_filter_repo.DualFileWriter",
    "جيت_صفّي_ريبو_دوال_ملف_وريتير_أغلق": "git_filter_repo.DualFileWriter.close",
    "جيت_صفّي_ريبو_دوال_ملف_وريتير_اكتب": "git_filter_repo.DualFileWriter.write",
    "جيت_صفّي_ريبو_دوال_ملف_وريتير_فلوش": "git_filter_repo.DualFileWriter.flush",
    "جيت_صفّي_ريبو_ديكود": "git_filter_repo.decode",
    "جيت_صفّي_ريبو_ريبو_اناليز": "git_filter_repo.RepoAnalyze",
    "جيت_صفّي_ريبو_ريبو_اناليز_اكتب_ريبورت": "git_filter_repo.RepoAnalyze.write_report",
    "جيت_صفّي_ريبو_ريبو_اناليز_اناليز_كوميت": "git_filter_repo.RepoAnalyze.analyze_commit",
    "جيت_صفّي_ريبو_ريبو_اناليز_جاثير_بيانات": "git_filter_repo.RepoAnalyze.gather_data",
    "جيت_صفّي_ريبو_ريبو_اناليز_سيتوب_ور_حدّث_رينام_هيستوري": "git_filter_repo.RepoAnalyze.setup_or_update_rename_history",
    "جيت_صفّي_ريبو_ريبو_اناليز_سيتوب_يكويفالينك_فور_رينام": "git_filter_repo.RepoAnalyze.setup_equivalence_for_rename",
    "جيت_صفّي_ريبو_ريبو_اناليز_شغّل": "git_filter_repo.RepoAnalyze.run",
    "جيت_صفّي_ريبو_ريبو_اناليز_هاندل_ريناميس": "git_filter_repo.RepoAnalyze.handle_renames",
    "جيت_صفّي_ريبو_ريبو_اناليز_هاندل_ملف": "git_filter_repo.RepoAnalyze.handle_file",
    "جيت_صفّي_ريبو_ريبو_اناليز_يكويف_كلاس": "git_filter_repo.RepoAnalyze.equiv_class",
    "جيت_صفّي_ريبو_ريبو_صفّي": "git_filter_repo.RepoFilter",
    "جيت_صفّي_ريبو_ريبو_صفّي_أدرج": "git_filter_repo.RepoFilter.insert",
    "جيت_صفّي_ريبو_ريبو_صفّي_جلب_يكسبورتيد_اند_يمبورتيد_ريفس": "git_filter_repo.RepoFilter.get_exported_and_imported_refs",
    "جيت_صفّي_ريبو_ريبو_صفّي_رد_نداء_ميتاداتا": "git_filter_repo.RepoFilter.callback_metadata",
    "جيت_صفّي_ريبو_ريبو_صفّي_ريسولتس_تمب_دير": "git_filter_repo.RepoFilter.results_tmp_dir",
    "جيت_صفّي_ريبو_ريبو_صفّي_سانيتي_تشيك": "git_filter_repo.RepoFilter.sanity_check",
    "جيت_صفّي_ريبو_ريبو_صفّي_شغّل": "git_filter_repo.RepoFilter.run",
    "جيت_صفّي_ريبو_ريبو_صفّي_ضبط_اوتبوت": "git_filter_repo.RepoFilter.set_output",
    "جيت_صفّي_ريبو_ريبو_صفّي_فينيش": "git_filter_repo.RepoFilter.finish",
    "جيت_صفّي_ريبو_ريبو_صفّي_كلينوب": "git_filter_repo.RepoFilter.cleanup",
    "جيت_صفّي_ريبو_ريبو_صفّي_لوس_وبجيكتس_ار_ريبلاك_ريفس": "git_filter_repo.RepoFilter.loose_objects_are_replace_refs",
    "جيت_صفّي_ريبو_ريبو_صفّي_يمبورتير_فقط": "git_filter_repo.RepoFilter.importer_only",
    "جيت_صفّي_ريبو_ريسيت": "git_filter_repo.Reset",
    "جيت_صفّي_ريبو_ريسيت_فرّغ": "git_filter_repo.Reset.dump",
    "جيت_صفّي_ريبو_ريكورد_يد_رينام": "git_filter_repo.record_id_rename",
    "جيت_صفّي_ريبو_سوبروسيس_غلاف": "git_filter_repo.SubprocessWrapper",
    "جيت_صفّي_ريبو_سوبروسيس_غلاف_استدعاء": "git_filter_repo.SubprocessWrapper.call",
    "جيت_صفّي_ريبو_سوبروسيس_غلاف_بوبين": "git_filter_repo.SubprocessWrapper.Popen",
    "جيت_صفّي_ريبو_سوبروسيس_غلاف_تشيك_استدعاء": "git_filter_repo.SubprocessWrapper.check_call",
    "جيت_صفّي_ريبو_سوبروسيس_غلاف_تشيك_اوتبوت": "git_filter_repo.SubprocessWrapper.check_output",
    "جيت_صفّي_ريبو_سوبروسيس_غلاف_ديكوديفي": "git_filter_repo.SubprocessWrapper.decodify",
    "جيت_صفّي_ريبو_سيتوب_جيتيكست": "git_filter_repo.setup_gettext",
    "جيت_صفّي_ريبو_فاست_يكسبورت_بارسير": "git_filter_repo.FastExportParser",
    "جيت_صفّي_ريبو_فاست_يكسبورت_بارسير_أدرج": "git_filter_repo.FastExportParser.insert",
    "جيت_صفّي_ريبو_فاست_يكسبورت_بارسير_جلب_يكسبورتيد_اند_يمبورتيد_ريفس": "git_filter_repo.FastExportParser.get_exported_and_imported_refs",
    "جيت_صفّي_ريبو_فاست_يكسبورت_بارسير_شغّل": "git_filter_repo.FastExportParser.run",
    "جيت_صفّي_ريبو_فيلتيرينج_خيارات": "git_filter_repo.FilteringOptions",
    "جيت_صفّي_ريبو_فيلتيرينج_خيارات_إنشاء_ارج_بارسير": "git_filter_repo.FilteringOptions.create_arg_parser",
    "جيت_صفّي_ريبو_فيلتيرينج_خيارات_افتراضي_خيارات": "git_filter_repo.FilteringOptions.default_options",
    "جيت_صفّي_ريبو_فيلتيرينج_خيارات_بارس_ارجس": "git_filter_repo.FilteringOptions.parse_args",
    "جيت_صفّي_ريبو_فيلتيرينج_خيارات_جلب_باثس_فروم_ملف": "git_filter_repo.FilteringOptions.get_paths_from_file",
    "جيت_صفّي_ريبو_فيلتيرينج_خيارات_جلب_ريبلاك_نص": "git_filter_repo.FilteringOptions.get_replace_text",
    "جيت_صفّي_ريبو_فيلتيرينج_خيارات_سانيتي_تشيك_ارجس": "git_filter_repo.FilteringOptions.sanity_check_args",
    "جيت_صفّي_ريبو_كوميت": "git_filter_repo.Commit",
    "جيت_صفّي_ريبو_كوميت_أول_بارينت": "git_filter_repo.Commit.first_parent",
    "جيت_صفّي_ريبو_كوميت_سكيب": "git_filter_repo.Commit.skip",
    "جيت_صفّي_ريبو_كوميت_فرّغ": "git_filter_repo.Commit.dump",
    "جيت_صفّي_ريبو_ليتيرال_كوماند": "git_filter_repo.LiteralCommand",
    "جيت_صفّي_ريبو_ليتيرال_كوماند_فرّغ": "git_filter_repo.LiteralCommand.dump",
    "جيت_صفّي_ريبو_مسار_كوتينج": "git_filter_repo.PathQuoting",
    "جيت_صفّي_ريبو_مسار_كوتينج_ديكوت": "git_filter_repo.PathQuoting.dequote",
    "جيت_صفّي_ريبو_مسار_كوتينج_ونيسكاب_تسلسل": "git_filter_repo.PathQuoting.unescape_sequence",
    "جيت_صفّي_ريبو_مسار_كوتينج_ينكوت": "git_filter_repo.PathQuoting.enquote",
    "جيت_صفّي_ريبو_ملف_تشانج": "git_filter_repo.FileChange",
    "جيت_صفّي_ريبو_ملف_تشانج_فرّغ": "git_filter_repo.FileChange.dump",
    "جيت_صفّي_ريبو_ملف_معلومات_قيمة_هيلبير": "git_filter_repo.FileInfoValueHelper",
    "جيت_صفّي_ريبو_ملف_معلومات_قيمة_هيلبير_أدرج_ملف_ويث_كونتينتس": "git_filter_repo.FileInfoValueHelper.insert_file_with_contents",
    "جيت_صفّي_ريبو_ملف_معلومات_قيمة_هيلبير_ابلي_ريبلاك_نص": "git_filter_repo.FileInfoValueHelper.apply_replace_text",
    "جيت_صفّي_ريبو_ملف_معلومات_قيمة_هيلبير_جلب_حجم_حسب_يدينتيفير": "git_filter_repo.FileInfoValueHelper.get_size_by_identifier",
    "جيت_صفّي_ريبو_ملف_معلومات_قيمة_هيلبير_جلب_كونتينتس_حسب_يدينتيفير": "git_filter_repo.FileInfoValueHelper.get_contents_by_identifier",
    "جيت_صفّي_ريبو_ملف_معلومات_قيمة_هيلبير_فيناليز": "git_filter_repo.FileInfoValueHelper.finalize",
    "جيت_صفّي_ريبو_ملف_معلومات_قيمة_هيلبير_هل_بيناري": "git_filter_repo.FileInfoValueHelper.is_binary",
    "جيت_صفّي_ريبو_ميلماب_معلومات": "git_filter_repo.MailmapInfo",
    "جيت_صفّي_ريبو_ميلماب_معلومات_ترانسلات": "git_filter_repo.MailmapInfo.translate",
    "جيت_صفّي_ريبو_مين": "git_filter_repo.main",
    "جيت_صفّي_ريبو_نص_إلى_تاريخ": "git_filter_repo.string_to_date",
    "جيت_صفّي_ريبو_ينبوت_ملف_باكوب": "git_filter_repo.InputFileBackup",
    "جيت_صفّي_ريبو_ينبوت_ملف_باكوب_أغلق": "git_filter_repo.InputFileBackup.close",
    "جيت_صفّي_ريبو_ينبوت_ملف_باكوب_اقرأ": "git_filter_repo.InputFileBackup.read",
    "جيت_صفّي_ريبو_ينبوت_ملف_باكوب_ريدلين": "git_filter_repo.InputFileBackup.readline",
}

GIT_FILTER_REPO_CONSTS = {
}

IMPORT_MODULES = ['git_filter_repo']
IMPORT_CHECK = r"(?<![\w.])(?:git_filter_repo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GIT_FILTER_REPO_HELP = [
    "# git_filter_repo - مكتبة git_filter_repo للغة APL",
]

_GIT_FILTER_REPO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _git_filter_repo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GIT_FILTER_REPO_CONSTS:
        return GIT_FILTER_REPO_CONSTS[word]
    if word in GIT_FILTER_REPO_FUNCS:
        return GIT_FILTER_REPO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GIT_FILTER_REPO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GIT_FILTER_REPO_TOKEN.sub(_git_filter_repo_replace, text)
