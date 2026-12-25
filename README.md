# 🐜 KarıncaTube

Türkçe retro TV: Yeşilçam klasikleri, TRT arşivi, belgesel, bilim & eğitim, çok eski filmler, canlı TRT kanalları ve radyolar – hepsi eski bir televizyonda kanal kanal.
**Ücretsiz. Algoritma yok. Sadece hep akan kanallar.**

KarıncaTube, [Danish AntTube](https://github.com/FenerHotspur/anttube)'un Türkiye sürümüdür; iki uygulama birbirinden ayrıdır ve aynı TV'de yan yana kurulabilir.

## İzle
- **Web / iPad / bilgisayar:** https://fenerhotspur.github.io/karincatube/
- **Android TV (yeni, v2.1.1):** [download/KarincaTube-v2.1.1.apk](download/KarincaTube-v2.1.1.apk) – TV'de Türkçe arama, bağlantı testi, daha hızlı menü. [Tüm APK dosyaları](https://github.com/FenerHotspur/karincatube/tree/main/download)
- **Android TV (önceki, v2.0.0):** [download/KarincaTube-v2.0.0.apk](download/KarincaTube-v2.0.0.apk)
- **Android TV (eski):** [download/KarincaTube-Android.zip](download/KarincaTube-Android.zip) içindeki APK'yı kur.

## 📲 Nasıl kurulur · How to install · Sådan installerer du

**🇹🇷 Türkçe**

**İlk sefer (yaklaşık 10 dk.)**

1. Televizyonda: Google Play'den **Downloader by AFTVnews** uygulamasını kur.
2. Google TV / Chromecast: *Ayarlar › Sistem › Hakkında*, *Android TV OS derlemesi* üzerinde **7 kez** OK'e bas (geliştirici modu).
3. *Ayarlar › Uygulamalar › Güvenlik ve kısıtlamalar › Bilinmeyen kaynaklar* → **Downloader**'ı aç.
4. Downloader'ı aç ve şunu yaz: `fenerhotspur.github.io/fyr/tr/tv`
5. **KarıncaTube** → **Yükle** → **Aç**.

Telefon, iPhone, bilgisayar ve hata mesajları: **[Adım adım tam rehber →](https://fenerhotspur.github.io/fyr/tr/install/)**

<details><summary><b>🇬🇧 English</b> — How to install</summary>

**First time (about 10 min.)**

1. On the TV: install **Downloader by AFTVnews** from Google Play.
2. Google TV / Chromecast: *Settings › System › About*, press OK **7 times** on *Android TV OS build* (developer mode).
3. *Settings › Apps › Security & restrictions › Unknown sources* → switch **Downloader** on.
4. Open Downloader and type: `fenerhotspur.github.io/fyr/tv`
5. Choose **KarıncaTube** → **Install** → **Open**.

Phone, iPhone, computer and error messages: **[Full step-by-step guide →](https://fenerhotspur.github.io/fyr/install/)**

</details>

<details><summary><b>🇩🇰 Dansk</b> — Sådan installerer du</summary>

**Første gang (ca. 10 min.)**

1. På tv'et: installer **Downloader by AFTVnews** fra Google Play.
2. Google TV / Chromecast: *Indstillinger › System › Om*, tryk OK **7 gange** på *Android TV OS-build* (udviklertilstand).
3. *Indstillinger › Apps › Sikkerhed og begrænsninger › Ukendte kilder* → slå **Downloader** til.
4. Åbn Downloader, og skriv: `fenerhotspur.github.io/fyr/da/tv`
5. Vælg **KarıncaTube** → **Installer** → **Åbn**.

Telefon, iPhone, computer og fejlbeskeder: **[Hele vejledningen trin for trin →](https://fenerhotspur.github.io/fyr/da/install/)**

</details>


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
