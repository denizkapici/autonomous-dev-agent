Proje amacı ve açıklaması:
Kullanıcıdan yalnızca doğal dilde bir istek alıp (örneğin 'FastAPI ile bir yapılacaklar listesi uygulaması yaz'), kodun mimarisini oluşturan, dosyaları yerelde hazırlayan, test eden ve tek bir satır manuel kod yazmadan projeyi doğrudan GitHub deposuna push eden otonom bir AI sistemidir.

1. Giriş: Problem ve Çözüm Vizyonu
Günümüzde yazılım geliştirme süreçlerinde yapay zekâ araçlarını (Copilot, ChatGPT vb.) sıkça kullanıyoruz. Ancak bu araçlar genellikle sadece kod parçacığı üretir; dosyaları oluşturmak, ortamı ayarlamak, Git commit'leri atmak ve depoyu güncel tutmak hâlâ insan müdahalesi gerektirir.

Bizim geliştirdiğimiz bu projede amacımız, yazılım geliştirme sürecini uçtan uca otomatize eden otonom bir AI Ajanı inşa etmektir.

2. Sistem Mimarısı: 4 Temel Yapı Taşı
Sistemimizi 4 güçlü teknolojinin birleşimi üzerine kurduk:

1. LangChain (Karar Mekanizması & Araçlar): Ajanımızın beynidir. Kullanıcının isteğini analiz eder, adımlara böler (ReAct mantığı). Bilgisayarda dosya yazma, terminal komutu çalıştırma ve Git/GitHub işlemleri yapabilmesi için gerekli özel araçları (custom tools) ajana LangChain ile sağlıyoruz.

2. LiteLLM (Model Gateway / Yönlendirici): Ajanımızın arka planındaki dil modellerini yönetir. Tek bir sağlayıcıya bağlı kalmak yerine; kod üretimi için GPT-4o, hızlı mantıksal analizler için Claude 3.5 Sonnet veya tamamen gizli/yerel projeler için Ollama (Llama 3 / Qwen) gibi modelleri esnekçe kullanabilmemizi sağlar. Bir model kotaya takılırsa otomatik diğerine geçer (fallback).

3. Langflow (Görsel Orkestrasyon & Arayüz): Tüm bu karmaşık zincir ve ajan mimarisini görsel bir tuval üzerinde yönetilebilir hale getirir. Hem geliştirme sürecini hızlandırır hem de sistemi dış dünyaya bir REST API veya görsel bir chat arayüzü olarak sunmamızı sağlar.

4. GitHub Entegrasyonu: Ajanın oluşturduğu projenin sürüm kontrolünü yapıp doğrudan hedeflenen GitHub deposuna aktardığı nihai adımı temsil eder."


AI Agent (Otonom Ajan): Sistemin karar verici beynidir. Kullanıcıdan "Bana bir FastAPI REST API yaz, testlerini ekle ve GitHub depoma push et" talimatı aldığında; adımları planlar, kod yazar, hata var mı kontrol eder ve Git komutlarını çalıştırır.

LangChain (Ajan Framework'ü & Tool Yönetimi): Ajanın akıl yürütme döngüsünü (ReAct/Tools) kurar. Ajanın bilgisayarda dosya oluşturabilmesi, terminal komutları çalıştırabilmesi ve GitHub API/Git ile haberleşebilmesi için gerekli araçları (Tools) sağlar.

LiteLLM (Model Gateway / Yönlendirici): Ajanın arkasındaki LLM katmanıdır. Kod yazma için GPT-4o, hızlı test için Claude 3.5 Sonnet veya yerel gizli kodlar için Ollama/Llama-3 gibi farklı modelleri tek merkezden yönetir. Bir model çökerse otomatik diğerine geçer (fallback).

Langflow (Görsel Arayüz ve Orkestrasyon): Tüm bu karmaşık LangChain zincirlerini ve LiteLLM bağlantılarını görsel düğümler (nodes) olarak tasarlamanızı, canlıda test etmenizi ve projenize bir REST API / Chat UI kazandırmanızı sağlar.




[Kullanıcı İsteği] 
       │
       ▼
[Langflow Visual Interface] (Kullanıcı girdisini alır)
       │
       ▼
[LangChain Agent Engine] ──(Model İstekleri)──> [LiteLLM] (GPT-4o / Claude / Ollama)
       │
       ├─► Tool 1: `write_code_files()` (Kod & README dosyalarını yerelde oluşturur)
       ├─► Tool 2: `run_tests()` (Yazılan kodu test eder)
       └─► Tool 3: `github_push_tool()` (Git commit & push ile GitHub'a yükler)





