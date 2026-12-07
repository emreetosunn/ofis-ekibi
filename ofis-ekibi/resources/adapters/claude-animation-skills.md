---
name: claude-animation-skills
description: Reels için grafik, rota, ürün parçalarına ayrılma veya anlatım animasyonu üret. Hazır hareketli grafik sahnelerinden işe uygun olanı seç.
---

# claude-animation-skills

Kurulu kaynak `~/.local/share/ofis-ekibi/v1/claude-animation-skills`. İhtiyaca uyan sahnenin `skills/<ad>/SKILL.md` dosyasını aç ve o dizini skill tabanı olarak kullan. Grafik için `graph`, rota için `map-route`, parçalarına ayrılmış ürün için `breakdown` kullan. Diğer seçenekler `low-poly`, `minimalistic-graphics`, `minecraft`, `kurzgesagt`, `dan-koe`, `stick-figure`, `zach-3d-films` ve `zach-d-films`. Sahnelerin kullandığı ortak araçlar `kit/` içindedir. JSON girdisini ve çıktıyı kullanıcının proje klasöründe tut. Grafiklerde gerçek veriyi kullan. Yerel ses modelleri ayrı kurulabilir; ses gerekiyorsa eldeki seslendirme ve kurulu araçları da değerlendir. Render edilen klibi editöre yolu ve süresiyle devret.
