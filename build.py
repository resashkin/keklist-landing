#!/usr/bin/env python3
"""
Production landing page generator for keklist (https://keklist.me/).
Style: Obsidian 2A — Asymmetric Spotlight.

Usage:
    .venv/bin/python build.py
"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

import qrcode
from qrcode.constants import ERROR_CORRECT_H

ROOT = Path(__file__).resolve().parent

IOS_URL = "https://apps.apple.com/us/app/keklist-personal-diary/id1592891224"
ANDROID_URL = "https://play.google.com/store/apps/details?id=com.sashkyn.emodzen"
GITHUB_URL = "https://github.com/resashkin/keklist_flutter"
PRIVACY_URL = "https://resashkin.github.io/keklist-privacy"
TERMS_URL = "https://resashkin.github.io/keklist-terms"
SITE_URL = "https://keklist.me/"

BRAND_MARK_SVG = """<svg viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <path d="M22 18C32 38 32 62 22 82L34 86C46 64 46 36 34 14L22 18Z" fill="currentColor"/>
  <path d="M44 18C54 38 54 62 44 82L56 86C68 64 68 36 56 14L44 18Z" fill="currentColor"/>
  <path d="M66 18C76 38 76 62 66 82L78 86C90 64 90 36 78 14L66 18Z" fill="currentColor"/>
</svg>"""

APPLE_ICON_SVG = """<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
  <path d="M18.71 19.5c-.83 1.24-1.71 2.45-3.05 2.47-1.34.03-1.77-.79-3.29-.79-1.53 0-2 .77-3.27.82-1.31.05-2.3-1.32-3.14-2.53C4.25 17 2.94 12.45 4.7 9.39c.87-1.52 2.43-2.48 4.12-2.51 1.28-.02 2.5.87 3.29.87.78 0 2.26-1.07 3.81-.91.65.03 2.47.26 3.64 1.98-.09.06-2.17 1.28-2.15 3.81.03 3.02 2.65 4.03 2.68 4.04-.03.07-.42 1.44-1.38 2.83M15.96 6.33c.67-.81 1.12-1.94 1-3.08-.96.04-2.13.64-2.82 1.45-.61.71-1.15 1.87-1 2.98 1.07.08 2.15-.54 2.82-1.35z"/>
</svg>"""

PLAY_ICON_SVG = """<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
  <path d="M3.61 1.814L13.793 12 3.61 22.186a.996.996 0 0 1-.61-.92V2.734a1 1 0 0 1 .61-.92zm11.21 11.213l2.633 2.633-11.22 6.39 8.587-9.023zm3.67-3.142l2.14 1.219c.68.387.68 1.405 0 1.792l-2.14 1.219-2.96-2.96 2.96-2.27zM6.233 1.95l11.22 6.39-2.633 2.633L6.233 1.95z"/>
</svg>"""

GITHUB_ICON_SVG = """<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
  <path d="M12 2C6.477 2 2 6.484 2 12.017c0 4.425 2.865 8.18 6.839 9.504.5.092.682-.217.682-.483 0-.237-.008-.868-.013-1.703-2.782.605-3.369-1.343-3.369-1.343-.454-1.158-1.11-1.466-1.11-1.466-.908-.62.069-.608.069-.608 1.003.07 1.53 1.032 1.53 1.032.892 1.53 2.341 1.088 2.91.832.092-.647.35-1.088.636-1.338-2.22-.253-4.555-1.113-4.555-4.951 0-1.093.39-1.988 1.029-2.688-.103-.253-.446-1.272.098-2.65 0 0 .84-.27 2.75 1.026A9.564 9.564 0 0 1 12 6.844a9.59 9.59 0 0 1 2.504.337c1.909-1.296 2.747-1.027 2.747-1.027.546 1.379.202 2.398.1 2.651.64.7 1.028 1.595 1.028 2.688 0 3.848-2.339 4.695-4.566 4.943.359.309.678.92.678 1.855 0 1.338-.012 2.419-.012 2.747 0 .268.18.58.688.482A10.02 10.02 0 0 0 22 12.017C22 6.484 17.522 2 12 2z"/>
</svg>"""

LOCK_ICON_SVG = """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
  <rect x="4" y="11" width="16" height="10" rx="3"/>
  <path d="M8 11V7a4 4 0 0 1 8 0v4"/>
  <circle cx="12" cy="16" r="1.2" fill="currentColor" stroke="none"/>
</svg>"""


def make_styled_qr_svg(
    url: str,
    fg: str = "#0A0A10",
    eye_accent: str = "#7C5CFF",
    bg: str = "#FFFFFF",
    badge: str = "apple",
) -> str:
    """Generate a scannable, studio-styled SVG QR code with rounded finder eyes and center badge."""
    qr = qrcode.QRCode(
        version=None,
        error_correction=ERROR_CORRECT_H,
        box_size=1,
        border=0,
    )
    qr.add_data(url)
    qr.make(fit=True)
    matrix = qr.get_matrix()
    n = len(matrix)
    quiet = 3
    total = n + quiet * 2

    def in_finder(r: int, c: int) -> bool:
        return (r < 7 and c < 7) or (r < 7 and c >= n - 7) or (r >= n - 7 and c < 7)

    center = n / 2.0
    cutout_half = n * 0.125

    def in_center(r: int, c: int) -> bool:
        return abs((r + 0.5) - center) < cutout_half and abs((c + 0.5) - center) < cutout_half

    parts: list[str] = [
        f'<svg viewBox="0 0 {total} {total}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="QR code for {badge}">',
        f'<rect width="{total}" height="{total}" fill="{bg}" rx="2.4"/>',
    ]

    for r in range(n):
        for c in range(n):
            if not matrix[r][c] or in_finder(r, c) or in_center(r, c):
                continue
            x = c + quiet
            y = r + quiet
            parts.append(
                f'<rect x="{x + 0.07:.2f}" y="{y + 0.07:.2f}" width="0.86" height="0.86" rx="0.32" fill="{fg}"/>'
            )

    for fr, fc in [(0, 0), (0, n - 7), (n - 7, 0)]:
        fx = fc + quiet
        fy = fr + quiet
        parts.append(
            f'<rect x="{fx + 0.5:.2f}" y="{fy + 0.5:.2f}" width="6" height="6" rx="1.65" '
            f'fill="none" stroke="{fg}" stroke-width="1"/>'
        )
        parts.append(
            f'<rect x="{fx + 2:.2f}" y="{fy + 2:.2f}" width="3" height="3" rx="0.92" fill="{eye_accent}"/>'
        )

    cx = quiet + center
    cy = quiet + center
    badge_size = cutout_half * 2.05
    bx = cx - badge_size / 2
    by = cy - badge_size / 2
    parts.append(
        f'<rect x="{bx:.2f}" y="{by:.2f}" width="{badge_size:.2f}" height="{badge_size:.2f}" '
        f'rx="{badge_size * 0.28:.2f}" fill="{bg}"/>'
    )
    icon_scale = (badge_size * 0.66) / 24.0
    ix = cx - 12 * icon_scale
    iy = cy - 12 * icon_scale
    if badge == "apple":
        path_d = (
            "M18.71 19.5c-.83 1.24-1.71 2.45-3.05 2.47-1.34.03-1.77-.79-3.29-.79-1.53 0-2 .77-3.27.82"
            "-1.31.05-2.3-1.32-3.14-2.53C4.25 17 2.94 12.45 4.7 9.39c.87-1.52 2.43-2.48 4.12-2.51"
            " 1.28-.02 2.5.87 3.29.87.78 0 2.26-1.07 3.81-.91.65.03 2.47.26 3.64 1.98-.09.06-2.17"
            " 1.28-2.15 3.81.03 3.02 2.65 4.03 2.68 4.04-.03.07-.42 1.44-1.38 2.83M15.96 6.33"
            "c.67-.81 1.12-1.94 1-3.08-.96.04-2.13.64-2.82 1.45-.61.71-1.15 1.87-1 2.98"
            " 1.07.08 2.15-.54 2.82-1.35z"
        )
    else:
        path_d = (
            "M3.61 1.814L13.793 12 3.61 22.186a.996.996 0 0 1-.61-.92V2.734a1 1 0 0 1 .61-.92z"
            "m11.21 11.213l2.633 2.633-11.22 6.39 8.587-9.023zm3.67-3.142l2.14 1.219"
            "c.68.387.68 1.405 0 1.792l-2.14 1.219-2.96-2.96 2.96-2.27zM6.233 1.95l11.22 6.39-2.633 2.633L6.233 1.95z"
        )
    parts.append(
        f'<g transform="translate({ix:.2f}, {iy:.2f}) scale({icon_scale:.4f})">'
        f'<path d="{path_d}" fill="{eye_accent}"/>'
        f"</g>"
    )
    parts.append("</svg>")
    return "".join(parts)


YEAR = datetime.now().year

I18N_COPY = {
    "en": {
        "meta_title": "keklist — A journal that feels",
        "meta_desc": "Step back to see the breath of your life, name every emotion, and uncover its true cause. Open-source and works offline — all notes are encrypted and stored only on your device.",
        "nav_features": "How it works",
        "nav_security": "Security",
        "nav_github": "Open Source ↗",
        "nav_download": "Get keklist",
        "hero_eyebrow": "MINDFULNESS · OPEN-SOURCE · 100% OFFLINE",
        "hero_title_1": "A journal",
        "hero_title_2": "that feels.",
        "hero_sub": "Step back to see the breath of your life, name every emotion, and uncover its true cause. Open-source and works without internet — all notes are encrypted and stored only on your device.",
        "sig_1_val": "Open-Source",
        "sig_1_lbl": "Verifiable code on GitHub",
        "sig_2_val": "Encrypted",
        "sig_2_lbl": "Stored only on your device",
        "lock_tag_title": "All personal notes stay on your phone",
        "lock_tag_sub": "Encrypted & stored only on your device · works offline",
        "qr_heading": "Scan with your phone",
        "qr_ios_title": "App Store",
        "qr_ios_sub": "iPhone & iPad",
        "qr_android_title": "Google Play",
        "qr_android_sub": "Android",
        "qr_click_hint": "Scan or click to open",
        "btn_ios": "Download on App Store",
        "btn_android": "Get it on Google Play",
        # 4 Core Principles
        "principles_kicker": "FOUR CORE PRINCIPLES",
        "principles_h2": "Not another note app. A mirror for a conscious life.",
        "p1_tag": "01 · AWARENESS",
        "p1_title": "The breath of your life, from above",
        "p1_body": "Meditation observes a single breath. keklist lets you step back and watch the wider rhythm of your days, weeks, and years unfold in one calm canvas.",
        "p2_tag": "02 · EMOTIONAL INTELLIGENCE",
        "p2_title": "Expand the boundaries of your mind",
        "p2_body": "Unnamed feelings run on autopilot. Naming nuanced states — across 40+ emotions and your own custom tags — turns noise into clarity and inner freedom.",
        "p3_tag": "03 · SEARCH FOR TRUTH",
        "p3_title": "Find the real cause behind every emotion",
        "p3_body": "Go beyond surface labels. Put thoughts, photos, voice intonation, and later reflections side by side to see what truly triggered what you felt.",
        "p4_tag": "04 · RADICAL SECURITY",
        "p4_title": "Your data. Your device. Your responsibility.",
        "p4_body": "Honesty requires absolute safety. Open-source, offline without internet — all notes are encrypted and stored only on your device.",
        # Chapters
        "ch_rhythm_tag": "01 · AWARENESS · LONG-ARC RHYTHM",
        "ch_rhythm_title": "Step back and see the waves of your life.",
        "ch_rhythm_body": "Weeks, months, and years in calm visual cards. Spot your brightest periods, notice recurring cycles, and watch yourself evolve — like a macro-level meditation.",
        "ch_awareness_tag": "01 · AWARENESS · LIVING CANVAS",
        "ch_awareness_title": "Watch every day breathe in full context.",
        "ch_awareness_body": "Your camera roll photos and videos gently gather beside your thoughts automatically — turning fragmented moments into a living panorama you can zoom with a pinch.",
        "ch_eq_tag": "02 · EMOTIONAL INTELLIGENCE",
        "ch_eq_title": "Precision of feeling expands the mind.",
        "ch_eq_body": "Choose from 40+ distinct emotional shades — calm, inspired, proud, nostalgic, anxious — or invent your own tags with any emoji. The finer your vocabulary, the clearer your thinking.",
        "ch_voice_tag": "02 · EMOTIONAL INTELLIGENCE · RAW SIGNAL",
        "ch_voice_title": "Say it aloud. Film a circle.",
        "ch_voice_body": "Typing filters and edits what you really feel. Hold to record unfiltered voice intonation or a quick video circle — capturing honest truth before your mind rationalizes it.",
        "ch_truth_tag": "03 · SEARCH FOR TRUTH · ROOT CAUSES",
        "ch_truth_title": "Return to any day — and ask why it really happened.",
        "ch_truth_body": "Scroll across years, search by emotion or keyword, and attach threaded reflections weeks later. Perspective turns raw emotion into genuine insight about your true triggers.",
        "ch_desktop_tag": "03 · DEEP REFLECTION · PHONE AS SERVER",
        "ch_desktop_title": "Think deeply on a full keyboard. Your phone stays the server.",
        "ch_desktop_body": "Turn on local Wi-Fi access and open keklist full-screen in your laptop browser — or write on iPad. Deep long-form inquiry with zero cloud servers in between.",
        # Security Section
        "sec_vault_kicker": "04 · RADICAL SECURITY & OWNERSHIP",
        "sec_vault_title": "Only absolute safety lets you be completely honest.",
        "sec_vault_body": "You cannot search for inner truth if a corporation sits between you and your diary. All notes are encrypted and stored only on your device — nobody, not even its creator, can read a single word.",
        "sec_github_btn": "Inspect source on GitHub ↗",
        "sec_p1_title": "Open-Source Code",
        "sec_p1_body": "The source code is public on GitHub. Don’t take promises on faith — verify yourself that nothing ever leaves your device.",
        "sec_p2_title": "100% Offline · No Internet",
        "sec_p2_body": "Works completely autonomously even in airplane mode. No accounts, no cloud sync, no hidden telemetry on your thoughts.",
        "sec_p3_title": "Encrypted on Your Device",
        "sec_p3_body": "All notes are encrypted and stored locally only on your phone — sealed behind your device’s own hardware security.",
        "sec_p4_title": "Your Data, Your Responsibility",
        "sec_p4_body": "True sovereignty means full control. Export or import your entire archive anytime — you decide where backups live.",
        # Closing CTA
        "cta_eyebrow": "FREE · OPEN-SOURCE · ZERO ACCOUNTS",
        "cta_title": "Step back. Breathe. Know yourself.",
        "cta_sub": "Point your phone camera at a code to install keklist — all notes are encrypted and stored only on your device from the very first tap.",
        "footer_github": "Open Source (GitHub)",
        "footer_privacy": "Privacy Policy",
        "footer_terms": "Terms of Use",
        "footer_copy": f"© {YEAR} keklist. Open-source private journal on your device.",
    },
    "ru": {
        "meta_title": "keklist — Дневник, который чувствует",
        "meta_desc": "Помогает видеть дыхание своей жизни со стороны, называть эмоции и находить их истинные причины. Открытый код и работа без интернета — все заметки зашифрованы и хранятся только на вашем устройстве.",
        "nav_features": "Как это работает",
        "nav_security": "Безопасность",
        "nav_github": "Open Source ↗",
        "nav_download": "Скачать",
        "hero_eyebrow": "ОСОЗНАННОСТЬ · OPEN-SOURCE · 100% ОФЛАЙН",
        "hero_title_1": "Дневник,",
        "hero_title_2": "который чувствует.",
        "hero_sub": "Помогает видеть дыхание своей жизни со стороны, называть эмоции и находить их истинные причины. Открытый код и работа без интернета — все заметки зашифрованы и хранятся только на вашем устройстве.",
        "sig_1_val": "Open-Source",
        "sig_1_lbl": "Открытый код на GitHub",
        "sig_2_val": "Зашифровано",
        "sig_2_lbl": "Хранится только на устройстве",
        "lock_tag_title": "Все личные заметки остаются в телефоне",
        "lock_tag_sub": "Зашифрованы и хранятся только на устройстве · без интернета",
        "qr_heading": "Наведите камеру телефона",
        "qr_ios_title": "App Store",
        "qr_ios_sub": "iPhone и iPad",
        "qr_android_title": "Google Play",
        "qr_android_sub": "Android",
        "qr_click_hint": "Сканируйте или нажмите",
        "btn_ios": "Скачать в App Store",
        "btn_android": "Скачать в Google Play",
        # 4 Core Principles
        "principles_kicker": "ЧЕТЫРЕ ПРИНЦИПА KEKLIST",
        "principles_h2": "Не просто заметки. Зеркало осознанной жизни.",
        "p1_tag": "01 · ОСОЗНАННОСТЬ",
        "p1_title": "Дыхание вашей жизни со стороны",
        "p1_body": "Медитация учит наблюдать вдох и выдох в моменте. keklist даёт тот же ясный взгляд со стороны, но глобальнее — на ритм ваших дней, недель и лет.",
        "p2_tag": "02 · ЭМОЦИОНАЛЬНЫЙ ИНТЕЛЛЕКТ",
        "p2_title": "Расширяет границы разума",
        "p2_body": "Неназванные чувства управляют вами на автопилоте. Точный словарь из 40+ состояний и личные теги превращают внутренний шум в ясность и свободу выбора.",
        "p3_tag": "03 · ПОИСК ИСТИНЫ",
        "p3_title": "Истинные причины появления эмоций",
        "p3_body": "Важно не просто отметить состояние, а понять, откуда оно пришло. Мысли, фото, интонация голоса и рефлексии спустя время открывают настоящие триггеры.",
        "p4_tag": "04 · БЕЗОПАСНОСТЬ",
        "p4_title": "Ваши данные — ваша ответственность",
        "p4_body": "Быть до конца честным с собой можно только в полной безопасности. Открытый код, работа без интернета — все заметки зашифрованы и хранятся только на устройстве.",
        # Chapters
        "ch_rhythm_tag": "01 · ОСОЗНАННОСТЬ · ГЛОБАЛЬНЫЙ РИТМ",
        "ch_rhythm_title": "Медитация масштабом в месяцы и годы.",
        "ch_rhythm_body": "Недели, месяцы и годы в спокойных карточках профиля. Наблюдайте волны состояний, находите самые светлые периоды и замечайте то, что ускользает в суете одного дня.",
        "ch_awareness_tag": "01 · ОСОЗНАННОСТЬ · ЦЕЛЬНЫЙ ВЗГЛЯД",
        "ch_awareness_title": "Увидьте, как дышит каждый ваш день.",
        "ch_awareness_body": "Фото и видео из галереи сами бережно собираются рядом с вашими мыслями. Вся картина дня перед глазами — меняйте масштаб щипком, от плотного обзора до одной детали.",
        "ch_eq_tag": "02 · ЭМОЦИОНАЛЬНЫЙ ИНТЕЛЛЕКТ",
        "ch_eq_title": "Точное имя чувства расширяет разум.",
        "ch_eq_body": "Более 40 оттенков состояний — спокойствие, вдохновение, гордость, ностальгия, тревога — плюс любые ваши личные эмоции с эмодзи. Чем точнее вы называете чувство, тем глубже понимаете себя.",
        "ch_voice_tag": "02 · ЭМОЦИОНАЛЬНЫЙ ИНТЕЛЛЕКТ · БЕЗ ФИЛЬТРОВ",
        "ch_voice_title": "Скажите голосом. Снимите кружок.",
        "ch_voice_body": "Когда мы печатаем, разум успевает приукрасить правду. Удерживайте кнопку, чтобы записать живой голос или видеокружок — сохранить настоящую интонацию до того, как включится самоцензура.",
        "ch_truth_tag": "03 · ПОИСК ИСТИНЫ · ПЕРВОПРИЧИНЫ",
        "ch_truth_title": "Вернитесь в любой день и найдите настоящую причину.",
        "ch_truth_body": "Листайте бесконечный календарь, ищите по эмоциям и словам и добавляйте рефлексии к прошлым записям. Взгляд спустя недели показывает, что на самом деле запускает ваши состояния.",
        "ch_desktop_tag": "03 · ГЛУБОКИЙ РАЗБОР · ТЕЛЕФОН КАК СЕРВЕР",
        "ch_desktop_title": "Размышляйте с ноутбука — сервер остаётся в телефоне.",
        "ch_desktop_body": "Включите локальный доступ по Wi‑Fi и откройте keklist во весь экран в браузере или на iPad. Комфорт большой клавиатуры для глубоких текстов — и всё ещё ноль чужих серверов.",
        # Security Section
        "sec_vault_kicker": "04 · АБСОЛЮТНАЯ БЕЗОПАСНОСТЬ",
        "sec_vault_title": "Супер-безопасно. Потому что иначе не быть честным.",
        "sec_vault_body": "Невозможно искать истину о себе, если между вами и дневником стоит чужое облако. Все заметки зашифрованы и хранятся только на вашем устройстве — к ним физически нет доступа ни у кого, кроме вас.",
        "sec_github_btn": "Проверить код на GitHub ↗",
        "sec_p1_title": "Открытый код (Open-Source)",
        "sec_p1_body": "Исходный код открыт на GitHub. Не нужно верить на слово — любой может проверить, что приложение ничего никуда не отправляет.",
        "sec_p2_title": "Без интернета · 100% офлайн",
        "sec_p2_body": "Работает полностью автономно даже в авиарежиме. Никаких аккаунтов, облачных баз и скрытой синхронизации.",
        "sec_p3_title": "Зашифровано на устройстве",
        "sec_p3_body": "Все личные заметки зашифрованы и хранятся локально только на вашем телефоне — под защитой вашего устройства.",
        "sec_p4_title": "Ваши данные — ваша ответственность",
        "sec_p4_body": "Полный суверенитет без привязки к сервису: открытый экспорт и импорт архива в любой момент. Только вы решаете, где хранить копии.",
        # Closing CTA
        "cta_eyebrow": "БЕСПЛАТНО · OPEN-SOURCE · БЕЗ АККАУНТОВ",
        "cta_title": "Взгляните на жизнь со стороны.",
        "cta_sub": "Наведите камеру телефона на QR-код, чтобы установить keklist — все заметки зашифрованы и хранятся только на вашем устройстве.",
        "footer_github": "Открытый код (GitHub)",
        "footer_privacy": "Политика конфиденциальности",
        "footer_terms": "Условия использования",
        "footer_copy": f"© {YEAR} keklist. Открытый личный дневник на вашем устройстве.",
    },
}


def build_html() -> str:
    qr_ios = make_styled_qr_svg(IOS_URL, fg="#0A0A10", eye_accent="#7C5CFF", bg="#FFFFFF", badge="apple")
    qr_android = make_styled_qr_svg(ANDROID_URL, fg="#0A0A10", eye_accent="#10B981", bg="#FFFFFF", badge="play")
    dict_json = json.dumps(I18N_COPY, ensure_ascii=False)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>keklist — A journal that feels</title>
  <meta name="description" content="Step back to see the breath of your life, name every emotion, and uncover its true cause. Open-source and works offline — all notes are encrypted and stored only on your device." />
  <meta name="theme-color" content="#050508" />
  <link rel="canonical" href="{SITE_URL}" />
  <link rel="icon" type="image/png" href="assets/favicon.png" />
  <link rel="apple-touch-icon" href="assets/apple-touch-icon.png" />

  <!-- Open Graph / Social -->
  <meta property="og:type" content="website" />
  <meta property="og:url" content="{SITE_URL}" />
  <meta property="og:site_name" content="keklist" />
  <meta property="og:title" content="keklist — A journal that feels" />
  <meta property="og:description" content="Step back to see the breath of your life, name every emotion, and uncover its true cause. Open-source and works offline — all notes are encrypted and stored only on your device." />
  <meta property="og:image" content="{SITE_URL}assets/og-image.png" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="keklist — A journal that feels" />
  <meta name="twitter:description" content="Open-source and works offline — all notes are encrypted and stored only on your device." />
  <meta name="twitter:image" content="{SITE_URL}assets/og-image.png" />

  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Onest:wght@500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" rel="stylesheet" />
  <style>
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}

    :root {{
      --bg: #050508;
      --border: rgba(255, 255, 255, 0.10);
      --border-hi: rgba(255, 255, 255, 0.22);
      --text: #F6F6FA;
      --muted: rgba(246, 246, 250, 0.64);
      --violet: #7C5CFF;
      --cyan: #38BDF8;
      --emerald: #34D399;
      --rose: #FB7185;
      --amber: #FBBF24;
      --label-font: 'Onest', -apple-system, BlinkMacSystemFont, sans-serif;
    }}

    html {{ scroll-behavior: smooth; overflow-x: clip; }}
    body {{
      background: var(--bg);
      color: var(--text);
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
      -webkit-font-smoothing: antialiased;
      line-height: 1.55;
      overflow-x: clip;
    }}
    h1, h2, h3, h4 {{ font-family: 'Plus Jakarta Sans', -apple-system, sans-serif; }}
    .label-font {{ font-family: var(--label-font); }}

    .wrap {{ max-width: 1220px; margin: 0 auto; padding: 0 28px; }}

    .bg-mesh {{
      position: fixed;
      inset: 0;
      pointer-events: none;
      z-index: 0;
      background:
        radial-gradient(ellipse 52% 48% at 76% 18%, rgba(124, 92, 255, 0.24), transparent 70%),
        radial-gradient(ellipse 40% 40% at 18% 22%, rgba(56, 189, 248, 0.10), transparent 68%),
        radial-gradient(ellipse 45% 36% at 80% 82%, rgba(52, 211, 153, 0.10), transparent 70%);
    }}
    nav, header, main, section, footer {{ position: relative; z-index: 1; }}

    /* ── Header ─────────────────────────────────────────────────────── */
    .nav {{
      position: sticky;
      top: 0;
      z-index: 50;
      background: rgba(5, 5, 8, 0.74);
      backdrop-filter: blur(22px) saturate(160%);
      -webkit-backdrop-filter: blur(22px) saturate(160%);
      border-bottom: 1px solid rgba(255,255,255,0.08);
    }}
    .nav-inner {{
      height: 66px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 20px;
    }}
    .brand {{
      display: inline-flex;
      align-items: center;
      gap: 10px;
      color: var(--text);
      text-decoration: none;
      font-weight: 800;
      font-size: 18px;
      letter-spacing: -0.03em;
    }}
    .brand-mark {{
      width: 32px;
      height: 32px;
      border-radius: 9px;
      background: linear-gradient(145deg, #252534, #0C0C12);
      border: 1px solid rgba(255,255,255,0.18);
      display: grid;
      place-items: center;
      padding: 6px;
    }}
    .brand-mark svg {{ width: 100%; height: 100%; }}
    .nav-links {{ display: flex; gap: 28px; align-items: center; }}
    .nav-links a {{
      color: var(--muted);
      text-decoration: none;
      font-size: 14px;
      font-weight: 500;
      transition: color 0.15s;
    }}
    .nav-links a:hover {{ color: #fff; }}
    .nav-right {{ display: flex; align-items: center; gap: 10px; }}
    .lang-pill {{
      display: inline-flex;
      background: rgba(255,255,255,0.05);
      border: 1px solid var(--border);
      border-radius: 999px;
      padding: 2px;
    }}
    .lang-btn {{
      border: none;
      background: transparent;
      color: var(--muted);
      font-family: var(--label-font);
      font-size: 11px;
      font-weight: 700;
      padding: 5px 9px;
      border-radius: 999px;
      cursor: pointer;
      transition: background 0.15s, color 0.15s;
    }}
    .lang-btn.is-active {{ background: rgba(255,255,255,0.16); color: #fff; }}
    .nav-cta {{
      background: linear-gradient(135deg, #8B6EFF, #6344F5);
      color: #fff;
      text-decoration: none;
      font-size: 13px;
      font-weight: 700;
      padding: 9px 17px;
      border-radius: 999px;
      box-shadow: 0 6px 22px rgba(124,92,255,0.35);
      transition: transform 0.15s;
    }}
    .nav-cta:hover {{ transform: translateY(-1px); }}

    /* ── Asymmetric Split Hero ──────────────────────────────────────── */
    .hero {{
      padding: 48px 0 72px;
      border-bottom: 1px solid rgba(255,255,255,0.07);
    }}
    .hero-grid {{
      display: grid;
      grid-template-columns: minmax(0, 1.08fr) minmax(0, 0.92fr);
      gap: 48px;
      align-items: center;
    }}
    .hero-grid > * {{ min-width: 0; }}
    .hero-pill {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 6px 14px;
      border-radius: 999px;
      background: rgba(52, 211, 153, 0.10);
      border: 1px solid rgba(52, 211, 153, 0.30);
      color: #6EE7B7;
      font-family: var(--label-font);
      font-size: 11.5px;
      font-weight: 600;
      letter-spacing: 0.07em;
      margin-bottom: 20px;
      max-width: 100%;
    }}
    .live-dot {{
      width: 7px;
      height: 7px;
      border-radius: 50%;
      background: #34D399;
      box-shadow: 0 0 10px #34D399;
      flex-shrink: 0;
    }}
    .hero-h1 {{
      font-size: clamp(36px, 5.4vw, 76px);
      font-weight: 800;
      line-height: 1.01;
      letter-spacing: -0.044em;
      margin-bottom: 18px;
    }}
    .hero-h1 .grad {{
      background: linear-gradient(100deg, #C4B5FD 0%, #7C5CFF 46%, #38BDF8 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      background-clip: text;
    }}
    .hero-sub {{
      font-size: 17.5px;
      color: var(--muted);
      max-width: 545px;
      line-height: 1.62;
      margin-bottom: 24px;
    }}
    .signal-row {{
      display: flex;
      flex-wrap: wrap;
      gap: 9px;
      margin-bottom: 28px;
    }}
    .signal-chip {{
      display: inline-flex;
      align-items: center;
      gap: 7px;
      padding: 7px 13px;
      border-radius: 10px;
      background: rgba(255,255,255,0.045);
      border: 1px solid rgba(255,255,255,0.09);
      font-size: 12.5px;
      font-weight: 500;
      color: rgba(246,246,250,0.88);
    }}
    .signal-chip b {{ font-family: var(--label-font); font-weight: 700; color: #6EE7B7; }}
    .signal-chip--v b {{ color: #C4B5FD; }}

    /* Desktop Sculpted QR Bar */
    .qr-bar-desktop {{ display: block; }}
    .qr-bar {{
      background: linear-gradient(180deg, rgba(255,255,255,0.065), rgba(255,255,255,0.025));
      border: 1px solid rgba(255,255,255,0.14);
      border-radius: 26px;
      padding: 16px;
      backdrop-filter: blur(22px);
      -webkit-backdrop-filter: blur(22px);
      box-shadow: 0 24px 60px rgba(0,0,0,0.5), 0 1px 0 rgba(255,255,255,0.12) inset;
      max-width: 520px;
    }}
    .qr-bar-head {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 0 4px 12px;
      margin-bottom: 12px;
      border-bottom: 1px solid rgba(255,255,255,0.08);
      font-size: 11.5px;
    }}
    .qr-bar-head .k {{
      font-family: var(--label-font);
      font-weight: 600;
      letter-spacing: 0.06em;
      text-transform: uppercase;
      color: rgba(255,255,255,0.88);
    }}
    .qr-bar-head .h {{ color: var(--muted); }}
    .qr-bar-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }}
    .qr-tile {{
      display: flex;
      align-items: center;
      gap: 13px;
      padding: 11px;
      border-radius: 18px;
      background: rgba(8, 8, 14, 0.72);
      border: 1px solid rgba(255,255,255,0.10);
      text-decoration: none;
      color: var(--text);
      transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
    }}
    .qr-tile:hover {{
      transform: translateY(-3px);
      border-color: rgba(124,92,255,0.6);
      box-shadow: 0 14px 34px rgba(124,92,255,0.22);
    }}
    .qr-tile--android:hover {{
      border-color: rgba(52,211,153,0.6);
      box-shadow: 0 14px 34px rgba(52,211,153,0.18);
    }}
    .qr-reticle {{
      width: 98px;
      height: 98px;
      padding: 5px;
      border-radius: 14px;
      background: #FFFFFF;
      flex-shrink: 0;
      box-shadow: 0 6px 20px rgba(0,0,0,0.4);
    }}
    .qr-reticle svg {{ width: 100%; height: 100%; display: block; }}
    .qr-tile-plat {{
      display: inline-flex;
      align-items: center;
      gap: 5px;
      font-family: var(--label-font);
      font-size: 11px;
      font-weight: 600;
      color: #C4B5FD;
      margin-bottom: 5px;
    }}
    .qr-tile--android .qr-tile-plat {{ color: #6EE7B7; }}
    .qr-tile-plat svg {{ width: 13px; height: 13px; }}
    .qr-tile-name {{ font-size: 15.5px; font-weight: 800; letter-spacing: -0.02em; line-height: 1.15; }}
    .qr-tile-sub {{ font-size: 12px; color: var(--muted); margin-top: 2px; }}

    /* Mobile direct store CTAs */
    .mobile-ctas {{ display: none; flex-direction: column; gap: 11px; }}
    .m-btn {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 10px;
      padding: 15px 20px;
      border-radius: 16px;
      text-decoration: none;
      font-size: 15.5px;
      font-weight: 700;
    }}
    .m-btn svg {{ width: 19px; height: 19px; }}
    .m-btn--ios {{ background: #fff; color: #06060A; }}
    .m-btn--android {{
      background: rgba(255,255,255,0.08);
      color: #fff;
      border: 1px solid var(--border-hi);
    }}

    /* Hero Dual-Device Fan + Non-Overlapping Lock Tag Docked Below */
    .hero-visual-col {{
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 26px;
    }}
    .hero-devices {{
      position: relative;
      display: flex;
      justify-content: center;
      align-items: center;
      width: 100%;
    }}
    .hero-orb {{
      position: absolute;
      width: 420px;
      height: 420px;
      border-radius: 50%;
      background: radial-gradient(circle, rgba(124,92,255,0.34), rgba(56,189,248,0.12) 55%, transparent 72%);
      filter: blur(36px);
      z-index: 0;
    }}
    .phone {{
      width: 288px;
      border-radius: 46px;
      padding: 9px;
      background: linear-gradient(155deg, rgba(255,255,255,0.24), rgba(255,255,255,0.05) 45%, rgba(255,255,255,0.14));
      box-shadow: 0 36px 90px rgba(0,0,0,0.82);
      position: relative;
      z-index: 3;
    }}
    .phone--secondary {{
      position: absolute;
      width: 230px;
      right: 12px;
      bottom: 18px;
      z-index: 2;
      transform: rotate(7deg);
      opacity: 0.94;
      border-radius: 38px;
      padding: 8px;
      box-shadow: 0 28px 70px rgba(0,0,0,0.75);
    }}
    .phone--secondary .phone-inner {{ border-radius: 31px; }}
    .phone--main {{ transform: translateX(-36px) rotate(-1.5deg); }}
    .phone-inner {{
      border-radius: 38px;
      overflow: hidden;
      background: #000;
      aspect-ratio: 9 / 19.45;
    }}
    .phone-inner img, .phone-inner video {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      display: block;
    }}

    /* Clean Privacy Lock Tag with Padlock Perched on Top Edge — Zero Screen Overlap */
    .lock-tag {{
      position: relative;
      z-index: 4;
      width: 100%;
      max-width: 410px;
      padding: 16px 20px 15px 22px;
      border-radius: 20px;
      background: linear-gradient(135deg, rgba(16, 26, 23, 0.86), rgba(10, 14, 16, 0.82));
      border: 1px solid rgba(52, 211, 153, 0.34);
      backdrop-filter: blur(20px);
      -webkit-backdrop-filter: blur(20px);
      box-shadow:
        0 18px 42px rgba(0, 0, 0, 0.52),
        0 0 30px rgba(52, 211, 153, 0.12),
        0 1px 0 rgba(255, 255, 255, 0.10) inset;
    }}
    .lock-badge {{
      position: absolute;
      top: -17px;
      left: 20px;
      width: 34px;
      height: 34px;
      border-radius: 11px;
      background: linear-gradient(145deg, #34D399, #059669);
      color: #04130D;
      display: grid;
      place-items: center;
      box-shadow: 0 8px 22px rgba(52, 211, 153, 0.44), 0 0 0 3px #050508;
    }}
    .lock-badge svg {{ width: 17px; height: 17px; }}
    .lock-tag-title {{
      margin-top: 4px;
      font-family: 'Plus Jakarta Sans', -apple-system, sans-serif;
      font-size: 14.5px;
      font-weight: 700;
      line-height: 1.3;
      color: #F3FFF9;
      letter-spacing: -0.015em;
    }}
    .lock-tag-sub {{
      margin-top: 3px;
      font-family: var(--label-font);
      font-size: 12px;
      font-weight: 500;
      color: rgba(167, 243, 208, 0.82);
    }}

    /* ── 4 Core Principles Grid ─────────────────────────────────────── */
    .principles-section {{
      padding: 88px 0;
      border-bottom: 1px solid rgba(255,255,255,0.07);
    }}
    .sec-head {{ max-width: 720px; margin-bottom: 44px; }}
    .sec-kicker {{
      font-family: var(--label-font);
      font-size: 12px;
      font-weight: 600;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: #A78BFA;
      margin-bottom: 12px;
    }}
    .sec-h2 {{
      font-size: clamp(30px, 4.2vw, 50px);
      font-weight: 800;
      line-height: 1.06;
      letter-spacing: -0.04em;
    }}
    .principles-grid {{
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 16px;
    }}
    .p-card {{
      padding: 26px 24px;
      border-radius: 24px;
      background: linear-gradient(180deg, rgba(255,255,255,0.05), rgba(255,255,255,0.02));
      border: 1px solid rgba(255,255,255,0.10);
      display: flex;
      flex-direction: column;
      gap: 12px;
      position: relative;
      overflow: hidden;
    }}
    .p-card::before {{
      content: '';
      position: absolute;
      inset: 0 0 auto 0;
      height: 2px;
      background: var(--p-accent, #7C5CFF);
      opacity: 0.85;
    }}
    .p-tag {{
      font-family: var(--label-font);
      font-size: 11.5px;
      font-weight: 600;
      letter-spacing: 0.07em;
      text-transform: uppercase;
      color: var(--p-accent, #A78BFA);
    }}
    .p-title {{ font-size: 19px; font-weight: 800; line-height: 1.18; letter-spacing: -0.025em; }}
    .p-body {{ font-size: 14px; color: var(--muted); line-height: 1.6; }}

    /* ── Spotlight Chapters ─────────────────────────────────────────── */
    .chapter {{
      padding: 80px 0;
      border-bottom: 1px solid rgba(255,255,255,0.07);
    }}
    .chapter-grid {{
      display: grid;
      grid-template-columns: minmax(0, 1fr) minmax(0, 1fr);
      gap: 64px;
      align-items: center;
    }}
    .chapter-grid > * {{ min-width: 0; }}
    .chapter--flip .chapter-copy {{ order: 2; }}
    .chapter--flip .chapter-visual {{ order: 1; }}
    .chapter-kicker {{
      font-family: var(--label-font);
      font-size: 12px;
      font-weight: 600;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      margin-bottom: 14px;
      color: var(--accent, #A78BFA);
    }}
    .chapter-h2 {{
      font-size: clamp(28px, 3.8vw, 46px);
      font-weight: 800;
      line-height: 1.06;
      letter-spacing: -0.038em;
      margin-bottom: 16px;
    }}
    .chapter-p {{ font-size: 16.5px; color: var(--muted); line-height: 1.65; max-width: 500px; }}
    .chapter-chips {{ display: flex; flex-wrap: wrap; gap: 8px; margin-top: 22px; }}
    .g-chip {{
      font-size: 13px;
      font-weight: 600;
      padding: 7px 14px;
      border-radius: 999px;
      background: rgba(255,255,255,0.055);
      border: 1px solid rgba(255,255,255,0.12);
    }}
    .spotlight-stage {{
      display: flex;
      justify-content: center;
      align-items: center;
      padding: 36px 24px;
      border-radius: 34px;
      background: radial-gradient(ellipse 75% 75% at 50% 50%, var(--stage-glow, rgba(124,92,255,0.16)), rgba(255,255,255,0.025) 75%);
      border: 1px solid rgba(255,255,255,0.09);
      overflow: hidden;
    }}
    .spotlight-stage .phone {{ width: 266px; border-radius: 42px; padding: 8px; }}
    .spotlight-stage .phone-inner {{ border-radius: 35px; }}
    .ipad-frame {{
      width: 100%;
      border-radius: 18px;
      overflow: hidden;
      border: 1px solid rgba(255,255,255,0.16);
      box-shadow: 0 28px 64px rgba(0,0,0,0.7);
    }}
    .ipad-frame img {{ width: 100%; display: block; }}

    /* ── Radical Security Vault Section ─────────────────────────────── */
    .security-section {{
      padding: 96px 0;
      border-bottom: 1px solid rgba(255,255,255,0.07);
      background: radial-gradient(ellipse 70% 60% at 50% 0%, rgba(52,211,153,0.13), transparent 72%);
    }}
    .security-top {{
      display: grid;
      grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.85fr);
      gap: 48px;
      align-items: center;
      margin-bottom: 44px;
    }}
    .security-top > * {{ min-width: 0; }}
    .github-btn {{
      display: inline-flex;
      align-items: center;
      gap: 10px;
      margin-top: 24px;
      padding: 12px 20px;
      border-radius: 14px;
      background: rgba(52, 211, 153, 0.12);
      border: 1px solid rgba(52, 211, 153, 0.40);
      color: #A7F3D0;
      text-decoration: none;
      font-size: 14px;
      font-weight: 700;
      transition: background 0.18s, transform 0.18s;
    }}
    .github-btn:hover {{ background: rgba(52, 211, 153, 0.2); transform: translateY(-2px); }}
    .github-btn svg {{ width: 18px; height: 18px; }}

    .sec-proof-grid {{ display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px; }}
    .proof-card {{
      padding: 24px 22px;
      border-radius: 22px;
      background: rgba(8, 12, 11, 0.78);
      border: 1px solid rgba(52, 211, 153, 0.22);
    }}
    .proof-num {{
      font-family: var(--label-font);
      font-size: 11.5px;
      font-weight: 600;
      letter-spacing: 0.07em;
      text-transform: uppercase;
      color: #34D399;
      margin-bottom: 10px;
    }}
    .proof-card h4 {{ font-size: 16.5px; font-weight: 800; margin-bottom: 8px; letter-spacing: -0.02em; }}
    .proof-card p {{ font-size: 13.8px; color: var(--muted); line-height: 1.58; }}

    /* ── Closing CTA ────────────────────────────────────────────────── */
    .closing {{
      padding: 88px 0 96px;
      background: radial-gradient(ellipse 60% 70% at 50% 100%, rgba(124,92,255,0.22), transparent 72%);
    }}
    .closing-grid {{
      display: grid;
      grid-template-columns: minmax(0, 1fr) auto;
      gap: 48px;
      align-items: center;
    }}
    .closing-grid > * {{ min-width: 0; }}
    .closing h2 {{
      font-size: clamp(32px, 4.6vw, 56px);
      font-weight: 800;
      letter-spacing: -0.04em;
      line-height: 1.03;
      margin-bottom: 14px;
    }}
    .closing p {{ font-size: 17px; color: var(--muted); max-width: 490px; }}

    footer {{ border-top: 1px solid rgba(255,255,255,0.08); padding: 28px 0; }}
    .footer-inner {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 14px;
      font-size: 13px;
      color: var(--muted);
    }}
    .footer-links {{ display: flex; gap: 24px; flex-wrap: wrap; }}
    .footer-links a {{ color: var(--muted); text-decoration: none; }}
    .footer-links a:hover {{ color: #fff; }}

    /* ── Responsive ─────────────────────────────────────────────────── */
    @media (max-width: 1020px) {{
      .hero-grid, .chapter-grid, .security-top, .closing-grid {{ grid-template-columns: 1fr; gap: 38px; }}
      .chapter--flip .chapter-copy {{ order: 1; }}
      .chapter--flip .chapter-visual {{ order: 2; }}
      .phone--secondary {{ display: none; }}
      .phone--main {{ transform: none; }}
      .principles-grid, .sec-proof-grid {{ grid-template-columns: repeat(2, 1fr); }}
    }}
    @media (max-width: 780px) {{
      .nav-links {{ display: none; }}
      .nav-cta {{ padding: 7px 13px; font-size: 12px; }}
      .hero-pill {{ font-size: 9.8px; letter-spacing: 0.04em; padding: 5px 11px; }}
      .qr-bar-desktop {{ display: none; }}
      .mobile-ctas {{ display: flex; width: 100%; }}
      .wrap {{ padding: 0 18px; }}
      .hero {{ padding: 34px 0 54px; }}
      .hero-sub {{ font-size: 15.5px; }}
      .phone {{ width: 272px; }}
      .lock-tag {{ max-width: 310px; }}
      .principles-grid, .sec-proof-grid {{ grid-template-columns: 1fr; }}
      .chapter, .principles-section, .security-section {{ padding: 56px 0; }}
    }}
  </style>
</head>
<body>
  <div class="bg-mesh" aria-hidden="true"></div>

  <nav class="nav">
    <div class="wrap nav-inner">
      <a class="brand" href="#">
        <span class="brand-mark">{BRAND_MARK_SVG}</span>
        <span>keklist</span>
      </a>
      <div class="nav-links">
        <a href="#chapters" data-i18n="nav_features">How it works</a>
        <a href="#security" data-i18n="nav_security">Security</a>
        <a href="{GITHUB_URL}" target="_blank" rel="noopener" data-i18n="nav_github">Open Source ↗</a>
      </div>
      <div class="nav-right">
        <div class="lang-pill" role="group" aria-label="Language">
          <button class="lang-btn" data-lang="en" type="button">EN</button>
          <button class="lang-btn" data-lang="ru" type="button">RU</button>
        </div>
        <a class="nav-cta" href="#download" data-i18n="nav_download">Get keklist</a>
      </div>
    </div>
  </nav>

  <!-- Asymmetric Spotlight Hero -->
  <header class="hero">
    <div class="wrap hero-grid">
      <div>
        <div class="hero-pill">
          <span class="live-dot"></span>
          <span data-i18n="hero_eyebrow">MINDFULNESS · OPEN-SOURCE · 100% OFFLINE</span>
        </div>
        <h1 class="hero-h1">
          <span data-i18n="hero_title_1">A journal</span><br/>
          <span class="grad" data-i18n="hero_title_2">that feels.</span>
        </h1>
        <p class="hero-sub" data-i18n="hero_sub">
          Step back to see the breath of your life, name every emotion, and uncover its true cause. Open-source and works without internet — all notes are encrypted and stored only on your device.
        </p>

        <div class="signal-row">
          <span class="signal-chip"><b data-i18n="sig_1_val">Open-Source</b> <span data-i18n="sig_1_lbl">Verifiable code on GitHub</span></span>
          <span class="signal-chip signal-chip--v"><b data-i18n="sig_2_val">Encrypted</b> <span data-i18n="sig_2_lbl">Stored only on your device</span></span>
        </div>

        <!-- Desktop Sculpted QR Bar -->
        <div class="qr-bar-desktop">
          <div class="qr-bar">
            <div class="qr-bar-head">
              <span class="k" data-i18n="qr_heading">Scan with your phone</span>
              <span class="h" data-i18n="qr_click_hint">Scan or click to open</span>
            </div>
            <div class="qr-bar-grid">
              <a class="qr-tile" href="{IOS_URL}" target="_blank" rel="noopener">
                <div class="qr-reticle">{qr_ios}</div>
                <div>
                  <div class="qr-tile-plat">{APPLE_ICON_SVG}<span>iOS</span></div>
                  <div class="qr-tile-name" data-i18n="qr_ios_title">App Store</div>
                  <div class="qr-tile-sub" data-i18n="qr_ios_sub">iPhone &amp; iPad</div>
                </div>
              </a>
              <a class="qr-tile qr-tile--android" href="{ANDROID_URL}" target="_blank" rel="noopener">
                <div class="qr-reticle">{qr_android}</div>
                <div>
                  <div class="qr-tile-plat">{PLAY_ICON_SVG}<span>Android</span></div>
                  <div class="qr-tile-name" data-i18n="qr_android_title">Google Play</div>
                  <div class="qr-tile-sub" data-i18n="qr_android_sub">Android</div>
                </div>
              </a>
            </div>
          </div>
        </div>

        <!-- Mobile Direct Store Buttons -->
        <div class="mobile-ctas">
          <a class="m-btn m-btn--ios" href="{IOS_URL}" target="_blank" rel="noopener">
            {APPLE_ICON_SVG}
            <span data-i18n="btn_ios">Download on App Store</span>
          </a>
          <a class="m-btn m-btn--android" href="{ANDROID_URL}" target="_blank" rel="noopener">
            {PLAY_ICON_SVG}
            <span data-i18n="btn_android">Get it on Google Play</span>
          </a>
        </div>
      </div>

      <!-- Dual-Device Fan + Non-Overlapping Lock Tag -->
      <div class="hero-visual-col">
        <div class="hero-devices">
          <div class="hero-orb" aria-hidden="true"></div>
          <div class="phone phone--main">
            <div class="phone-inner">
              <img data-day-screen src="assets/screens/day_en.webp" alt="keklist living diary" fetchpriority="high" />
            </div>
          </div>
          <div class="phone phone--secondary" aria-hidden="true">
            <div class="phone-inner">
              <img src="assets/screens/emotions.webp" alt="" />
            </div>
          </div>
        </div>

        <div class="lock-tag">
          <span class="lock-badge">{LOCK_ICON_SVG}</span>
          <div class="lock-tag-title" data-i18n="lock_tag_title">All personal notes stay on your phone</div>
          <div class="lock-tag-sub" data-i18n="lock_tag_sub">Encrypted &amp; stored only on your device · works offline</div>
        </div>
      </div>
    </div>
  </header>

  <!-- 4 Core Principles Overview -->
  <section class="principles-section" aria-label="Core principles">
    <div class="wrap">
      <div class="sec-head">
        <div class="sec-kicker" data-i18n="principles_kicker">FOUR CORE PRINCIPLES</div>
        <h2 class="sec-h2" data-i18n="principles_h2">Not another note app. A mirror for a conscious life.</h2>
      </div>
      <div class="principles-grid">
        <article class="p-card" style="--p-accent: #38BDF8;">
          <div class="p-tag" data-i18n="p1_tag">01 · AWARENESS</div>
          <h3 class="p-title" data-i18n="p1_title">The breath of your life, from above</h3>
          <p class="p-body" data-i18n="p1_body">Meditation observes a single breath. keklist lets you step back and watch the wider rhythm of your days, weeks, and years unfold in one calm canvas.</p>
        </article>
        <article class="p-card" style="--p-accent: #A78BFA;">
          <div class="p-tag" data-i18n="p2_tag">02 · EMOTIONAL INTELLIGENCE</div>
          <h3 class="p-title" data-i18n="p2_title">Expand the boundaries of your mind</h3>
          <p class="p-body" data-i18n="p2_body">Unnamed feelings run on autopilot. Naming nuanced states — across 40+ emotions and your own custom tags — turns noise into clarity and inner freedom.</p>
        </article>
        <article class="p-card" style="--p-accent: #FBBF24;">
          <div class="p-tag" data-i18n="p3_tag">03 · SEARCH FOR TRUTH</div>
          <h3 class="p-title" data-i18n="p3_title">Find the real cause behind every emotion</h3>
          <p class="p-body" data-i18n="p3_body">Go beyond surface labels. Put thoughts, photos, voice intonation, and later reflections side by side to see what truly triggered what you felt.</p>
        </article>
        <article class="p-card" style="--p-accent: #34D399;">
          <div class="p-tag" data-i18n="p4_tag">04 · RADICAL SECURITY</div>
          <h3 class="p-title" data-i18n="p4_title">Your data. Your device. Your responsibility.</h3>
          <p class="p-body" data-i18n="p4_body">Honesty requires absolute safety. Open-source, offline without internet — all notes are encrypted and stored only on your device.</p>
        </article>
      </div>
    </div>
  </section>

  <!-- Spotlight Value Chapters -->
  <main id="chapters">
    <section class="chapter" style="--accent: #38BDF8; --stage-glow: rgba(56, 189, 248, 0.18);">
      <div class="wrap chapter-grid">
        <div class="chapter-copy">
          <div class="chapter-kicker" data-i18n="ch_rhythm_tag">01 · AWARENESS · LONG-ARC RHYTHM</div>
          <h2 class="chapter-h2" data-i18n="ch_rhythm_title">Step back and see the waves of your life.</h2>
          <p class="chapter-p" data-i18n="ch_rhythm_body">Weeks, months, and years in calm visual cards. Spot your brightest periods, notice recurring cycles, and watch yourself evolve — like a macro-level meditation.</p>
        </div>
        <div class="chapter-visual">
          <div class="spotlight-stage">
            <div class="phone">
              <div class="phone-inner">
                <video autoplay muted loop playsinline poster="assets/screens/insights.webp">
                  <source src="assets/videos/profile.mp4" type="video/mp4" />
                </video>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="chapter chapter--flip" style="--accent: #34D399; --stage-glow: rgba(52, 211, 153, 0.16);">
      <div class="wrap chapter-grid">
        <div class="chapter-copy">
          <div class="chapter-kicker" data-i18n="ch_awareness_tag">01 · AWARENESS · LIVING CANVAS</div>
          <h2 class="chapter-h2" data-i18n="ch_awareness_title">Watch every day breathe in full context.</h2>
          <p class="chapter-p" data-i18n="ch_awareness_body">Your camera roll photos and videos gently gather beside your thoughts automatically — turning fragmented moments into a living panorama you can zoom with a pinch.</p>
        </div>
        <div class="chapter-visual">
          <div class="spotlight-stage">
            <div class="phone">
              <div class="phone-inner">
                <video autoplay muted loop playsinline poster="assets/screens/gallery.webp">
                  <source src="assets/videos/gallery.mp4" type="video/mp4" />
                </video>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="chapter" style="--accent: #A78BFA; --stage-glow: rgba(124, 92, 255, 0.22);">
      <div class="wrap chapter-grid">
        <div class="chapter-copy">
          <div class="chapter-kicker" data-i18n="ch_eq_tag">02 · EMOTIONAL INTELLIGENCE</div>
          <h2 class="chapter-h2" data-i18n="ch_eq_title">Precision of feeling expands the mind.</h2>
          <p class="chapter-p" data-i18n="ch_eq_body">Choose from 40+ distinct emotional shades — calm, inspired, proud, nostalgic, anxious — or invent your own tags with any emoji. The finer your vocabulary, the clearer your thinking.</p>
          <div class="chapter-chips">
            <span class="g-chip">✨ Inspired</span>
            <span class="g-chip">😌 Calm</span>
            <span class="g-chip">💪 Proud</span>
            <span class="g-chip">🙏 Grateful</span>
            <span class="g-chip">+ Custom</span>
          </div>
        </div>
        <div class="chapter-visual">
          <div class="spotlight-stage">
            <div class="phone">
              <div class="phone-inner">
                <img src="assets/screens/emotions.webp" alt="Emotion vocabulary" loading="lazy" />
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="chapter chapter--flip" style="--accent: #FB7185; --stage-glow: rgba(251, 113, 133, 0.19);">
      <div class="wrap chapter-grid">
        <div class="chapter-copy">
          <div class="chapter-kicker" data-i18n="ch_voice_tag">02 · EMOTIONAL INTELLIGENCE · RAW SIGNAL</div>
          <h2 class="chapter-h2" data-i18n="ch_voice_title">Say it aloud. Film a circle.</h2>
          <p class="chapter-p" data-i18n="ch_voice_body">Typing filters and edits what you really feel. Hold to record unfiltered voice intonation or a quick video circle — capturing honest truth before your mind rationalizes it.</p>
        </div>
        <div class="chapter-visual">
          <div class="spotlight-stage">
            <div class="phone">
              <div class="phone-inner">
                <video autoplay muted loop playsinline poster="assets/screens/voice.webp">
                  <source src="assets/videos/circles.mp4" type="video/mp4" />
                </video>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="chapter" style="--accent: #FBBF24; --stage-glow: rgba(251, 191, 36, 0.16);">
      <div class="wrap chapter-grid">
        <div class="chapter-copy">
          <div class="chapter-kicker" data-i18n="ch_truth_tag">03 · SEARCH FOR TRUTH · ROOT CAUSES</div>
          <h2 class="chapter-h2" data-i18n="ch_truth_title">Return to any day — and ask why it really happened.</h2>
          <p class="chapter-p" data-i18n="ch_truth_body">Scroll across years, search by emotion or keyword, and attach threaded reflections weeks later. Perspective turns raw emotion into genuine insight about your true triggers.</p>
        </div>
        <div class="chapter-visual">
          <div class="spotlight-stage">
            <div class="phone">
              <div class="phone-inner">
                <img src="assets/screens/calendar.webp" alt="Calendar &amp; reflections" loading="lazy" />
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="chapter chapter--flip" style="--accent: #38BDF8; --stage-glow: rgba(56, 189, 248, 0.17);">
      <div class="wrap chapter-grid">
        <div class="chapter-copy">
          <div class="chapter-kicker" data-i18n="ch_desktop_tag">03 · DEEP REFLECTION · PHONE AS SERVER</div>
          <h2 class="chapter-h2" data-i18n="ch_desktop_title">Think deeply on a full keyboard. Your phone stays the server.</h2>
          <p class="chapter-p" data-i18n="ch_desktop_body">Turn on local Wi-Fi access and open keklist full-screen in your laptop browser — or write on iPad. Deep long-form inquiry with zero cloud servers in between.</p>
        </div>
        <div class="chapter-visual">
          <div class="spotlight-stage" style="padding: 24px;">
            <div class="ipad-frame">
              <img src="assets/screens/ipad_en.webp" alt="keklist on iPad and desktop browser" loading="lazy" />
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 04 Radical Security Vault -->
    <section id="security" class="security-section">
      <div class="wrap">
        <div class="security-top">
          <div>
            <div class="sec-kicker" style="color: #34D399;" data-i18n="sec_vault_kicker">04 · RADICAL SECURITY &amp; OWNERSHIP</div>
            <h2 class="sec-h2" style="margin-bottom: 16px;" data-i18n="sec_vault_title">Only absolute safety lets you be completely honest.</h2>
            <p class="chapter-p" data-i18n="sec_vault_body">You cannot search for inner truth if a corporation sits between you and your diary. All notes are encrypted and stored only on your device — nobody, not even its creator, can read a single word.</p>
            <a class="github-btn" href="{GITHUB_URL}" target="_blank" rel="noopener">
              {GITHUB_ICON_SVG}
              <span data-i18n="sec_github_btn">Inspect source on GitHub ↗</span>
            </a>
          </div>
          <div class="spotlight-stage" style="--stage-glow: rgba(52,211,153,0.22);">
            <div class="phone" style="width: 246px;">
              <div class="phone-inner">
                <img src="assets/screens/privacy.webp" alt="On-device privacy settings" loading="lazy" />
              </div>
            </div>
          </div>
        </div>

        <div class="sec-proof-grid">
          <div class="proof-card">
            <div class="proof-num">01 · Open-Source</div>
            <h4 data-i18n="sec_p1_title">Open-Source Code</h4>
            <p data-i18n="sec_p1_body">The source code is public on GitHub. Don’t take promises on faith — verify yourself that nothing ever leaves your device.</p>
          </div>
          <div class="proof-card">
            <div class="proof-num">02 · 100% Offline</div>
            <h4 data-i18n="sec_p2_title">100% Offline · No Internet</h4>
            <p data-i18n="sec_p2_body">Works completely autonomously even in airplane mode. No accounts, no cloud sync, no hidden telemetry on your thoughts.</p>
          </div>
          <div class="proof-card">
            <div class="proof-num">03 · Encrypted</div>
            <h4 data-i18n="sec_p3_title">Encrypted on Your Device</h4>
            <p data-i18n="sec_p3_body">All notes are encrypted and stored locally only on your phone — sealed behind your device’s own hardware security.</p>
          </div>
          <div class="proof-card">
            <div class="proof-num">04 · Ownership</div>
            <h4 data-i18n="sec_p4_title">Your Data, Your Responsibility</h4>
            <p data-i18n="sec_p4_body">True sovereignty means full control. Export or import your entire archive anytime — you decide where backups live.</p>
          </div>
        </div>
      </div>
    </section>
  </main>

  <!-- Closing CTA -->
  <section id="download" class="closing">
    <div class="wrap closing-grid">
      <div>
        <div class="chapter-kicker" style="--accent: #C4B5FD;" data-i18n="cta_eyebrow">FREE · OPEN-SOURCE · ZERO ACCOUNTS</div>
        <h2 data-i18n="cta_title">Step back. Breathe. Know yourself.</h2>
        <p data-i18n="cta_sub">Point your phone camera at a code to install keklist — all notes are encrypted and stored only on your device from the very first tap.</p>
        <div class="mobile-ctas" style="margin-top: 26px;">
          <a class="m-btn m-btn--ios" href="{IOS_URL}" target="_blank" rel="noopener">
            {APPLE_ICON_SVG}
            <span data-i18n="btn_ios">Download on App Store</span>
          </a>
          <a class="m-btn m-btn--android" href="{ANDROID_URL}" target="_blank" rel="noopener">
            {PLAY_ICON_SVG}
            <span data-i18n="btn_android">Get it on Google Play</span>
          </a>
        </div>
      </div>

      <div class="qr-bar-desktop">
        <div class="qr-bar">
          <div class="qr-bar-head">
            <span class="k" data-i18n="qr_heading">Scan with your phone</span>
            <span class="h" data-i18n="qr_click_hint">Scan or click to open</span>
          </div>
          <div class="qr-bar-grid">
            <a class="qr-tile" href="{IOS_URL}" target="_blank" rel="noopener">
              <div class="qr-reticle">{qr_ios}</div>
              <div>
                <div class="qr-tile-plat">{APPLE_ICON_SVG}<span>iOS</span></div>
                <div class="qr-tile-name" data-i18n="qr_ios_title">App Store</div>
                <div class="qr-tile-sub" data-i18n="qr_ios_sub">iPhone &amp; iPad</div>
              </div>
            </a>
            <a class="qr-tile qr-tile--android" href="{ANDROID_URL}" target="_blank" rel="noopener">
              <div class="qr-reticle">{qr_android}</div>
              <div>
                <div class="qr-tile-plat">{PLAY_ICON_SVG}<span>Android</span></div>
                <div class="qr-tile-name" data-i18n="qr_android_title">Google Play</div>
                <div class="qr-tile-sub" data-i18n="qr_android_sub">Android</div>
              </div>
            </a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <footer>
    <div class="wrap footer-inner">
      <span data-i18n="footer_copy">© {YEAR} keklist. Open-source private journal on your device.</span>
      <div class="footer-links">
        <a href="{GITHUB_URL}" target="_blank" rel="noopener" data-i18n="footer_github">Open Source (GitHub)</a>
        <a href="{PRIVACY_URL}" target="_blank" rel="noopener" data-i18n="footer_privacy">Privacy Policy</a>
        <a href="{TERMS_URL}" target="_blank" rel="noopener" data-i18n="footer_terms">Terms of Use</a>
      </div>
    </div>
  </footer>

  <script>
    (() => {{
      const DICT = {dict_json};

      function detectLang() {{
        const params = new URLSearchParams(location.search);
        const q = (params.get('lang') || '').toLowerCase();
        if (DICT[q]) return q;
        const saved = localStorage.getItem('keklist_lang');
        if (saved && DICT[saved]) return saved;
        const navLangs = (navigator.languages && navigator.languages.length)
          ? navigator.languages
          : [navigator.language || 'en'];
        const isRu = navLangs.some(l => (l || '').toLowerCase().startsWith('ru'));
        return isRu ? 'ru' : 'en';
      }}

      function applyLang(next, persist) {{
        if (!DICT[next]) return;
        if (persist) localStorage.setItem('keklist_lang', next);
        document.documentElement.lang = next;
        const t = DICT[next];
        document.title = t.meta_title;
        const metaDesc = document.querySelector('meta[name="description"]');
        if (metaDesc) metaDesc.setAttribute('content', t.meta_desc);
        document.querySelectorAll('[data-i18n]').forEach(el => {{
          const key = el.getAttribute('data-i18n');
          if (t[key] !== undefined) el.textContent = t[key];
        }});
        document.querySelectorAll('[data-day-screen]').forEach(img => {{
          img.src = next === 'ru' ? 'assets/screens/day_ru.webp' : 'assets/screens/day_en.webp';
        }});
        document.querySelectorAll('.lang-btn').forEach(btn => {{
          const active = btn.dataset.lang === next;
          btn.classList.toggle('is-active', active);
          btn.setAttribute('aria-pressed', active ? 'true' : 'false');
        }});
      }}

      document.querySelectorAll('.lang-btn').forEach(btn => {{
        btn.addEventListener('click', () => applyLang(btn.dataset.lang, true));
      }});

      applyLang(detectLang(), false);
    }})();
  </script>
</body>
</html>
"""


def main() -> None:
    out = ROOT / "index.html"
    out.write_text(build_html(), encoding="utf-8")
    print(f"✓ Built production 2A Spotlight {out} ({out.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
