# KarıncaTube · Türkçe Video Kaynakları Kataloğu

Kimlik: modern, seküler, kültürel, entelektüel. Siyasi görüşe göre eleme yapılmadı; clickbait ve güvenilmez kaynaklar alınmadı.
Hepsi **ücretsiz** ve resmi kaynaklardır; KarıncaTube hiçbir videoyu barındırmaz, telif sahibinin kendi yayınını oynatır.

**Durum:** ✅ uygulamaya eklendi · 📋 katalogda (ileride eklenebilir)
**Android / Android TV:** YouTube kaynakları uygulamanın mevcut YouTube oynatıcısıyla, HLS kaynakları dahili hls.js oynatıcısıyla çalışır (telefon, tablet, TV, web).

**Entegrasyon yöntemleri**
- **YT-kanal:** `yt-sources.json` → gece robotu (`tools/update.py`) son videoları `bake-web.json`'a yazar; TV uygulaması ayrıca kendisi günceller.
- **YouTube RSS:** `https://www.youtube.com/feeds/videos.xml?channel_id=KANAL_ID` (API anahtarı gerekmez).
- **HLS:** doğrudan `.m3u8` canlı yayın.
- **archive.org API:** `https://archive.org/advancedsearch.php?q=...&output=json` (telifsiz arşiv).

## Haber ve gündem
| Kaynak | Bağlantı | RSS / API | Yöntem | Durum |
|---|---|---|---|---|
| BBC News Türkçe | youtube.com/@bbcnewsturkce | feeds.bbci.co.uk/turkce/rss.xml | YT-kanal | ✅ |
| DW Türkçe | youtube.com/@dwturkce | rss.dw.com/rdf/rss-tur-all | YT-kanal | ✅ |
| Euronews Türkçe | youtube.com/@euronewstr | tr.euronews.com/rss | YT-kanal | ✅ |
| VOA Türkçe | youtube.com/@VOATurkce | YouTube RSS | YT-kanal | ✅ |
| Medyascope | youtube.com/channel/UCfeZdjH_RKcQgJCebxUpBSw | medyascope.tv/feed | YT-kanal | ✅ |
| Independent Türkçe | indyturk.com | site RSS | Kanal adresi doğrulanamadı | 📋 |
| NTV | youtube.com/@ntv | YouTube RSS | YT-kanal | ✅ |
| Habertürk | youtube.com/@haberturktv | YouTube RSS | YT-kanal | ✅ |
| Sözcü TV | youtube.com/@SozcuTelevizyonu | YouTube RSS | YT-kanal | ✅ |
| Halk TV | youtube.com/channel/UCf_ResXZzE-o18zACUEmyvQ (Türkiye'de erişim engeli olabilir) | YouTube RSS | YT-kanal | ✅ |
| TRT Haber | youtube.com/@trthaber + canlı HLS | YouTube RSS | YT-kanal + HLS | ✅ |

## Ekonomi ve dünya
| Bloomberg HT | youtube.com/@bloomberght | YouTube RSS | YT-kanal | ✅ |
|---|---|---|---|---|
| +90 (BBC/DW/VOA/France 24 ortak) | – | – | Kanal aktif değil / doğrulanamadı | 📋 |
| Ekotürk | youtube.com/@ekoturktv | YouTube RSS | YT-kanal | ✅ |
| Ekonomim | youtube.com/@ekonomim | YouTube RSS | YT-kanal | ✅ |
| TRT World (İngilizce) | canlı HLS | – | HLS | ✅ (zaten vardı) |

## Belgesel ve tarih
| TRT Belgesel | youtube.com/@trtbelgesel + canlı HLS | YouTube RSS | YT-kanal + HLS | ✅ (zaten vardı) |
|---|---|---|---|---|
| TRT 2 | youtube.com/@trt2 + canlı HLS | YouTube RSS | YT-kanal + HLS | ✅ (zaten vardı) |
| Ruhi Çenet | youtube.com/@ruhicenetdocs | YouTube RSS | YT-kanal | ✅ (zaten vardı) |
| Harp Tarihi | youtube.com/@harptarihi | YouTube RSS | YT-kanal | ✅ (zaten vardı) |
| Emrah Safa Gürkan (tarihçi) | – | – | Resmi kanal adresi doğrulanamadı | 📋 |
| TRT Arşiv (web) | trtarsiv.com | – | Resmi site (gömme yok) | 📋 |

## Bilim ve teknoloji
| Evrim Ağacı | youtube.com/@evrimagaci | evrimagaci.org | YT-kanal | ✅ (zaten vardı) |
|---|---|---|---|---|
| Barış Özcan | youtube.com/@BarisOzcan | YouTube RSS | YT-kanal | ✅ (zaten vardı) |
| Hypatia Bilim | – | – | Kanal adresi doğrulanamadı | 📋 |
| Gelecek Bilimde | youtube.com/@gelecekbilimde | YouTube RSS | YT-kanal | ✅ |
| TÜBİTAK Bilim Genç | bilimgenc.tubitak.gov.tr | – | Kanal adresi doğrulanamadı | 📋 |
| Webtekno | youtube.com/@webtekno | webtekno.com/rss.xml | YT-kanal | ✅ |
| ShiftDelete.Net | youtube.com/@shiftdelete | YouTube RSS | Uzun video az (çoğu kısa) | 📋 |
| Ayhan Tarakcı | youtube.com/@ayhantarakci | YouTube RSS | YT-kanal | ✅ |
| Teknoseyir | youtube.com/@teknoseyir | YouTube RSS | YT-kanal | ✅ |

## Felsefe ve düşünce
| Bilim Akademisi | youtube.com/@bilimakademisi | YouTube RSS | YT-kanal | ✅ |
|---|---|---|---|---|
| Avangart TV (Yalın Alpay) | youtube.com/@avangarttv | YouTube RSS | YT-kanal | ✅ |
| Pelin Dilara Çolak | youtube.com/@PelinDilaraColak | YouTube RSS | YT-kanal | ✅ |
| Boğaziçi Üniversitesi | youtube.com/@BogaziciUniversitesi | YouTube RSS | YT-kanal | ✅ |
| Sabancı Üniversitesi | sabanciuniv.edu | – | Kanal adresi doğrulanamadı | 📋 |

## Kültür, sanat ve sinema
| İKSV | youtube.com/@iksv | YouTube RSS | Uzun video az (çoğu fragman) | 📋 |
|---|---|---|---|---|
| SALT | youtube.com/@saltonline | YouTube RSS | YT-kanal | ✅ |
| Pera Müzesi | youtube.com/@peramuzesi | YouTube RSS | YT-kanal | ✅ |
| İstanbul Modern | youtube.com/@istanbulmodern | YouTube RSS | YT-kanal | ✅ |
| Arter | youtube.com/@arteristanbul | YouTube RSS | YT-kanal | ✅ |
| Kutsal Motor (sinema) | youtube.com/@kutsalmotor | YouTube RSS | YT-kanal | ✅ |
| Yeşilçam klasikleri (Arzu, Erler, Gülşah…) | mevcut kanallar | YouTube RSS | YT-kanal | ✅ (zaten vardı) |

## Röportaj ve eğitim
| Babala TV | youtube.com/@BabalaTV | YouTube RSS | YT-kanal | ✅ |
|---|---|---|---|---|
| Cüneyt Özdemir | youtube.com/@cuneytozdemir | YouTube RSS | YT-kanal | ✅ |
| TEDxIstanbul | – | – | Uzun video bulunamadı | 📋 |
| Khan Academy Türkçe | youtube.com/@KhanAcademyTurkce | YouTube RSS | YT-kanal | ✅ (zaten vardı) |

## Gezi, gastronomi ve müzik
| Refika'nın Mutfağı | youtube.com/@refikaninmutfagi | YouTube RSS | YT-kanal | ✅ |
|---|---|---|---|---|
| Vedat Milor | – | – | Kanal adresi doğrulanamadı | 📋 |
| Rotasız Seyyah | youtube.com/@RotasizSeyyah | YouTube RSS | YT-kanal | ✅ |
| Yırtık Pantolon | youtube.com/@yirtikpantolon | YouTube RSS | YT-kanal | ✅ |
| Bir Hayalin Peşinde | – | – | Kanal adresi doğrulanamadı | 📋 |
| Akustikhane | youtube.com/@akustikhane | YouTube RSS | YT-kanal | ✅ |
| Kalan Müzik / TRT Müzik / Barış Manço | mevcut kanallar | YouTube RSS | YT-kanal | ✅ (zaten vardı) |
| TRT Radyo 3 · Nağme · Türkü | radio-*.live.trt.com.tr | – | HLS | ✅ (zaten vardı) |
| Açık Radyo | acikradyo.com.tr | site | Canlı ses (link) | 📋 |

## Mizah, spor ve retro arşiv
| Fenerbahçe (resmi) | youtube.com/@Fenerbahce | YouTube RSS | YT-kanal | ✅ |
|---|---|---|---|---|
| TRT Spor | youtube.com/@trtspor | YouTube RSS | YT-kanal | ✅ |
| beIN SPORTS Türkiye | youtube.com/@beINSPORTSTurkiye | YouTube RSS | YT-kanal | ✅ |
| TFF | youtube.com/@TFF | YouTube RSS | YT-kanal | ✅ |
| BKM · Güldür Güldür · Çok Güzel Hareketler | mevcut kanallar | YouTube RSS | YT-kanal | ✅ (zaten vardı) |
| TRT Arşiv · TRT Nostalji | youtube.com/@trtarsiv | YouTube RSS | YT-kanal | ✅ (zaten vardı) |
| archive.org telifsiz filmler | archive.org | advancedsearch API | archive.org API | ✅ (zaten vardı) |

## Canlı yayınlar
| TRT 1 · TRT 2 · TRT Belgesel · TRT Haber · TRT Müzik · TRT Çocuk · TRT World | tv-*.medya.trt.com.tr | – | HLS | ✅ (zaten vardı) |
|---|---|---|---|---|
| TRT Türk | tv-trtturk.medya.trt.com.tr/master.m3u8 | – | HLS | ✅ yeni |
| TRT Spor | – | – | Resmi HLS adresi doğrulanamadı | 📋 |
| TRT İzle | trtizle.com | – | Resmi uygulama, gömme yok | 📋 |

---
Yeni kanal grupları: **Haber & Gündem · Ekonomi & Dünya · Felsefe & Düşünce · Teknoloji · Kültür, Sanat & Sinema · Röportaj & Söyleşi · Gezi & Gastronomi · Spor** (Türk YouTube grubunda).
**Doğrulama (13 Ara 2026):** tüm ✅ kanallar GitHub robotuyla test edildi ve video döndürdü.
Gece robotu, video döndürmeyen bir kanalı `update-log.json` → `fejl_kanal` / `tom_kanal` listesine yazar; böyle kanallar listeden çıkarılır.
