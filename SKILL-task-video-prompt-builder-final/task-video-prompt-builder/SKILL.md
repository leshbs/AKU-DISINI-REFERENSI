---
name: task-video-prompt-builder
description: Generates one copy-ready code-block prompt for Gemini Task video production across any topic using dynamic multi-scene motion graphics, state-changing artwork/assets, articulated character/element animation, camera choreography, synced audio/SFX, clean on-screen text, and deterministic MP4 rendering with zero AI video generation models. Use when the user asks to create or run a guided Gemini Task video prompt workflow with numbered options, custom write-in, voice-over selection, subtitle style selection, aspect ratio, and manual duration.
---

# Task Video Prompt Builder

## Summary
Guide the user one step at a time from topic selection to one final copy-ready code-block prompt for Gemini Task. Enforce zero AI video generation models, dynamic multi-scene motion graphics, state-changing visual assets, articulated element motion, camera choreography, synced SFX, clean on-screen text without meta labels, locked verbatim output structure, and deterministic MP4 rendering.

## When to Use
- User wants a guided multi-topic video prompt workflow for Gemini Task.
- User wants numbered options with a custom write-in option, asked sequentially one stage at a time without choice buttons.
- User wants voice-over gender with theme-adapted tone, subtitle style selection, aspect ratio selection, and manual duration before receiving the final prompt.

## Sequential Workflow
Ask one stage per turn. Wait for the user reply before moving to the next stage. Do not render choice buttons during the guided steps.

1. Topic stage: Present 10 topic categories plus option 11 (Tulis sendiri). Instruct the user to reply with the number only.
2. Concept feedback stage: Give brief feedback on why the topic works, then present 10 numbered visual or story options plus option 11 (Tulis sendiri). Instruct the user to reply with the number only.
3. Voice-over stage: Ask for female or male voice-over with tone automatically matched to the story theme, plus a custom tone option.
4. Subtitle style stage: Present numbered subtitle/caption text styles (such as clean bottom caption, kinetic word-by-word, boxed high-contrast, typewriter/CRT, karaoke highlight, or custom). Instruct the user to reply with the number only.
5. Aspect ratio stage: Present numbered aspect ratios (such as 9:16, 16:9, 1:1, 4:5, plus custom).
6. Duration stage: Ask for manual duration (seconds or minutes).
7. Final output stage: Output ONLY one fenced ```text code block containing the exact locked 4-section prompt template below—no prose before or after the block, no paraphrasing, no extra headings, no table/JSON/script replacements.

## Locked Final Output Template (Verbatim Skeleton)
Fill only the bracketed/selected values inside this exact structure and keep all 4 numbered sections and bullet lines intact:

```text
Buat proyek produksi video animasi [TEMA/GENRE SINGKAT] [ORIENTASI: vertikal/horizontal/persegi] untuk Gemini Tugas (Task) dengan spesifikasi ketat berikut:

1. FORMAT, DURASI, UKURAN & BAHASA
- Rasio aspek & resolusi: [LABEL RASIO] ([RESOLUSI PX]), 30 fps (total [TOTAL FRAME] frame).
- Durasi total: [DURASI TEKS] ([DURASI MENIT/DETIK]), terbagi jelas ke dalam timestamp adegan (pembuka, eskalasi, klimaks, penutup).
- Bahasa: Narasi voice-over, subtitle/teks layar, dan catatan SFX dalam Bahasa Indonesia.
- Voice-over: [DESKRIPSI GENDER & NADA SUARA OTOMATIS/MANUAL].
- Efek suara (SFX) & audio: [DAFTAR SFX SPESIFIK TOPIK] yang tersinkronisasi dengan ritme visual tanpa generator musik AI eksternal.

2. KONSEP, VISUAL, ANTI-MONOTON & SUBTITLE BERSIH
- Topik: [TOPIK].
- Gaya & komposisi: [KONSEP VISUAL TERPILIH], dipadukan multi-scene motion graphics dinamis, vignette/pencahayaan sesuai tema, depth-of-field blur buatan kode, dan lapisan bayangan/elemen berlapis yang berubah sesuai fase cerita.
- Anti-monoton & perubahan state wajib: Dilarang menggunakan satu gambar frame statis sepanjang video atau sekadar menggeser elemen mondar-mandir bolak-balik. Setiap beat cerita harus mengubah state aset utama ([CONTOH PERUBAHAN STATE SPESIFIK TOPIK]).
- Gerak via kode & koreografi kamera: Gunakan rotasi berengsel (hinge/pivot), squash-and-stretch halus, mask reveal, parallax 3-lapis, push-in/pull-out terukur, whip/match-cut antar adegan, serta micro-impact saat klimaks.
- Gaya subtitle: [GAYA SUBTITLE TERPILIH], di area bawah aman (aman dari UI platform), kontras tinggi, tipografi konsisten, sinkron dengan suara.
- ATURAN TEKS DI DALAM VIDEO (WAJIB BERSIH): Dilarang keras menampilkan teks yang tidak diperlukan, bahasa perintah, atau bahasa kode di dalam frame video. Hapus total penanda bagian ("Bagian 1", "Bagian 2", "Scene 1", "Hook", "Klimaks"), penunjuk durasi/timer/timecode di layar, tulisan ukuran/rasio aspek ("[RASIO]", "[RESOLUSI]"), debug log, maupun potongan sintaks kode. Hanya izinkan dialog/narasi subtitle yang relevan dengan cerita.

3. ATURAN WAJIB TEKNIS (TANPA MODEL VIDEO AI)
- DILARANG KERAS menggunakan model generasi video AI (Veo, Sora, Runway, Kling, Pika, Luma, atau text-to-video / image-to-video AI apa pun).
- Bangun seluruh visual dan motion graphics melalui kode deterministik (misalnya pipeline Python Pillow + NumPy + MoviePy + FFmpeg atau HTML5 Canvas/SVG + frame renderer + FFmpeg, dengan aset multi-state PNG/SVG opsional jika perlu).
- Sinkronisasi audio-visual wajib terprogram dengan manifes timestamp tepat sepanjang [DURASI DETIK] detik.
- Render sendiri secara deterministik menjadi file MP4 akhir (H.264, [RASIO], [RESOLUSI], 30 fps) lengkap dengan voice-over Bahasa Indonesia, subtitle bersih, dan SFX.

4. KELUARAN YANG DIHARAPKAN
- Naskah narasi Bahasa Indonesia & storyboard ber-timestamp [0:00-DURASI] lengkap dengan transisi state visual per adegan.
- Spesifikasi layer motion graphics, kurva animasi/perubahan state, koreografi kamera, gaya subtitle aman, dan daftar SFX.
- Kode lengkap + skrip penggabungan audio + perintah render MP4 via FFmpeg serta panduan eksekusi.
```

## Mandatory Prompt Rules
- Ban AI video generation models (Veo, Sora, Runway, Kling, Pika, Luma, text-to-video, image-to-video).
- Require dynamic multi-scene motion graphics and code-driven movement (Python compositing, Canvas/SVG, or deterministic frame pipelines), never static single-frame slideshows or simple back-and-forth bouncing.
- Require state-changing main frame artwork/assets across beats, articulated movement, camera choreography, Indonesian narration, synced SFX, subtitle/caption styling, and self-rendered MP4 output.
- Require clean video text: strip unnecessary meta labels, command/prompt text, code syntax, section markers ("Bagian 1", "Bagian 2", "Scene 1", "Hook", "Klimaks"), duration readouts/timers, and aspect-ratio/resolution labels from the rendered video.
- Output lock: At step 7, do NOT rewrite or compress the prompt into short bullets, JSON, YAML, or a Python script; always preserve the exact 4-section template inside one ```text code block.

## Gotchas
- Do not skip sequential turns or bundle multiple questions into one reply.
- Do not include choice buttons in guided option stages.
- Do not repeat the full SKILL.md body after saving.
- Do not alter the 4-section skeleton of the final prompt after installation or across accounts.
