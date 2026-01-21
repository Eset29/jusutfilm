Film Öneri Sistemi Projesi
1. Giriş

Film öneri sistemleri, kullanıcıların ilgi alanlarına uygun 
filmleri keşfetmelerine yardımcı olmak için geliştirilmiştir. 
Bu projede, kullanıcıların film önerileri alabileceği ve diğer 
kullanıcılarla yorum paylaşabileceği bir platform 
oluşturulmuştur. Amaç, kullanıcı dostu ve sade bir 
tasarımla etkili bir öneri sistemi geliştirmektir.
Bu raporda, proje kapsamında kullanılan teknolojiler, 
geliştirme süreci ve elde edilen sonuçlar detaylı bir şekilde 
açıklanacaktır.

2. Projenin Amacı

Projenin temel amacı, kullanıcıların ilgi alanlarına göre 
film önerileri alabilecekleri ve beğendikleri filmler 
hakkında yorum yapabilecekleri bir platform sağlamaktır. 
Bu kapsamda aşağıdaki hedefler belirlenmiştir:
• Kullanıcıların etkileşimde bulunabileceği bir film öneri 
sistemi oluşturmak.
• Modern bir web tasarımı ile sade ve erişilebilir bir 
arayüz sunmak.
• Film bilgilerini kullanıcıya etkili bir şekilde sunmak.
• Yorum yapma ve paylaşma özellikleri ile kullanıcı 
etkileşimini artırmak.

3. Kullanılan Teknolojiler

3.1. Backend Teknolojileri

Python (Flask): Flask, hızlı ve kolay bir şekilde web 
uygulamaları geliştirmek için kullanılan bir Python 
framework'üdür. Bu projede, kullanıcı oturum yönetimi, 
veri tabanı işlemleri ve yorumların işlenmesi gibi işlemler 
Flask kullanılarak gerçekleştirilmiştir.
SQL: Veritabanı işlemleri için SQL kullanılmıştır. Kullanıcı 
bilgileri ve yorumlar, güvenli bir şekilde SQL veritabanında 
saklanmıştır.
PyODBC: Veritabanı ile Flask arasında bağlantıyı 
sağlamak için kullanılmıştır.

3.2. Frontend Teknolojileri

HTML & CSS: Kullanıcı arayüzünün oluşturulmasında 
HTML ve CSS kullanılmıştır. Tasarımda basitlik ve kullanıcı 
dostu bir yapı ön planda tutulmuştur.
JavaScript: Dinamik özellikler için JavaScript 
kullanılmıştır.

4. Sistem Mimarisi

Sistem, aşağıdaki temel bileşenlerden oluşmaktadır:
• Kullanıcı Yönetimi: Kullanıcı kaydı, giriş ve profil 
yönetimi.
• Film Veritabanı: Filmlerle ilgili bilgilerin depolanması 
ve kullanıcıya sunulması.
• Yorum Sistemi: Kullanıcıların film hakkında yorum 
yapmalarını sağlayan özellik.

4.1. Kullanıcı Yönetimi

Kullanıcılar, sisteme kaydolabilir ve giriş yapabilir. Oturum 
açtıktan sonra, film önerilerini görebilir ve yorum 
ekleyebilirler.

4.2. Film Veritabanı

Sistem, film bilgilerini bir veritabanında saklar. Bu bilgiler 
arasında filmin adı, açıklaması, görseli ve IMDb bağlantısı 
yer alır.

4.3. Yorum Sistemi

Kullanıcılar, önerilen filmler hakkında yorum yapabilir ve 
diğer kullanıcıların yorumlarını görüntüleyebilir. Bu 
yorumlar, veritabanında saklanır ve ilgili filme bağlı olarak 
sunulur.

5. Geliştirme Süreci

5.1. Proje Planlama

Proje, kullanıcı ihtiyaçlarına göre planlanmıştır. İlk 
aşamada kullanıcıların basit bir arayüzle film önerilerine 
ulaşabilmesi hedeflenmiştir. Daha sonra, yorum yapma ve 
paylaşma özellikleri eklenmiştir.

5.2. Tasarım Süreci

Tasarımda, kullanıcı dostu bir arayüz hedeflenmiştir. Sade 
renkler ve minimalist bir düzen tercih edilmiştir. HTML ve 
CSS kullanılarak şık bir tasarım elde edilmiştir.

5.3. Kodlama

Proje, Flask framework'ü kullanılarak kodlanmıştır. 
Backend ve frontend bileşenleri ayrı ayrı geliştirilmiş ve 
daha sonra entegre edilmiştir.

6. Veritabanı Tasarımı

Proje kapsamında kullanılan veritabanı aşağıdaki tabloları 
içermektedir:

6.1. Kullanıcılar Tablosu

• username: Kullanıcı adı (Birincil anahtar).
• password: Şifre (hash'lenmiş).
• email: Kullanıcı mailı
• name:Kullanıcı ismi
• surname:Kullanıcı soyisimi

6.2. Yorumlar Tablosu

• image_id: Film ID.
• film_name: Film adı.
• username: Yorumu yapan kullanıcı.
• comment: Yorum metni.
• created_at: Yorumun yapıldığı tarih.

7. Kullanıcı Arayüzü

Arayüz, basit ve kullanıcı dostu bir yapıya sahiptir. Başlıca 
sayfalar şunlardır:
• Ana Sayfa: Kullanıcılara önerilen filmler listelenir.
• Film Sayfası: Seçilen film hakkında detaylı bilgi ve 
kullanıcı yorumları görüntülenir.
• Profil Sayfası: Kullanıcının kendi yorumları listelenir.

7.1. Ana Sayfa

Ana sayfa, önerilen filmlerin görsellerini ve başlıklarını 
içeren bir galeri sunar. Kullanıcılar, bir filme tıklayarak 
detaylı bilgiye ulaşabilir.

7.2. Film Sayfası

Film sayfası, seçilen film hakkında ayrıntılı bilgileri içerir. 
Ayrıca, kullanıcı yorumları bu sayfada listelenir ve yeni 
yorum eklenebilir.

7.3. Profil Sayfası

Profil sayfasında, kullanıcının yaptığı tüm yorumlar 
kronolojik sırayla görüntülenir.

8. Karşılaşılan Zorluklar

Proje geliştirme sürecinde bazı zorluklarla karşılaşılmıştır:
• Veritabanı Entegrasyonu: PyODBC kullanılarak 
veritabanı bağlantısında bazı uyum sorunları 
yaşanmıştır.
• Kullanıcı Oturum Yönetimi: Güvenli oturum 
yönetimi sağlamak için ek önlemler alınmıştır.
• Responsive Tasarım: Mobil cihazlarla uyumlu bir 
tasarım oluşturmak zaman almıştır.

9. Sonuç ve Değerlendirme

Proje, belirlenen hedeflere ulaşmıştır. Kullanıcıların 
kolayca film önerilerine erişebildiği ve yorum yapabildiği 
bir platform oluşturulmuştur. Ancak, gelecekte yapılacak 
çalışmalarla aşağıdaki geliştirmeler planlanmaktadır:
• Gelişmiş Öneri Algoritması: Kullanıcıların 
geçmişteki tercihlerine göre film önerileri sunmak.
• Mobil Uygulama: Platformun mobil cihazlar için 
optimize edilmiş bir versiyonunun geliştirilmesi.
• Daha Fazla Dil Desteği: Farklı kullanıcı gruplarına 
hitap etmek için çoklu dil desteği eklenmesi.

10. Gelecek Çalışmalar
Proje, gelecekte genişletilebilecek bir yapıya sahiptir. 
Önerilen çalışmalar şunlardır:
• Kullanıcıların film listeleri oluşturabilmesi.
• Film derecelendirme sistemi eklenmesi.
• Kullanıcılar arasında mesajlaşma özelliğ
