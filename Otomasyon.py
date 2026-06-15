import sqlite3

def veritabani_olustur():
    
    conn = sqlite3.connect("bibliyoterapi.db")
    imlec = conn.cursor()

    
    imlec.execute('''
    CREATE TABLE IF NOT EXISTS kullanicilar (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        kullanici_adi TEXT UNIQUE,
        sifre TEXT
    )''')

    imlec.execute('''
    CREATE TABLE IF NOT EXISTS duygular (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        duygu_adi TEXT
    )''')

    imlec.execute('''
    CREATE TABLE IF NOT EXISTS kitaplar (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        kitap_adi TEXT,
        yazar TEXT,
        puan INTEGER,
        duygu_id INTEGER,
        yayin_yili TEXT,
        sayfa_sayisi INTEGER,
        ozet TEXT,
        alinti TEXT,
        FOREIGN KEY (duygu_id) REFERENCES duygular(id)
    )''')

    imlec.execute('''
    CREATE TABLE IF NOT EXISTS okunanlar (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        kullanici_id INTEGER,
        kitap_id INTEGER,
        FOREIGN KEY (kullanici_id) REFERENCES kullanicilar(id),
        FOREIGN KEY (kitap_id) REFERENCES kitaplar(id)
    )''')

    imlec.execute('''
    CREATE TABLE IF NOT EXISTS favoriler (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        kullanici_id INTEGER,
        kitap_id INTEGER,
        FOREIGN KEY (kullanici_id) REFERENCES kullanicilar(id),
        FOREIGN KEY (kitap_id) REFERENCES kitaplar(id)
    )''')

    imlec.execute('''
    CREATE TABLE IF NOT EXISTS terapi_notlari (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        kullanici_id INTEGER,
        kitap_id INTEGER,
        not_metni TEXT,
        FOREIGN KEY (kullanici_id) REFERENCES kullanicilar(id),
        FOREIGN KEY (kitap_id) REFERENCES kitaplar(id)
    )''')

    
    duygular = ["Yalnızlık", "Anlam", "İlham", "Huzur", "Cesaret"]
    imlec.execute("SELECT COUNT(*) FROM duygular")
    if imlec.fetchone()[0] == 0:
        for duygu in duygular:
            imlec.execute("INSERT INTO duygular (duygu_adi) VALUES (?)", (duygu,))

    
    kitaplar = [
        
        ("Yeraltından Notlar", "Dostoyevski", 5, 1, "1864", 160, "Toplumdan soyutlanmış bir bireyin içsel çatışmalarını ve modern insana eleştirisini sunar.", ""),
        ("Aylak Adam", "Yusuf Atılgan", 4, 1, "1959", 190, "İşsiz ve amaçsız C'nin modern şehir hayatındaki yabancılaşmasını anlatır.", ""),
        ("Huzursuzluğun Kitabı", "Fernando Pessoa", 5, 1, "1982", 700, "Yalnızlığın, melankolinin ve hayatın anlamsızlığının derin bir analizi.", ""),
        ("Tutunamayanlar", "Oğuz Atay", 5, 1, "1972", 724, "Aydın kesimin yabancılaşması ve hayata tutunamama hikayesi.", ""),
        
        ("İnsanın Anlam Arayışı", "Viktor Frankl", 5, 2, "1946", 165, "Nazi kamplarındaki gerçek bir yaşam mücadelesinden süzülen, insanın anlam arayışı.", ""),
        ("Siddhartha", "Hermann Hesse", 4, 2, "1922", 150, "Bir Brahman'ın ruhsal aydınlanma ve anlam arayışı yolculuğu.", ""),
        ("Küçük Prens", "Saint-Exupéry", 5, 2, "1943", 112, "Bir çocuğun gözünden büyüklerin dünyasındaki anlamsızlıklara eleştiri.", ""),
        ("Sofie'nin Dünyası", "Jostein Gaarder", 4, 2, "1991", 590, "Felsefe tarihi içinde felsefi bir anlam arayışı macerası.", ""),
        
        ("Simyacı", "Paulo Coelho", 5, 3, "1988", 188, "Endülüslü bir çobanın hazine arayışı üzerinden, kendi kişisel menkıbesine sadık kalması.", ""),
        ("Martı", "Richard Bach", 4, 3, "1970", 100, "Sınırlarını aşmak ve özgürleşmek isteyen bir martının ilham verici hikayesi.", ""),
        ("Savaşçı", "Doğan Cüceloğlu", 5, 3, "1999", 350, "Hayata anlam katan ve insanı geliştiren içsel savaşçılığın yolları.", ""),
        ("Ferrarisini Satan Bilge", "Robin Sharma", 4, 3, "1997", 250, "Maddi başarıdan ruhsal doyuma geçişin ilham verici rehberi.", ""),
        
        ("Kendime Düşünceler", "Marcus Aurelius", 5, 4, "M.S. 180", 180, "Bir imparatorun kendi kendine tuttuğu notlar; stoacı felsefenin temel eseri.", ""),
        ("Olağanüstü Bir Gece", "Stefan Zweig", 4, 4, "1922", 80, "Hissizleşmiş bir adamın tek bir gecede yeniden hayata dönmesi.", ""),
        ("Momo", "Michael Ende", 5, 4, "1973", 300, "Zaman hırsızlarına karşı zamanın değerini ve iç huzuru savunan bir öykü.", ""),
        ("Sakinlik", "Alain de Botton", 4, 4, "2019", 120, "Modern dünyanın kaosunda zihinsel dinginliği ve huzuru bulma sanatı.", ""),
        
        ("Bülbülü Öldürmek", "Harper Lee", 5, 5, "1960", 350, "Çocukların gözünden adalet, vicdan ve ırkçılığı sorgulayan, doğru olanı yapma cesareti.", ""),
        ("İnce Memed", "Yaşar Kemal", 5, 5, "1955", 430, "Zulme ve ağalık sistemine başkaldıran bir eşkıyanın onur mücadelesi.", ""),
        ("Gazap Üzümleri", "John Steinbeck", 4, 5, "1939", 500, "Büyük Buhran döneminde hayatta kalma ve zorluklara direnme cesareti.", ""),
        ("Don Kişot", "Cervantes", 5, 5, "1605", 860, "İdeallerinin peşinden gitme ve dünyaya karşı durma cesaretinin destanı.", ""),

        
        # 1-Yalnızlık
        ("Kürk Mantolu Madonna", "Sabahattin Ali", 5, 1, "1943", 160, "İçine kapanık Raif Efendi'nin unutulmaz aşk hikayesi ve derin yalnızlığı.", ""),
        ("Yabancı", "Albert Camus", 5, 1, "1942", 112, "Topluma ve kendine yabancılaşan Meursault'nun absürt öyküsü.", ""),
        ("Saatleri Ayarlama Enstitüsü", "Ahmet Hamdi Tanpınar", 5, 1, "1961", 382, "Doğu ile Batı arasında kalmış Türk insanının ironik yalnızlığı.", ""),
        ("Dönüşüm", "Franz Kafka", 5, 1, "1915", 80, "Bir sabah böceğe dönüşen Gregor Samsa'nın trajedi ve yalnızlığı.", ""),
        
        # 2-Anlam Arayışı
        ("Körlük", "José Saramago", 5, 2, "1995", 336, "Tüm insanların kör olduğu bir dünyada hayatta kalma ve anlam arayışı.", ""),
        ("Hayvan Çiftliği", "George Orwell", 5, 2, "1945", 152, "Eşitlik idealinin nasıl bozulduğunu anlatan alegorik ve anlamlı bir eser.", ""),
        ("Martin Eden", "Jack London", 5, 2, "1909", 520, "Sınıf atlama çabası ve bu uğurda kaybedilen varoluşsal anlamların hikayesi.", ""),
        ("Cesur Yeni Dünya", "Aldous Huxley", 5, 2, "1932", 272, "Teknolojik olarak kusursuz ama anlamsız bir distopik gelecek tasarımı.", ""),
        
        # 3-İlham
        ("Steve Jobs", "Walter Isaacson", 5, 3, "2011", 656, "Tarihin en yenilikçi vizyonerlerinden birinin ilham verici yaratıcılık hayatı.", ""),
        ("Sefiller", "Victor Hugo", 5, 3, "1862", 1500, "Jean Valjean'ın kefaret ve merhamet dolu destansı, ilham veren yolculuğu.", ""),
        ("Uçurtma Avcısı", "Khaled Hosseini", 5, 3, "2003", 375, "Dostluk, ihanet ve kefaretin yürek burkan, ilham veren öyküsü.", ""),
        ("Bir Ömür Nasıl Yaşanır?", "İlber Ortaylı", 5, 3, "2019", 288, "Dolu dolu bir hayat sürmek için tecrübelerle sabit ilham verici tavsiyeler.", ""),
        
        # 4-Huzur
        ("Şeker Portakalı", "José Mauro de Vasconcelos", 5, 4, "1968", 184, "Küçük Zeze'nin hayal gücüyle bulduğu iç huzur ve sevgi arayışı.", ""),
        ("Dört Anlaşma", "Don Miguel Ruiz", 4, 4, "1997", 130, "Toltek bilgeliğine dayanan kişisel özgürlük ve huzur rehberi.", ""),
        ("Ermiş", "Halil Cibran", 5, 4, "1923", 96, "Hayata, sevgiye ve huzura dair şiirsel ve bilgece aforizmalar.", ""),
        ("İkigai", "Francesc Miralles", 4, 4, "2016", 176, "Japonların uzun ve mutlu yaşama sanatı; sade bir huzur felsefesi.", ""),
        
        # 5-Cesaret
        ("1984", "George Orwell", 5, 5, "1949", 352, "Baskıcı ve otoriter bir rejime karşı gerçeği savunma cesareti.", ""),
        ("Fahrenheit 451", "Ray Bradbury", 5, 5, "1953", 208, "Kitapların yakıldığı bir dünyada bilgiyi ve belleği koruma cesareti.", ""),
        ("Suç ve Ceza", "Fyodor Dostoyevski", 5, 5, "1866", 687, "Raskolnikov'un vicdan azabıyla ve kendi içsel karanlığıyla yüzleşme cesareti.", ""),
        ("Çavdar Tarlasında Çocuklar", "J.D. Salinger", 4, 5, "1951", 274, "Holden Caulfield'in yetişkinlerin yapmacık dünyasına karşı duruşu.", "" )
    ]

    imlec.execute("SELECT COUNT(*) FROM kitaplar")
    if imlec.fetchone()[0] == 0:
        for k in kitaplar:
            imlec.execute('''
            INSERT INTO kitaplar (kitap_adi, yazar, puan, duygu_id, yayin_yili, sayfa_sayisi, ozet, alinti) 
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)''', k)

    conn.commit()
    conn.close()
    print("Mükemmel! Veritabanı 40 harika kitap ve yeni özellikleriyle başarıyla oluşturuldu.")

if __name__ == "__main__":
    veritabani_olustur()