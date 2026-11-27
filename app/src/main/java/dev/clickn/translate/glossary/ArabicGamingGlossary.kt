package dev.clickn.translate.glossary

import android.content.Context
import org.json.JSONObject
import timber.log.Timber

/**
 * Arabic terminology post-processor for Gaming and Godot Engine concepts.
 */
object ArabicGamingGlossary {
    private data class GlossaryRule(
        val regex: Regex,
        val arabic: String,
    )

    private data class LiteralFixRule(
        val engRegex: Regex,
        val badPhrases: List<String>,
        val canonical: String,
    )

    private data class LoadedGlossary(
        val patterns: List<GlossaryRule>,
        val literalFixes: List<LiteralFixRule>,
    )

    @Volatile
    private var cached: LoadedGlossary? = null

    fun init(context: Context) {
        if (cached != null) return
        synchronized(this) {
            if (cached != null) return
            cached = runCatching {
                context.assets.open("glossary_ar.json").bufferedReader(Charsets.UTF_8).use {
                    parseJson(it.readText())
                }
            }.onFailure { err ->
                Timber.w(err, "Could not load assets/glossary_ar.json")
            }.getOrDefault(fallbackGlossary())
        }
    }

    fun applyIfEnabled(
        translatedText: String,
        targetLang: String,
        enabled: Boolean,
        sourceText: String? = null,
    ): String {
        if (!enabled || translatedText.isBlank()) return translatedText
        val primary = targetLang.trim().lowercase().substringBefore('-')
        if (primary != "ar") return translatedText

        val glossary = cached ?: fallbackGlossary()
        var result = translatedText

        if (!sourceText.isNullOrBlank()) {
            val srcLower = sourceText.lowercase()
            for (fix in glossary.literalFixes) {
                if (fix.engRegex.containsMatchIn(srcLower)) {
                    for (bad in fix.badPhrases) {
                        if (result.contains(bad) && !result.contains(fix.canonical)) {
                            result = result.replace(bad, fix.canonical)
                        }
                    }
                }
            }
        }

        for (rule in glossary.patterns) {
            if (rule.regex.containsMatchIn(result)) {
                result = rule.regex.replace(result, Regex.escapeReplacement(rule.arabic))
            }
        }
        return result
    }

    private fun parseJson(raw: String): LoadedGlossary {
        val root = JSONObject(raw)
        val merged = LinkedHashMap<String, String>()
        for (section in listOf("gaming", "godot", "programming", "apps")) {
            val obj = root.optJSONObject(section) ?: continue
            val keys = obj.keys()
            while (keys.hasNext()) {
                val key = keys.next().trim()
                val value = obj.optString(key, "").trim()
                if (key.isNotEmpty() && value.isNotEmpty()) {
                    merged[key] = value
                }
            }
        }
        val sorted = merged.entries.sortedByDescending { it.key.length }
        val rules = sorted.map { (term, arabic) ->
            GlossaryRule(
                regex = Regex("(?<![A-Za-z0-9_])${Regex.escape(term)}(?![A-Za-z0-9_])", RegexOption.IGNORE_CASE),
                arabic = arabic,
            )
        }

        val fixes = ArrayList<LiteralFixRule>()
        val rawFixes = root.optJSONObject("literal_fixes")
        if (rawFixes != null) {
            val keys = rawFixes.keys()
            while (keys.hasNext()) {
                val engKey = keys.next()
                val canonical = sorted.firstOrNull { it.key.equals(engKey, ignoreCase = true) }?.value ?: continue
                val arr = rawFixes.optJSONArray(engKey) ?: continue
                val bad = (0 until arr.length()).mapNotNull { i -> arr.optString(i, "").takeIf { it.isNotBlank() } }
                if (bad.isNotEmpty()) {
                    fixes += LiteralFixRule(
                        engRegex = Regex("(?<![a-z0-9_])${Regex.escape(engKey.lowercase())}(?![a-z0-9_])"),
                        badPhrases = bad,
                        canonical = canonical,
                    )
                }
            }
        }
        return LoadedGlossary(rules, fixes)
    }

    private fun fallbackGlossary(): LoadedGlossary {
        val defaults = listOf(
            "CharacterBody2D" to "جسم شخصية ثنائي الأبعاد (CharacterBody2D)",
            "CharacterBody3D" to "جسم شخصية ثلاثي الأبعاد (CharacterBody3D)",
            "RigidBody2D" to "جسم صلب ثنائي الأبعاد (RigidBody2D)",
            "RigidBody3D" to "جسم صلب ثلاثي الأبعاد (RigidBody3D)",
            "CollisionShape" to "شكل التصادم (CollisionShape)",
            "Health Bar" to "شريط الصحة",
            "Checkpoint" to "نقطة حفظ",
            "Side Quest" to "مهمة جانبية",
            "Main Quest" to "المهمة الرئيسية",
            "GDScript" to "لغة GDScript",
            "TileMap" to "خريطة البلاط (TileMap)",
            "Signal" to "إشارة (Signal)",
            "Scene" to "مشهد (Scene)",
            "Node" to "عقدة (Node)",
            "Boss" to "زعيم",
            "HUD" to "واجهة اللعب",
            "FPS" to "الإطارات في الثانية",
        )
        return LoadedGlossary(
            patterns = defaults.map { (term, ar) ->
                GlossaryRule(Regex("(?<![A-Za-z0-9_])${Regex.escape(term)}(?![A-Za-z0-9_])", RegexOption.IGNORE_CASE), ar)
            },
            literalFixes = emptyList(),
        )
    }
}
