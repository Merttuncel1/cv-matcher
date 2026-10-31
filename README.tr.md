# cvmatch 📄

[English](README.md) | **Türkçe**

CV'ni bir iş ya da staj ilanıyla karşılaştıran küçük bir komut satırı aracı. Hangi becerilerini zaten gösterdiğini, hangi zorunlu becerilerin eksik olduğunu söyler ve bir eşleşme puanı verir. İstersen bir yapay zeka modeli (Claude) eksikleri kapatmak için dürüst proje fikirleri önerir. Hem aracın mesajları hem de okuduğu ilanlar için İngilizce ve Türkçe çalışır.

## Neden yaptım

Bir staj başvurusu yaptım ve profilimin yeterli bulunmadığı söylendi. Neyin eksik olduğunu tahmin etmek yerine, CV'mi bir ilanla hızlıca ve tekrar tekrar karşılaştırıp eksikleri bir yapılacaklar listesine çevirebileceğim bir yol istedim. Çekirdek kısım düz Python ve çevrimdışı çalışır. Yapay zeka kısmı isteğe bağlı ve olmayan becerileri CV'ye yazmayı asla önermeyecek şekilde tasarlandı.

## Özellikler

- **0 ile 100 arası eşleşme puanı**, ilanın istediği becerilere göre
- **Zorunlu ve artı beceriler**: "Nice to have", "Preferred" ya da "Tercihen" gibi ifadelerden sonra gelen beceriler yarım sayılır
- **Eşleşen, eksik ve ekstra beceriler** ayrı listelerde
- **İki dilli algılama**: İngilizce ve Türkçe metinlerde beceri bulur (örneğin `yapay zeka`, `veri tabanı`, `makine öğrenmesi`)
- **Tam kelime eşleşmesi**: `Java`, `JavaScript` içinde eşleşmez
- **İsteğe bağlı yapay zeka önerileri** (`--ai`): eksik beceriler için en fazla 3 gerçekçi proje fikri ve deneyimini daha iyi sunman için 2 ipucu. Model, sahip olmadığın becerileri öne sürmeyi önermemesi için yönlendirilir
- **Testli**: 16 pytest testi, GitHub Actions ile otomatik çalışır

## Kurulum

Python 3.10 veya üzeri gerekir.

```bash
git clone https://github.com/Merttuncel1/cv-matcher.git
cd cv-matcher
pip install -e .            # sadece kurallar, çevrimdışı çalışır
pip install -e ".[ai]"      # isteğe bağlı yapay zeka desteğini de kurar
```

## Kullanım

CV'ni ve ilanı düz `.txt` dosyası olarak kaydet, sonra:

```bash
cvmatch --lang tr compare examples/cv.txt examples/job_tr.txt
cvmatch compare examples/cv.txt examples/job_en.txt
cvmatch --lang tr skills        # aracın tanıyabildiği becerileri listeler
```

Örnek çıktı (`examples/` içindeki kurgusal dosyalarla):

```text
Eşleşme puanı: %61

CV'nde zaten görünen beceriler (6):
  - Artificial Intelligence
  - Git/GitHub
  - LLMs / Prompt Engineering
  - Machine Learning
  - Python
  - SQL

CV'nde eksik olan zorunlu beceriler (2):
  - Communication
  - Teamwork

Eksik olan artı beceriler (3):
  - Docker
  - REST APIs
  - TensorFlow/PyTorch
```

Dili bir kere ayarlamak için `CVMATCH_LANG=tr` ortam değişkenini kullanabilirsin.

### İsteğe bağlı: Yapay zeka modu

```bash
export ANTHROPIC_API_KEY="anahtarin"     # Windows PowerShell: $env:ANTHROPIC_API_KEY="anahtarin"
cvmatch --lang tr compare my_cv.txt job.txt --ai
```

Gizlilik notu: `--ai` ile CV'nin ve ilanın metni modele gönderilir. `--ai` olmadan hiçbir şey bilgisayarından çıkmaz. Anahtar yoksa, internet yoksa ya da model hata verirse yine de kural tabanlı sonucun tamamını alırsın.

## Puan nasıl hesaplanıyor

`puan = (sahip olduğun zorunlu beceriler + 0.5 × sahip olduğun artı beceriler) / (tüm zorunlu + 0.5 × tüm artı beceriler)`

Araç sadece `src/cvmatch/skills.py` dosyasındaki becerileri bilir (yaygın yaklaşık 25 beceri). Hızlı bir ilk kontroldür, ilanı kendin okumanın yerini tutmaz. Yeni beceri eklemek o dosyada tek satırdır.

## Proje yapısı

```text
src/cvmatch/
  skills.py     beceri adları ve İngilizce/Türkçe karşılıkları
  matcher.py    metinde beceri bulma, karşılaştırma, puanlama
  ai.py         isteğe bağlı Claude tabanlı öneriler
  i18n.py       İngilizce / Türkçe mesajlar
  cli.py        komut satırı arayüzü
examples/       kurgusal CV ve ilanlar (EN ve TR)
tests/          pytest test paketi
.github/workflows/ci.yml   her push'ta testleri çalıştırır
```

## Testleri çalıştırma

```bash
pip install -e ".[dev]"
pytest
```

## Sonraki adım fikirleri

- `.pdf` ve `.docx` CV'leri doğrudan okumak
- İlanı bir linkten okumak
- Kullanıcının kendi becerilerini ayar dosyasından eklemesi

## Hakkımda

Ben **Mert Tuncel**, Üsküp'te (Kuzey Makedonya) Uluslararası Balkan Üniversitesi'nde Yapay Zeka Mühendisliği okuyorum. Python öğreniyorum ve küçük yapay zeka ve otomasyon projeleri geliştiriyorum. Diğer projem: [ai-otomasyon](https://github.com/Merttuncel1/ai-otomasyon).

GitHub: [@Merttuncel1](https://github.com/Merttuncel1)

## Lisans

MIT, bkz. [LICENSE](LICENSE).
