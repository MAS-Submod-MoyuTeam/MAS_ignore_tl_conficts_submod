# -*- coding: utf-8 -*-

init -999 python in mas_ignore_translation_conflicts:
    VERSION = "1.0.1"
    LOG_PREFIX = "[IgnoreTranslationConflicts] "

    try:
        import store
    except Exception:
        store = None

    def _safe_log(message):
        try:
            if store is not None:
                submod_utils = getattr(store, "mas_submod_utils", None)
                submod_log = getattr(submod_utils, "submod_log", None)

                if submod_log is not None:
                    submod_log.debug(LOG_PREFIX + message)
                    return

        except Exception:
            pass

        try:
            renpy.log(LOG_PREFIX + message)
        except Exception:
            pass

    def _format_location(location):
        if location is None:
            return "unknown location"

        try:
            if isinstance(location, tuple) and len(location) >= 2:
                return "{0}:{1}".format(location[0], location[1])
        except Exception:
            pass

        try:
            return str(location)
        except Exception:
            return "unknown location"

    _string_translator = renpy.translation.StringTranslator

    if not hasattr(_string_translator, "_mas_itc_original_add"):
        _string_translator._mas_itc_original_add = _string_translator.add

        def _mas_itc_add(self, old, new, newloc):
            if old in self.translations:
                _safe_log(
                    "Ignored duplicate string translation {0!r}; kept {1}, skipped {2}.".format(
                        old,
                        _format_location(self.translation_loc.get(old)),
                        _format_location(newloc)
                    )
                )
                return

            return self._mas_itc_original_add(old, new, newloc)

        _string_translator.add = _mas_itc_add
        _safe_log("Installed duplicate string translation guard v{0}.".format(VERSION))


init -990 python:
    try:
        store.mas_submod_utils.Submod(
            author="P",
            name="Ignore Translation Conflicts",
            version="1.0.1",
            description="自动忽略 Ren'Py 字符串翻译重复注册冲突，避免冲突翻译文件导致启动报错。"
        )
    except Exception as _mas_itc_reg_error:
        try:
            renpy.log(
                "[IgnoreTranslationConflicts] Submod registration skipped: {0}".format(
                    _mas_itc_reg_error
                )
            )
        except Exception:
            pass
