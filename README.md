# 🐜 KarıncaTube

Türkçe retro TV: Yeşilçam klasikleri, TRT arşivi, belgesel, bilim & eğitim, çok eski filmler, canlı TRT kanalları ve radyolar – hepsi eski bir televizyonda kanal kanal.
**Ücretsiz. Algoritma yok. Sadece hep akan kanallar.**

KarıncaTube, [Danish AntTube](https://github.com/FenerHotspur/anttube)'un Türkiye sürümüdür; iki uygulama birbirinden ayrıdır ve aynı TV'de yan yana kurulabilir.

## İzle
- **Web / iPad / bilgisayar:** https://fenerhotspur.github.io/karincatube/
- **Android TV (yeni, v2.1.0):** [download/KarincaTube-v2.1.0.apk](download/KarincaTube-v2.1.0.apk) – TV'de Türkçe arama, bağlantı testi, daha hızlı menü. [Tüm APK dosyaları](https://github.com/FenerHotspur/karincatube/tree/main/download)
- **Android TV (önceki, v2.0.0):** [download/KarincaTube-v2.0.0.apk](download/KarincaTube-v2.0.0.apk)
- **Android TV (eski):** [download/KarincaTube-Android.zip](download/KarincaTube-Android.zip) içindeki APK'yı kur.

## Kanallar
| Grup | İçerik |
|---|---|
| Türk YouTube | Yeşilçam Klasikleri · TRT Arşiv & Nostalji · Belgesel · Bilim & Eğitim · Güldür & Skeç · Türk Müziği · Çocuk |
| Canlı TV | TRT 1 · TRT 2 · TRT Belgesel · TRT Çocuk · TRT Müzik · TRT Haber · TRT World · İstanbul Canlı (kameralar) |
| KarıncaTube | Karışık · KarıncaTube 1 (günlük yayın akışı) · Global Journeys · BA. Dågæn · Zaman Makinesi · Hava Durumu · Cuma Sineması |
| Retro Arşiv | Film Kulübü · Sessiz Sinema · Kara Film · Korku Gecesi · Bilimkurgu · Kovboy · Klasik TV · eski çizgi filmler (archive.org, telifsiz) |
| Ücretsiz film & TV | Resmi YouTube kanallarından ücretsiz filmler, diziler, belgeseller |
| Kültür & Gündem (yeni) | Haber & Gündem · Ekonomi & Dünya · Felsefe & Düşünce · Teknoloji · Kültür, Sanat & Sinema · Röportaj & Söyleşi · Gezi & Gastronomi · Spor · canlı TRT Türk — tüm liste: [KAYNAKLAR.md](KAYNAKLAR.md) |
| Radyo | TRT FM · Radyo 1 · TRT Nağme · TRT Türkü · Radyo 3 |

İçerik seküler, eğitici ve retro ağırlıklıdır. Videolar resmi kanallardan ve archive.org'daki telifsiz arşivlerden gelir; KarıncaTube hiçbir videoyu barındırmaz.

## Özellikler
**Arama** (kanal ve program, Türkçe harf uyumlu), bağlantı testi, teletekst (oyunlar dahil), TV rehberi, Zaman Makinesi, VHS rafı, TV kabinleri, menü temaları, ekran koruyucu, rozetler, hatırlatıcılar, 4 ekran, telefon kumandası, IPTV listeleri, Plex.

## Otomatik güncelleme
`tools/update.py` her gece GitHub Actions ile YouTube kanallarının en yeni videolarını çeker (`yt-sources.json` → `bake-web.json`). Uygulamanın kendisi APK içindedir; uzaktan kod yüklenmez.

## Kanal önerisi
Eksik bir kanal mı var? [Bir öneri yaz](https://github.com/FenerHotspur/karincatube/issues/new).

---
SefBlood tarafından yapıldı · Danimarka 🇩🇰 / Türkiye 🇹🇷
