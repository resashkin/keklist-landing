#!/usr/bin/env python3
"""
Production landing page generator for keklist (https://keklist.me/).

Usage:
    .venv/bin/python build.py

Generates:
    - index.html (Obsidian Dark Editorial, bilingual EN/RU with browser auto-detection,
                  desktop scanner-reticle QR codes for App Store & Google Play,
                  direct store CTAs on mobile)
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


def make_styled_qr_svg(
    url: str,
    fg: str = "#08080D",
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
                f'<rect x="{x + 0.06:.2f}" y="{y + 0.06:.2f}" width="0.88" height="0.88" rx="0.22" fill="{fg}"/>'
            )

    for fr, fc in [(0, 0), (0, n - 7), (n - 7, 0)]:
        fx = fc + quiet
        fy = fr + quiet
        parts.append(
            f'<rect x="{fx + 0.5:.2f}" y="{fy + 0.5:.2f}" width="6" height="6" rx="1.25" '
            f'fill="none" stroke="{fg}" stroke-width="1"/>'
        )
        parts.append(
            f'<rect x="{fx + 2:.2f}" y="{fy + 2:.2f}" width="3" height="3" rx="0.65" fill="{eye_accent}"/>'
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
        "meta_desc": "Step back to see the breath of your life, name every emotion, and uncover its true cause. Open-source, offline without internet, and encrypted on your device.",
        "nav_features": "How it works",
        "nav_security": "Security",
        "nav_github": "Open Source ↗",
        "nav_download": "Get keklist",
        "hero_eyebrow": "MINDFULNESS · OPEN-SOURCE · 100% OFFLINE",
        "hero_title_1": "A journal",
        "hero_title_2": "that feels.",
        "hero_sub": "Step back to see the breath of your life, name every emotion, and uncover its true cause. Open-source, offline without internet, and encrypted only on your device.",
        "qr_ios_title": "App Store",
        "qr_ios_sub": "iPhone & iPad",
        "qr_android_title": "Google Play",
        "qr_android_sub": "Android",
        "qr_click_hint": "Scan or click to open",
        "btn_ios": "Download on App Store",
        "btn_android": "Get it on Google Play",
        # 4 Core Principles
        "p1_tag": "01 / AWARENESS",
        "p1_title": "The breath of your life, from above",
        "p1_body": "Meditation observes a single breath. keklist lets you step back and watch the wider rhythm of your days, weeks, and years unfold in one calm canvas.",
        "p2_tag": "02 / EMOTIONAL INTELLIGENCE",
        "p2_title": "Expand the boundaries of your mind",
        "p2_body": "Unnamed feelings run on autopilot. Naming nuanced states — across 40+ emotions and your own custom tags — turns noise into clarity and inner freedom.",
        "p3_tag": "03 / SEARCH FOR TRUTH",
        "p3_title": "Find the real cause behind every emotion",
        "p3_body": "Go beyond surface labels. Put thoughts, photos, voice intonation, and later reflections side by side to see what truly triggered what you felt.",
        "p4_tag": "04 / RADICAL SECURITY",
        "p4_title": "Your data. Your device. Your responsibility.",
        "p4_body": "Honesty requires absolute safety. Open-source, offline without internet, encrypted on your device — zero servers, zero accounts, total ownership.",
        # Timeline
        "sec_how_kicker": "HOW THE PRINCIPLES COME ALIVE",
        "sec_how_h2": "Every detail serves honesty with yourself.",
        "ch_rhythm_tag": "01 / AWARENESS · LONG-ARC RHYTHM",
        "ch_rhythm_title": "Step back and see the waves of your life.",
        "ch_rhythm_body": "Weeks, months, and years in calm visual cards. Spot your brightest periods, notice recurring cycles, and watch yourself evolve — like a macro-level meditation.",
        "ch_awareness_tag": "01 / AWARENESS · LIVING CANVAS",
        "ch_awareness_title": "Watch every day breathe in full context.",
        "ch_awareness_body": "Your camera roll photos and videos gently gather beside your thoughts automatically — turning fragmented moments into a living panorama you can zoom with a pinch.",
        "ch_eq_tag": "02 / EMOTIONAL INTELLIGENCE",
        "ch_eq_title": "Precision of feeling expands the mind.",
        "ch_eq_body": "Choose from 40+ distinct emotional shades — calm, inspired, proud, nostalgic, anxious — or invent your own tags with any emoji. The finer your vocabulary, the clearer your thinking.",
        "ch_voice_tag": "02 / EMOTIONAL INTELLIGENCE · RAW SIGNAL",
        "ch_voice_title": "Say it aloud. Film a circle.",
        "ch_voice_body": "Typing filters and edits what you really feel. Hold to record unfiltered voice intonation or a quick video circle — capturing honest truth before your mind rationalizes it.",
        "ch_truth_tag": "03 / SEARCH FOR TRUTH · ROOT CAUSES",
        "ch_truth_title": "Return to any day — and ask why it really happened.",
        "ch_truth_body": "Scroll across years, search by emotion or keyword, and attach threaded reflections weeks later. Perspective turns raw emotion into genuine insight about your true triggers.",
        "ch_desktop_tag": "03 / DEEP REFLECTION · PHONE AS SERVER",
        "ch_desktop_title": "Think deeply on a full keyboard. Your phone stays the server.",
        "ch_desktop_body": "Turn on local Wi-Fi access and open keklist full-screen in your laptop browser — or write on iPad. Deep long-form inquiry with zero cloud servers in between.",
        # Security Section
        "sec_vault_kicker": "04 / RADICAL SECURITY & OWNERSHIP",
        "sec_vault_title": "Only absolute safety lets you be completely honest.",
        "sec_vault_body": "You cannot search for inner truth if a corporation sits between you and your diary. keklist is engineered so nobody — not even its creator — can ever read a single word.",
        "sec_github_btn": "Inspect source on GitHub ↗",
        "sec_p1_title": "Open-Source Code",
        "sec_p1_body": "The source code is public on GitHub. Don’t take promises on faith — verify yourself that nothing ever leaves your device.",
        "sec_p2_title": "100% Offline · No Internet",
        "sec_p2_body": "Works completely autonomously even in airplane mode. No accounts, no cloud sync, no hidden telemetry on your thoughts.",
        "sec_p3_title": "Encrypted on Your Device",
        "sec_p3_body": "Your memories live locally in protected on-device storage — sealed behind your phone’s own hardware security.",
        "sec_p4_title": "Your Data, Your Responsibility",
        "sec_p4_body": "True sovereignty means full control. Export or import your entire archive anytime — you decide where backups live.",
        # Closing CTA
        "cta_eyebrow": "FREE · OPEN-SOURCE · ZERO ACCOUNTS",
        "cta_title": "Step back. Breathe. Know yourself.",
        "cta_sub": "Point your phone camera at a code to install keklist — private, encrypted, and yours from the very first tap.",
        "footer_github": "Open Source (GitHub)",
        "footer_privacy": "Privacy Policy",
        "footer_terms": "Terms of Use",
        "footer_copy": f"© {YEAR} keklist. Open-source private journal on your device.",
    },
    "ru": {
        "meta_title": "keklist — Дневник, который чувствует",
        "meta_desc": "Помогает видеть дыхание своей жизни со стороны, называть эмоции и находить их истинные причины. Открытый код, без интернета и зашифровано только на вашем телефоне.",
        "nav_features": "Как это работает",
        "nav_security": "Безопасность",
        "nav_github": "Open Source ↗",
        "nav_download": "Скачать",
        "hero_eyebrow": "ОСОЗНАННОСТЬ · OPEN-SOURCE · 100% ОФЛАЙН",
        "hero_title_1": "Дневник,",
        "hero_title_2": "который чувствует.",
        "hero_sub": "Помогает видеть дыхание своей жизни со стороны, называть эмоции и находить их истинные причины. Открытый код, без интернета и зашифровано только на вашем телефоне.",
        "qr_ios_title": "App Store",
        "qr_ios_sub": "iPhone и iPad",
        "qr_android_title": "Google Play",
        "qr_android_sub": "Android",
        "qr_click_hint": "Сканируйте или нажмите",
        "btn_ios": "Скачать в App Store",
        "btn_android": "Скачать в Google Play",
        # 4 Core Principles
        "p1_tag": "01 / ОСОЗНАННОСТЬ",
        "p1_title": "Дыхание вашей жизни со стороны",
        "p1_body": "Медитация учит наблюдать вдох и выдох в моменте. keklist даёт тот же ясный взгляд со стороны, но глобальнее — на ритм ваших дней, недель и лет.",
        "p2_tag": "02 / ЭМОЦИОНАЛЬНЫЙ ИНТЕЛЛЕКТ",
        "p2_title": "Расширяет границы разума",
        "p2_body": "Неназванные чувства управляют вами на автопилоте. Точный словарь из 40+ состояний и личные теги превращают внутренний шум в ясность и свободу выбора.",
        "p3_tag": "03 / ПОИСК ИСТИНЫ",
        "p3_title": "Истинные причины появления эмоций",
        "p3_body": "Важно не просто отметить состояние, а понять, откуда оно пришло. Мысли, фото, интонация голоса и рефлексии спустя время открывают настоящие триггеры.",
        "p4_tag": "04 / БЕЗОПАСНОСТЬ",
        "p4_title": "Ваши данные — ваша ответственность",
        "p4_body": "Быть до конца честным с собой можно только в полной безопасности. Открытый код, работа без интернета, шифрование на устройстве и ноль облаков.",
        # Timeline
        "sec_how_kicker": "КАК ПРИНЦИПЫ РАБОТАЮТ В ПРИЛОЖЕНИИ",
        "sec_how_h2": "Каждая деталь служит честности с собой.",
        "ch_rhythm_tag": "01 / ОСОЗНАННОСТЬ · ГЛОБАЛЬНЫЙ РИТМ",
        "ch_rhythm_title": "Медитация масштабом в месяцы и годы.",
        "ch_rhythm_body": "Недели, месяцы и годы в спокойных карточках профиля. Наблюдайте волны состояний, находите самые светлые периоды и замечайте то, что ускользает в суете одного дня.",
        "ch_awareness_tag": "01 / ОСОЗНАННОСТЬ · ЦЕЛЬНЫЙ ВЗГЛЯД",
        "ch_awareness_title": "Увидьте, как дышит каждый ваш день.",
        "ch_awareness_body": "Фото и видео из галереи сами бережно собираются рядом с вашими мыслями. Вся картина дня перед глазами — меняйте масштаб щипком, от плотного обзора до одной детали.",
        "ch_eq_tag": "02 / ЭМОЦИОНАЛЬНЫЙ ИНТЕЛЛЕКТ",
        "ch_eq_title": "Точное имя чувства расширяет разум.",
        "ch_eq_body": "Более 40 оттенков состояний — спокойствие, вдохновение, гордость, ностальгия, тревога — плюс любые ваши личные эмоции с эмодзи. Чем точнее вы называете чувство, тем глубже понимаете себя.",
        "ch_voice_tag": "02 / ЭМОЦИОНАЛЬНЫЙ ИНТЕЛЛЕКТ · БЕЗ ФИЛЬТРОВ",
        "ch_voice_title": "Скажите голосом. Снимите кружок.",
        "ch_voice_body": "Когда мы печатаем, разум успевает приукрасить правду. Удерживайте кнопку, чтобы записать живой голос или видеокружок — сохранить настоящую интонацию до того, как включится самоцензура.",
        "ch_truth_tag": "03 / ПОИСК ИСТИНЫ · ПЕРВОПРИЧИНЫ",
        "ch_truth_title": "Вернитесь в любой день и найдите настоящую причину.",
        "ch_truth_body": "Листайте бесконечный календарь, ищите по эмоциям и словам и добавляйте рефлексии к прошлым записям. Взгляд спустя недели показывает, что на самом деле запускает ваши состояния.",
        "ch_desktop_tag": "03 / ГЛУБОКИЙ РАЗБОР · ТЕЛЕФОН КАК СЕРВЕР",
        "ch_desktop_title": "Размышляйте с ноутбука — сервер остаётся в телефоне.",
        "ch_desktop_body": "Включите локальный доступ по Wi‑Fi и откройте keklist во весь экран в браузере или на iPad. Комфорт большой клавиатуры для глубоких текстов — и всё ещё ноль чужих серверов.",
        # Security Section
        "sec_vault_kicker": "04 / АБСОЛЮТНАЯ БЕЗОПАСНОСТЬ",
        "sec_vault_title": "Супер-безопасно. Потому что иначе не быть честным.",
        "sec_vault_body": "Невозможно искать истину о себе, если между вами и дневником стоит чужое облако. Архитектура keklist устроена так, что к вашим мыслям физически нет доступа ни у кого, кроме вас.",
        "sec_github_btn": "Проверить код на GitHub ↗",
        "sec_p1_title": "Открытый код (Open-Source)",
        "sec_p1_body": "Исходный код открыт на GitHub. Не нужно верить на слово — любой может проверить, что приложение ничего никуда не отправляет.",
        "sec_p2_title": "Без интернета · 100% офлайн",
        "sec_p2_body": "Работает полностью автономно даже в авиарежиме. Никаких аккаунтов, облачных баз и скрытой синхронизации.",
        "sec_p3_title": "Зашифровано на устройстве",
        "sec_p3_body": "Ваши записи хранятся и шифруются локально прямо на вашем телефоне — под защитой вашего устройства.",
        "sec_p4_title": "Ваши данные — ваша ответственность",
        "sec_p4_body": "Полный суверенитет без привязки к сервису: открытый экспорт и импорт архива в любой момент. Только вы решаете, где хранить копии.",
        # Closing CTA
        "cta_eyebrow": "БЕСПЛАТНО · OPEN-SOURCE · БЕЗ АККАУНТОВ",
        "cta_title": "Взгляните на жизнь со стороны.",
        "cta_sub": "Наведите камеру телефона на QR-код, чтобы установить keklist — полностью офлайн, зашифровано и только на вашем устройстве.",
        "footer_github": "Открытый код (GitHub)",
        "footer_privacy": "Политика конфиденциальности",
        "footer_terms": "Условия использования",
        "footer_copy": f"© {YEAR} keklist. Открытый личный дневник на вашем устройстве.",
    },
}


def build_html() -> str:
    qr_ios = make_styled_qr_svg(IOS_URL, fg="#08080D", eye_accent="#7C5CFF", bg="#FFFFFF", badge="apple")
    qr_android = make_styled_qr_svg(ANDROID_URL, fg="#08080D", eye_accent="#38BDF8", bg="#FFFFFF", badge="play")
    dict_json = json.dumps(I18N_COPY, ensure_ascii=False)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>keklist — A journal that feels</title>
  <meta name="description" content="Step back to see the breath of your life, name every emotion, and uncover its true cause. Open-source, offline without internet, and encrypted on your device." />
  <meta name="theme-color" content="#050508" />
  <link rel="canonical" href="{SITE_URL}" />
  <link rel="icon" type="image/png" href="assets/favicon.png" />
  <link rel="apple-touch-icon" href="assets/apple-touch-icon.png" />

  <!-- Open Graph / Social -->
  <meta property="og:type" content="website" />
  <meta property="og:url" content="{SITE_URL}" />
  <meta property="og:site_name" content="keklist" />
  <meta property="og:title" content="keklist — A journal that feels" />
  <meta property="og:description" content="Mindfulness zoomed out to your whole life. Emotional intelligence, root causes of feelings, open-source &amp; 100% offline." />
  <meta property="og:image" content="{SITE_URL}assets/og-image.png" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="keklist — A journal that feels" />
  <meta name="twitter:description" content="Step back to see the breath of your life. Open-source, offline without internet, encrypted on your device." />
  <meta name="twitter:image" content="{SITE_URL}assets/og-image.png" />

  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600;700&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet" />
  <style>
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}

    :root {{
      --bg: #050508;
      --line: rgba(255, 255, 255, 0.09);
      --line-hi: rgba(255, 255, 255, 0.22);
      --text: #F5F5F9;
      --muted: rgba(245, 245, 249, 0.62);
      --violet: #7C5CFF;
      --cyan: #38BDF8;
      --emerald: #34D399;
      --rose: #FB7185;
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

    h1, h2, h3 {{ font-family: 'Plus Jakarta Sans', -apple-system, sans-serif; }}
    .serif {{
      font-family: 'Instrument Serif', Georgia, serif;
      font-style: italic;
      font-weight: 400;
      letter-spacing: -0.01em;
    }}
    .mono {{ font-family: 'JetBrains Mono', ui-monospace, monospace; }}

    .wrap {{ max-width: 1220px; margin: 0 auto; padding: 0 28px; }}

    .horizon-glow {{
      position: fixed;
      inset: 0;
      pointer-events: none;
      z-index: 0;
      background:
        radial-gradient(ellipse 68% 42% at 50% 42%, rgba(124, 92, 255, 0.19), transparent 72%),
        radial-gradient(ellipse 46% 32% at 50% 0%, rgba(56, 189, 248, 0.12), transparent 68%);
    }}
    nav, header, main, section, footer {{ position: relative; z-index: 1; }}

    /* ── Architectural Hairline Nav ─────────────────────────────────── */
    .nav {{
      position: sticky;
      top: 0;
      z-index: 50;
      background: rgba(5, 5, 8, 0.78);
      backdrop-filter: blur(20px);
      -webkit-backdrop-filter: blur(20px);
      border-bottom: 1px solid var(--line);
    }}
    .nav-inner {{
      height: 62px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
    }}
    .brand {{
      display: inline-flex;
      align-items: center;
      gap: 10px;
      color: #fff;
      text-decoration: none;
      font-weight: 700;
      font-size: 16.5px;
      letter-spacing: -0.02em;
    }}
    .brand-mark {{
      width: 28px;
      height: 28px;
      border-radius: 7px;
      border: 1px solid var(--line-hi);
      background: #0F0F16;
      display: grid;
      place-items: center;
      padding: 5px;
    }}
    .brand-mark svg {{ width: 100%; height: 100%; }}
    .nav-links {{ display: flex; gap: 28px; align-items: center; }}
    .nav-links a {{
      color: var(--muted);
      text-decoration: none;
      font-size: 13px;
      letter-spacing: 0.02em;
      transition: color 0.15s;
    }}
    .nav-links a:hover {{ color: #fff; }}
    .nav-right {{ display: flex; align-items: center; gap: 10px; }}
    .lang-box {{
      display: inline-flex;
      border: 1px solid var(--line);
      border-radius: 8px;
      overflow: hidden;
    }}
    .lang-btn {{
      border: none;
      background: transparent;
      color: var(--muted);
      font-family: 'JetBrains Mono', monospace;
      font-size: 10.5px;
      font-weight: 600;
      padding: 6px 9px;
      cursor: pointer;
      transition: background 0.15s, color 0.15s;
    }}
    .lang-btn.is-active {{ background: rgba(255,255,255,0.15); color: #fff; }}
    .nav-cta {{
      border: 1px solid rgba(255,255,255,0.28);
      background: rgba(255,255,255,0.06);
      color: #fff;
      text-decoration: none;
      font-size: 12.5px;
      font-weight: 600;
      padding: 7px 14px;
      border-radius: 8px;
      transition: background 0.15s, color 0.15s;
    }}
    .nav-cta:hover {{ background: #fff; color: #050508; }}

    /* ── Gallery-Installation Centered Hero ─────────────────────────── */
    .hero {{
      padding: 56px 0 72px;
      border-bottom: 1px solid var(--line);
      text-align: center;
    }}
    .hero-meta {{
      font-family: 'JetBrains Mono', monospace;
      font-size: 11px;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: #6EE7B7;
      margin-bottom: 18px;
    }}
    .hero-h1 {{
      font-size: clamp(38px, 6.4vw, 88px);
      font-weight: 700;
      line-height: 0.97;
      letter-spacing: -0.04em;
      margin-bottom: 18px;
    }}
    .hero-h1 .serif {{
      font-size: 1.09em;
      background: linear-gradient(95deg, #E2D9FF 0%, #9E86FF 50%, #7DD3FC 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      background-clip: text;
      padding-right: 4px;
    }}
    .hero-sub {{
      font-size: 17px;
      color: var(--muted);
      max-width: 600px;
      margin: 0 auto 46px;
      line-height: 1.62;
    }}

    /* Symmetric 3-column Hero Gallery */
    .gallery-triptych {{
      display: grid;
      grid-template-columns: minmax(0, 1fr) auto minmax(0, 1fr);
      gap: 40px;
      align-items: center;
      max-width: 1020px;
      margin: 0 auto;
    }}
    .gallery-triptych > * {{ min-width: 0; }}

    .qr-monolith {{
      display: flex;
      flex-direction: column;
      align-items: center;
      text-decoration: none;
      color: var(--text);
      padding: 24px 20px 20px;
      border-radius: 24px;
      background: rgba(255, 255, 255, 0.032);
      border: 1px solid var(--line);
      backdrop-filter: blur(18px);
      -webkit-backdrop-filter: blur(18px);
      position: relative;
      transition: transform 0.24s ease, border-color 0.24s ease, box-shadow 0.24s ease;
    }}
    .qr-monolith:hover {{
      transform: translateY(-4px);
      border-color: rgba(167, 139, 250, 0.55);
      box-shadow: 0 24px 60px rgba(124, 92, 255, 0.2);
    }}
    .qr-monolith--android:hover {{
      border-color: rgba(56, 189, 248, 0.55);
      box-shadow: 0 24px 60px rgba(56, 189, 248, 0.18);
    }}
    .reticle-wrap {{ position: relative; padding: 12px; margin-bottom: 16px; }}
    .reticle-wrap::before, .reticle-wrap::after {{
      content: '';
      position: absolute;
      width: 16px;
      height: 16px;
      border-color: rgba(167, 139, 250, 0.72);
      border-style: solid;
      pointer-events: none;
    }}
    .qr-monolith--android .reticle-wrap::before,
    .qr-monolith--android .reticle-wrap::after {{ border-color: rgba(56, 189, 248, 0.72); }}
    .reticle-wrap::before {{ top: 0; left: 0; border-width: 2px 0 0 2px; border-radius: 4px 0 0 0; }}
    .reticle-wrap::after {{ bottom: 0; right: 0; border-width: 0 2px 2px 0; border-radius: 0 0 4px 0; }}
    .qr-square {{
      width: 138px;
      height: 138px;
      border-radius: 14px;
      background: #FFFFFF;
      padding: 6px;
      box-shadow: 0 12px 32px rgba(0,0,0,0.45);
    }}
    .qr-square svg {{ width: 100%; height: 100%; display: block; }}
    .qr-plat-row {{ display: inline-flex; align-items: center; gap: 7px; font-size: 16px; font-weight: 700; letter-spacing: -0.02em; }}
    .qr-plat-row svg {{ width: 16px; height: 16px; }}
    .qr-sub-line {{ font-size: 12.5px; color: var(--muted); margin-top: 2px; }}
    .qr-scan-tag {{
      margin-top: 12px;
      font-family: 'JetBrains Mono', monospace;
      font-size: 10px;
      letter-spacing: 0.1em;
      text-transform: uppercase;
      color: rgba(255,255,255,0.46);
    }}

    /* Mobile direct buttons */
    .mobile-ctas {{ display: none; flex-direction: column; gap: 11px; margin: 0 auto 36px; max-width: 340px; }}
    .m-btn {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 10px;
      padding: 15px 20px;
      border-radius: 14px;
      text-decoration: none;
      font-weight: 700;
      font-size: 15px;
    }}
    .m-btn svg {{ width: 19px; height: 19px; }}
    .m-btn--ios {{ background: #fff; color: #050508; }}
    .m-btn--android {{ background: rgba(255,255,255,0.07); color: #fff; border: 1px solid var(--line-hi); }}

    .phone {{
      width: 300px;
      border-radius: 48px;
      padding: 10px;
      background: linear-gradient(155deg, rgba(255,255,255,0.24), rgba(255,255,255,0.05) 45%, rgba(255,255,255,0.14));
      box-shadow: 0 40px 100px rgba(0,0,0,0.85), 0 0 80px rgba(124,92,255,0.20);
      margin: 0 auto;
    }}
    .phone-inner {{
      border-radius: 39px;
      overflow: hidden;
      background: #000;
      aspect-ratio: 9 / 19.45;
    }}
    .phone-inner img, .phone-inner video {{ width: 100%; height: 100%; object-fit: cover; display: block; }}

    /* ── 4 Core Principles Hairline Band ────────────────────────────── */
    .principles-band {{ border-bottom: 1px solid var(--line); }}
    .principles-row {{
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      border-left: 1px solid var(--line);
    }}
    .p-col {{
      padding: 36px 26px;
      border-right: 1px solid var(--line);
      background: rgba(255,255,255,0.012);
    }}
    .p-code {{
      font-family: 'JetBrains Mono', monospace;
      font-size: 10.5px;
      font-weight: 700;
      letter-spacing: 0.1em;
      color: var(--p-col, #A78BFA);
      margin-bottom: 14px;
    }}
    .p-col h3 {{
      font-size: 18.5px;
      font-weight: 700;
      line-height: 1.2;
      letter-spacing: -0.02em;
      margin-bottom: 10px;
    }}
    .p-col p {{ font-size: 13.8px; color: var(--muted); line-height: 1.6; }}

    /* ── Interactive Principle Walkthrough ──────────────────────────── */
    .timeline-section {{ padding: 96px 0; border-bottom: 1px solid var(--line); }}
    .sec-head {{
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      gap: 24px;
      flex-wrap: wrap;
      margin-bottom: 52px;
      padding-bottom: 24px;
      border-bottom: 1px solid var(--line);
    }}
    .sec-kicker {{
      font-family: 'JetBrains Mono', monospace;
      font-size: 11px;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      color: #38BDF8;
      margin-bottom: 10px;
    }}
    .sec-h2 {{
      font-size: clamp(28px, 4.2vw, 52px);
      font-weight: 700;
      letter-spacing: -0.035em;
      line-height: 1.05;
    }}

    .day-grid {{
      display: grid;
      grid-template-columns: minmax(0, 1.05fr) minmax(0, 0.95fr);
      gap: 52px;
      align-items: center;
    }}
    .day-grid > * {{ min-width: 0; }}
    .timeline-list {{
      border-left: 1px solid var(--line);
      padding-left: 24px;
      display: flex;
      flex-direction: column;
      gap: 6px;
    }}
    .t-step {{
      position: relative;
      text-align: left;
      width: 100%;
      border: 1px solid transparent;
      background: transparent;
      color: var(--text);
      padding: 15px 18px;
      border-radius: 18px;
      cursor: pointer;
      transition: all 0.2s ease;
    }}
    .t-step::before {{
      content: '';
      position: absolute;
      left: -29px;
      top: 23px;
      width: 9px;
      height: 9px;
      border-radius: 50%;
      background: #222230;
      border: 1.5px solid rgba(255,255,255,0.28);
      transition: all 0.2s ease;
    }}
    .t-step:hover {{ background: rgba(255,255,255,0.03); }}
    .t-step.is-active {{
      background: rgba(255,255,255,0.055);
      border-color: rgba(167, 139, 250, 0.42);
    }}
    .t-step.is-active::before {{
      background: #A78BFA;
      border-color: #fff;
      box-shadow: 0 0 14px #A78BFA;
    }}
    .t-time {{
      font-family: 'JetBrains Mono', monospace;
      font-size: 10.5px;
      color: #A78BFA;
      letter-spacing: 0.08em;
      margin-bottom: 5px;
    }}
    .t-title {{ font-size: 16.5px; font-weight: 700; letter-spacing: -0.02em; margin-bottom: 4px; }}
    .t-body {{ font-size: 13.8px; color: var(--muted); line-height: 1.52; }}

    .stage-box {{
      display: flex;
      justify-content: center;
      padding: 36px 20px;
      border-radius: 32px;
      border: 1px solid var(--line);
      background: radial-gradient(ellipse 75% 75% at 50% 50%, rgba(124,92,255,0.18), rgba(255,255,255,0.015) 72%);
    }}
    .stage-panel {{ display: none; width: 100%; height: 100%; }}
    .stage-panel.is-active {{ display: block; animation: rise 0.28s ease; }}
    @keyframes rise {{
      from {{ opacity: 0.25; transform: scale(0.985); }}
      to {{ opacity: 1; transform: scale(1); }}
    }}

    /* ── Architectural Security & Sovereignty Section ───────────────── */
    .spec-section {{
      padding: 92px 0;
      border-bottom: 1px solid var(--line);
      background: radial-gradient(ellipse 68% 55% at 50% 0%, rgba(52,211,153,0.11), transparent 72%);
    }}
    .spec-top {{
      display: grid;
      grid-template-columns: minmax(0, 1.05fr) minmax(0, 0.95fr);
      gap: 48px;
      align-items: center;
      margin-bottom: 52px;
    }}
    .spec-top > * {{ min-width: 0; }}
    .github-pill {{
      display: inline-flex;
      align-items: center;
      gap: 9px;
      margin-top: 22px;
      padding: 11px 18px;
      border-radius: 10px;
      border: 1px solid rgba(52,211,153,0.45);
      background: rgba(52,211,153,0.10);
      color: #A7F3D0;
      text-decoration: none;
      font-size: 13.5px;
      font-weight: 700;
      transition: background 0.16s, transform 0.16s;
    }}
    .github-pill:hover {{ background: rgba(52,211,153,0.2); transform: translateY(-1px); }}
    .github-pill svg {{ width: 17px; height: 17px; }}

    .ipad-glass {{
      border-radius: 20px;
      overflow: hidden;
      border: 1px solid rgba(255,255,255,0.15);
      box-shadow: 0 28px 70px rgba(0,0,0,0.72);
    }}
    .ipad-glass img {{ width: 100%; display: block; }}

    .hairline-grid {{
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      border-top: 1px solid var(--line);
      border-left: 1px solid var(--line);
    }}
    .h-cell {{
      padding: 28px 24px;
      border-right: 1px solid var(--line);
      border-bottom: 1px solid var(--line);
      background: rgba(255,255,255,0.015);
    }}
    .h-num {{
      font-family: 'JetBrains Mono', monospace;
      font-size: 11px;
      font-weight: 700;
      letter-spacing: 0.1em;
      color: #34D399;
      margin-bottom: 12px;
    }}
    .h-title {{ font-size: 16.5px; font-weight: 700; margin-bottom: 8px; letter-spacing: -0.02em; }}
    .h-body {{ font-size: 13.5px; color: var(--muted); line-height: 1.58; }}

    /* ── Closing Gallery CTA ────────────────────────────────────────── */
    .closing {{
      padding: 92px 0 96px;
      text-align: center;
      background: radial-gradient(ellipse 60% 70% at 50% 100%, rgba(124,92,255,0.20), transparent 72%);
    }}
    .closing h2 {{
      font-size: clamp(32px, 4.8vw, 60px);
      font-weight: 700;
      letter-spacing: -0.04em;
      line-height: 1.03;
      margin-bottom: 14px;
    }}
    .closing p {{ font-size: 16.5px; color: var(--muted); max-width: 520px; margin: 0 auto 40px; }}
    .closing-qr-row {{ display: flex; justify-content: center; gap: 24px; flex-wrap: wrap; }}
    .closing-qr-row .qr-monolith {{ width: 248px; }}

    footer {{ border-top: 1px solid var(--line); padding: 26px 0; }}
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
    @media (max-width: 980px) {{
      .gallery-triptych {{ grid-template-columns: 1fr; }}
      .gallery-triptych .qr-monolith {{ display: none; }}
      .principles-row, .hairline-grid {{ grid-template-columns: repeat(2, 1fr); }}
      .p-col {{ border-bottom: 1px solid var(--line); }}
      .day-grid, .spec-top {{ grid-template-columns: 1fr; }}
      .stage-box {{ order: -1; }}
      .closing-qr-row {{ display: none; }}
      .mobile-ctas {{ display: flex; width: 100%; }}
    }}
    @media (max-width: 780px) {{
      .nav-links {{ display: none; }}
      .nav-cta {{ padding: 6px 12px; font-size: 12px; }}
      .wrap {{ padding: 0 18px; }}
      .hero {{ padding: 36px 0 54px; }}
      .hero-sub {{ font-size: 15.5px; margin-bottom: 26px; }}
      .phone {{ width: 270px; }}
      .principles-row, .hairline-grid {{ grid-template-columns: 1fr; }}
      .timeline-section, .spec-section {{ padding: 64px 0; }}
    }}
  </style>
</head>
<body>
  <div class="horizon-glow" aria-hidden="true"></div>

  <nav class="nav">
    <div class="wrap nav-inner">
      <a class="brand" href="#">
        <span class="brand-mark">{BRAND_MARK_SVG}</span>
        <span>keklist</span>
      </a>
      <div class="nav-links">
        <a href="#timeline" data-i18n="nav_features">How it works</a>
        <a href="#security" data-i18n="nav_security">Security</a>
        <a href="{GITHUB_URL}" target="_blank" rel="noopener" data-i18n="nav_github">Open Source ↗</a>
      </div>
      <div class="nav-right">
        <div class="lang-box" role="group" aria-label="Language">
          <button class="lang-btn" data-lang="en" type="button">EN</button>
          <button class="lang-btn" data-lang="ru" type="button">RU</button>
        </div>
        <a class="nav-cta" href="#download" data-i18n="nav_download">Get keklist</a>
      </div>
    </div>
  </nav>

  <!-- Gallery Triptych Hero -->
  <header class="hero">
    <div class="wrap">
      <div class="hero-meta" data-i18n="hero_eyebrow">MINDFULNESS · OPEN-SOURCE · 100% OFFLINE</div>
      <h1 class="hero-h1">
        <span data-i18n="hero_title_1">A journal</span><br/>
        <span class="serif" data-i18n="hero_title_2">that feels.</span>
      </h1>
      <p class="hero-sub" data-i18n="hero_sub">
        Step back to see the breath of your life, name every emotion, and uncover its true cause. Open-source, offline without internet, and encrypted only on your device.
      </p>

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

      <div class="gallery-triptych">
        <a class="qr-monolith" href="{IOS_URL}" target="_blank" rel="noopener">
          <div class="reticle-wrap"><div class="qr-square">{qr_ios}</div></div>
          <div class="qr-plat-row">{APPLE_ICON_SVG}<span data-i18n="qr_ios_title">App Store</span></div>
          <div class="qr-sub-line" data-i18n="qr_ios_sub">iPhone &amp; iPad</div>
          <div class="qr-scan-tag" data-i18n="qr_click_hint">Scan or click to open</div>
        </a>

        <div class="phone">
          <div class="phone-inner">
            <img data-day-screen src="assets/screens/day_en.webp" alt="keklist living diary" fetchpriority="high" />
          </div>
        </div>

        <a class="qr-monolith qr-monolith--android" href="{ANDROID_URL}" target="_blank" rel="noopener">
          <div class="reticle-wrap"><div class="qr-square">{qr_android}</div></div>
          <div class="qr-plat-row">{PLAY_ICON_SVG}<span data-i18n="qr_android_title">Google Play</span></div>
          <div class="qr-sub-line" data-i18n="qr_android_sub">Android</div>
          <div class="qr-scan-tag" data-i18n="qr_click_hint">Scan or click to open</div>
        </a>
      </div>
    </div>
  </header>

  <!-- 4 Core Principles Architectural Band -->
  <section class="principles-band" aria-label="Core principles">
    <div class="wrap">
      <div class="principles-row">
        <article class="p-col" style="--p-col: #38BDF8;">
          <div class="p-code" data-i18n="p1_tag">01 / AWARENESS</div>
          <h3 data-i18n="p1_title">The breath of your life, from above</h3>
          <p data-i18n="p1_body">Meditation observes a single breath. keklist lets you step back and watch the wider rhythm of your days, weeks, and years unfold in one calm canvas.</p>
        </article>
        <article class="p-col" style="--p-col: #A78BFA;">
          <div class="p-code" data-i18n="p2_tag">02 / EMOTIONAL INTELLIGENCE</div>
          <h3 data-i18n="p2_title">Expand the boundaries of your mind</h3>
          <p data-i18n="p2_body">Unnamed feelings run on autopilot. Naming nuanced states — across 40+ emotions and your own custom tags — turns noise into clarity and inner freedom.</p>
        </article>
        <article class="p-col" style="--p-col: #FBBF24;">
          <div class="p-code" data-i18n="p3_tag">03 / SEARCH FOR TRUTH</div>
          <h3 data-i18n="p3_title">Find the real cause behind every emotion</h3>
          <p data-i18n="p3_body">Go beyond surface labels. Put thoughts, photos, voice intonation, and later reflections side by side to see what truly triggered what you felt.</p>
        </article>
        <article class="p-col" style="--p-col: #34D399;">
          <div class="p-code" data-i18n="p4_tag">04 / RADICAL SECURITY</div>
          <h3 data-i18n="p4_title">Your data. Your device. Your responsibility.</h3>
          <p data-i18n="p4_body">Honesty requires absolute safety. Open-source, offline without internet, encrypted on your device — zero servers, zero accounts, total ownership.</p>
        </article>
      </div>
    </div>
  </section>

  <!-- Interactive Principle Walkthrough -->
  <section id="timeline" class="timeline-section">
    <div class="wrap">
      <div class="sec-head">
        <div>
          <div class="sec-kicker" data-i18n="sec_how_kicker">HOW THE PRINCIPLES COME ALIVE</div>
          <h2 class="sec-h2" data-i18n="sec_how_h2">Every detail serves honesty with yourself.</h2>
        </div>
      </div>

      <div class="day-grid">
        <div class="timeline-list" role="tablist">
          <button class="t-step is-active" data-step="profile" role="tab" aria-selected="true" type="button">
            <div class="t-time" data-i18n="ch_rhythm_tag">01 / AWARENESS · LONG-ARC RHYTHM</div>
            <div class="t-title" data-i18n="ch_rhythm_title">Step back and see the waves of your life.</div>
            <div class="t-body" data-i18n="ch_rhythm_body">Weeks, months, and years in calm visual cards. Spot your brightest periods, notice recurring cycles, and watch yourself evolve — like a macro-level meditation.</div>
          </button>

          <button class="t-step" data-step="gallery" role="tab" aria-selected="false" type="button">
            <div class="t-time" data-i18n="ch_awareness_tag">01 / AWARENESS · LIVING CANVAS</div>
            <div class="t-title" data-i18n="ch_awareness_title">Watch every day breathe in full context.</div>
            <div class="t-body" data-i18n="ch_awareness_body">Your camera roll photos and videos gently gather beside your thoughts automatically — turning fragmented moments into a living panorama you can zoom with a pinch.</div>
          </button>

          <button class="t-step" data-step="emotions" role="tab" aria-selected="false" type="button">
            <div class="t-time" data-i18n="ch_eq_tag">02 / EMOTIONAL INTELLIGENCE</div>
            <div class="t-title" data-i18n="ch_eq_title">Precision of feeling expands the mind.</div>
            <div class="t-body" data-i18n="ch_eq_body">Choose from 40+ distinct emotional shades — calm, inspired, proud, nostalgic, anxious — or invent your own tags with any emoji. The finer your vocabulary, the clearer your thinking.</div>
          </button>

          <button class="t-step" data-step="circles" role="tab" aria-selected="false" type="button">
            <div class="t-time" data-i18n="ch_voice_tag">02 / EMOTIONAL INTELLIGENCE · RAW SIGNAL</div>
            <div class="t-title" data-i18n="ch_voice_title">Say it aloud. Film a circle.</div>
            <div class="t-body" data-i18n="ch_voice_body">Typing filters and edits what you really feel. Hold to record unfiltered voice intonation or a quick video circle — capturing honest truth before your mind rationalizes it.</div>
          </button>

          <button class="t-step" data-step="calendar" role="tab" aria-selected="false" type="button">
            <div class="t-time" data-i18n="ch_truth_tag">03 / SEARCH FOR TRUTH · ROOT CAUSES</div>
            <div class="t-title" data-i18n="ch_truth_title">Return to any day — and ask why it really happened.</div>
            <div class="t-body" data-i18n="ch_truth_body">Scroll across years, search by emotion or keyword, and attach threaded reflections weeks later. Perspective turns raw emotion into genuine insight about your true triggers.</div>
          </button>

          <button class="t-step" data-step="web" role="tab" aria-selected="false" type="button">
            <div class="t-time" data-i18n="ch_desktop_tag">03 / DEEP REFLECTION · PHONE AS SERVER</div>
            <div class="t-title" data-i18n="ch_desktop_title">Think deeply on a full keyboard. Your phone stays the server.</div>
            <div class="t-body" data-i18n="ch_desktop_body">Turn on local Wi-Fi access and open keklist full-screen in your laptop browser — or write on iPad. Deep long-form inquiry with zero cloud servers in between.</div>
          </button>
        </div>

        <div class="stage-box">
          <div class="phone">
            <div class="phone-inner">
              <div class="stage-panel is-active" data-panel="profile">
                <video autoplay muted loop playsinline poster="assets/screens/insights.webp">
                  <source src="assets/videos/profile.mp4" type="video/mp4" />
                </video>
              </div>
              <div class="stage-panel" data-panel="gallery">
                <video muted loop playsinline preload="metadata" poster="assets/screens/gallery.webp">
                  <source src="assets/videos/gallery.mp4" type="video/mp4" />
                </video>
              </div>
              <div class="stage-panel" data-panel="emotions">
                <img src="assets/screens/emotions.webp" alt="Emotion vocabulary" loading="lazy" />
              </div>
              <div class="stage-panel" data-panel="circles">
                <video muted loop playsinline preload="metadata" poster="assets/screens/voice.webp">
                  <source src="assets/videos/circles.mp4" type="video/mp4" />
                </video>
              </div>
              <div class="stage-panel" data-panel="calendar">
                <img src="assets/screens/calendar.webp" alt="Calendar &amp; reflections" loading="lazy" />
              </div>
              <div class="stage-panel" data-panel="web">
                <video muted loop playsinline preload="metadata">
                  <source src="assets/videos/web.mp4" type="video/mp4" />
                </video>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- 04 Radical Security Architectural Spec Sheet -->
  <section id="security" class="spec-section">
    <div class="wrap">
      <div class="spec-top">
        <div>
          <div class="sec-kicker" style="color: #34D399;" data-i18n="sec_vault_kicker">04 / RADICAL SECURITY &amp; OWNERSHIP</div>
          <h2 class="sec-h2" style="margin-bottom: 16px;" data-i18n="sec_vault_title">Only absolute safety lets you be completely honest.</h2>
          <p class="hero-sub" style="margin: 0; text-align: left;" data-i18n="sec_vault_body">
            You cannot search for inner truth if a corporation sits between you and your diary. keklist is engineered so nobody — not even its creator — can ever read a single word.
          </p>
          <a class="github-pill" href="{GITHUB_URL}" target="_blank" rel="noopener">
            {GITHUB_ICON_SVG}
            <span data-i18n="sec_github_btn">Inspect source on GitHub ↗</span>
          </a>
        </div>
        <div class="ipad-glass">
          <img src="assets/screens/ipad_en.webp" alt="keklist on iPad and desktop browser" loading="lazy" />
        </div>
      </div>

      <div class="hairline-grid">
        <div class="h-cell">
          <div class="h-num">01 / OPEN-SOURCE</div>
          <div class="h-title" data-i18n="sec_p1_title">Open-Source Code</div>
          <div class="h-body" data-i18n="sec_p1_body">The source code is public on GitHub. Don’t take promises on faith — verify yourself that nothing ever leaves your device.</div>
        </div>
        <div class="h-cell">
          <div class="h-num">02 / 100% OFFLINE</div>
          <div class="h-title" data-i18n="sec_p2_title">100% Offline · No Internet</div>
          <div class="h-body" data-i18n="sec_p2_body">Works completely autonomously even in airplane mode. No accounts, no cloud sync, no hidden telemetry on your thoughts.</div>
        </div>
        <div class="h-cell">
          <div class="h-num">03 / ENCRYPTED</div>
          <div class="h-title" data-i18n="sec_p3_title">Encrypted on Your Device</div>
          <div class="h-body" data-i18n="sec_p3_body">Your memories live locally in protected on-device storage — sealed behind your phone’s own hardware security.</div>
        </div>
        <div class="h-cell">
          <div class="h-num">04 / OWNERSHIP</div>
          <div class="h-title" data-i18n="sec_p4_title">Your Data, Your Responsibility</div>
          <div class="h-body" data-i18n="sec_p4_body">True sovereignty means full control. Export or import your entire archive anytime — you decide where backups live.</div>
        </div>
      </div>
    </div>
  </section>

  <!-- Closing Gallery CTA -->
  <section id="download" class="closing">
    <div class="wrap">
      <div class="hero-meta" data-i18n="cta_eyebrow">FREE · OPEN-SOURCE · ZERO ACCOUNTS</div>
      <h2 data-i18n="cta_title">Step back. Breathe. Know yourself.</h2>
      <p data-i18n="cta_sub">Point your phone camera at a code to install keklist — private, encrypted, and yours from the very first tap.</p>

      <div class="closing-qr-row">
        <a class="qr-monolith" href="{IOS_URL}" target="_blank" rel="noopener">
          <div class="reticle-wrap"><div class="qr-square">{qr_ios}</div></div>
          <div class="qr-plat-row">{APPLE_ICON_SVG}<span data-i18n="qr_ios_title">App Store</span></div>
          <div class="qr-sub-line" data-i18n="qr_ios_sub">iPhone &amp; iPad</div>
          <div class="qr-scan-tag" data-i18n="qr_click_hint">Scan or click to open</div>
        </a>
        <a class="qr-monolith qr-monolith--android" href="{ANDROID_URL}" target="_blank" rel="noopener">
          <div class="reticle-wrap"><div class="qr-square">{qr_android}</div></div>
          <div class="qr-plat-row">{PLAY_ICON_SVG}<span data-i18n="qr_android_title">Google Play</span></div>
          <div class="qr-sub-line" data-i18n="qr_android_sub">Android</div>
          <div class="qr-scan-tag" data-i18n="qr_click_hint">Scan or click to open</div>
        </a>
      </div>

      <div class="mobile-ctas" style="margin-bottom: 0;">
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

      // Interactive principle timeline
      const steps = document.querySelectorAll('.t-step');
      const panels = document.querySelectorAll('.stage-panel');
      steps.forEach(step => {{
        step.addEventListener('click', () => {{
          const key = step.dataset.step;
          steps.forEach(s => {{
            const on = s === step;
            s.classList.toggle('is-active', on);
            s.setAttribute('aria-selected', on ? 'true' : 'false');
          }});
          panels.forEach(p => {{
            const on = p.dataset.panel === key;
            p.classList.toggle('is-active', on);
            const v = p.querySelector('video');
            if (v) {{
              if (on) v.play().catch(() => {{}});
              else v.pause();
            }}
          }});
        }});
      }});
    }})();
  </script>
</body>
</html>
"""


def main() -> None:
    out = ROOT / "index.html"
    out.write_text(build_html(), encoding="utf-8")
    print(f"✓ Built production {out} ({out.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
