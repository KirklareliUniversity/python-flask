# Flask Demo Projesi: Basit Yapılacaklar Listesi (To-Do App)

Bu proje, Python'ın **Flask** mikro web çatısının (framework) temel işlevlerini sergilemek amacıyla geliştirilmiş basit bir "Yapılacaklar Listesi" (To-Do List) uygulamasıdır. Okul projesi kapsamında, Flask kütüphanesinin temel amacını ve kullanım şeklini göstermektedir.

## Projenin Amacı

Bu proje, Flask'ın aşağıdaki temel bileşenlerini kullanarak basit bir web uygulaması geliştirmeyi amaçlar:

1.  **Uygulama Örneği Oluşturma:** Flask uygulamasının başlatılması.
2.  **Rotalama (Routing):** URL'lere (örn: `/` ve `/sil/<id>`) işlev atama.
3.  **HTTP Metotları:** `GET` (veri okuma) ve `POST` (veri ekleme/silme) isteklerinin işlenmesi.
4.  **Jinja2 Şablon Motoru:** Dinamik Python verilerinin (görev listesi) HTML arayüzüne aktarılması (`index.html`).
5.  **Veri Yönetimi:** Verilerin basit bir Python listesi (`gorevler`) içinde geçici olarak tutulması.

## Proje Yapısı

```text
Demo_Projesi/
├── app.py          # Ana Flask uygulaması (Rotalar ve Mantık)
├── requirements.txt  # Proje bağımlılıkları listesi (Flask==2.3.3)
└── templates/
    └── index.html  # Jinja2 şablonu (HTML arayüzü)
```

## Kurulum ve Çalıştırma

### Ön Gereksinimler

* Python 3.x yüklü olmalıdır.
* Komut satırı (Terminal/PowerShell) bilgisi.

### 1. Proje Dizinini Hazırlama

Projeyi indirin ve ana klasöre (`Demo_Projesi`) gidin.

### 2. Sanal Ortam Oluşturma ve Aktif Etme

Bağımlılık çatışmalarını önlemek için bir sanal ortam oluşturun ve aktif edin:

```bash
# Sanal ortamı oluşturma
python -m venv venv

# Sanal ortamı aktif etme (Windows PowerShell)
.\venv\Scripts\activate

# NOT: Eğer "running scripts is disabled" hatası alırsanız, geçici olarak izin vermek için önce şunu çalıştırın:
# Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

### 3. Bağımlılıkları Yükleme
Sanal ortam aktifken, requirements.txt dosyasındaki Flask kütüphanesini ve bağımlılıklarını kurun:

```bash
(venv) pip install -r requirements.txt
```
### 4. Uygulamayı Başlatma

Aşağıdaki komut ile Flask sunucusunu geliştirme modunda başlatın:

```bash
(venv) python app.py
```
### 5. Uygulamaya Erişim
Uygulama başarıyla başlatıldıktan sonra, tarayıcınızı açın ve aşağıdaki adrese gidin:

[http://127.0.0.1:5000/](http://127.0.0.1:5000/)


Sunucuyu durdurmak için terminalde CTRL+C tuşlarına basın.

-**Buğsenur Gençer**
