import sys
import sqlite3
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt, QByteArray, QBuffer, QIODevice
from PyQt5.QtGui import QFont, QTextDocument, QPainter, QPen, QColor
from PyQt5.QtPrintSupport import QPrinter


class DuyguCizgiGrafigi(QWidget):
    def __init__(self):
        super().__init__()
        self.veriler = []
        self.setMinimumHeight(180)

    def verileri_guncelle(self, yeni_veriler):
        self.veriler = yeni_veriler
        self.update() 

    def paintEvent(self, event):
        if not self.veriler:
            return

        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        
        painter.fillRect(self.rect(), Qt.white)
        
        w = self.width()
        h = self.height()
        margin_x = 50
        margin_y = 20
        
        # Eksen çizgileri
        painter.setPen(QPen(Qt.black, 2))
        painter.drawLine(margin_x, h - margin_y, w - margin_y, h - margin_y) 
        painter.drawLine(margin_x, margin_y, margin_x, h - margin_y) 
        
        duygular = {1: "Yalnızlık", 2: "Anlam", 3: "İlham", 4: "Huzur", 5: "Cesaret"}
        step_y = (h - 2 * margin_y) / 5
        
        painter.setPen(QPen(Qt.darkGray, 1))
        painter.setFont(QFont("Arial", 8))
        for i in range(1, 6):
            y = h - margin_y - (i * step_y)
            painter.drawText(5, int(y + 5), duygular[i])
            painter.drawLine(margin_x, int(y), w - margin_y, int(y))
            
        step_x = (w - margin_x - margin_y) / max(len(self.veriler), 2)
        noktalar = []
        
        for i, val in enumerate(self.veriler):
            x = margin_x + (i * step_x) + (step_x / 2)
            y = h - margin_y - (val * step_y)
            noktalar.append((int(x), int(y)))
            
        # Grafiğin bağlantı çizgileri
        pen = QPen(QColor("#3498DB"), 3)
        painter.setPen(pen)
        for i in range(len(noktalar) - 1):
            painter.drawLine(noktalar[i][0], noktalar[i][1], noktalar[i+1][0], noktalar[i+1][1])
            
        # Noktaları kırmızı yapmak için
        painter.setBrush(QColor("#E74C3C"))
        painter.setPen(QPen(Qt.transparent))
        for nx, ny in noktalar:
            painter.drawEllipse(nx - 4, ny - 4, 8, 8)



class DetayPaneli(QDialog):
    def __init__(self, veri, aktif_kullanici_id):
        super().__init__()
        self.k_id = aktif_kullanici_id
        self.kitap_id = veri[0] 
        
        self.setWindowTitle(f"Kitap Detay Analizi")
        self.setFixedSize(550, 750)
        self.setStyleSheet("background-color: #FDFEFE;")
        layout = QVBoxLayout()
        layout.setContentsMargins(30,20,30,20)

        baslik = QLabel(veri[1])
        baslik.setFont(QFont("Segoe UI", 20, QFont.Bold))
        baslik.setAlignment(Qt.AlignCenter)
        layout.addWidget(baslik)

        yayin_yili = veri[4] if veri[4] else 'Bilinmiyor'
        sayfa = veri[5] if veri[5] else 'Bilinmiyor'
        bilgi = QLabel(f"Yazar: {veri[2]} | Yıl: {yayin_yili} | Sayfa: {sayfa}")
        bilgi.setAlignment(Qt.AlignCenter)
        layout.addWidget(bilgi)

        layout.addWidget(QLabel("<b>Özet:</b>"))
        ozet = QTextEdit(readOnly=True)
        ozet.setText(veri[6] if veri[6] else "Detaylı özet veri girişi aşamasındadır.")
        ozet.setMaximumHeight(80)
        layout.addWidget(ozet)

        layout.addWidget(QLabel("<b>Alıntı:</b>"))
        alinti = QTextEdit(readOnly=True)
        alinti.setText(f"\"{veri[7]}\"" if veri[7] else "Alıntı henüz eklenmemiş.")
        alinti.setStyleSheet("font-style: italic; color: #2E86C1; background-color: #EBF5FB;")
        alinti.setMaximumHeight(60)
        layout.addWidget(alinti)

        layout.addWidget(QLabel("<b>Kişisel Terapi Notum (Bu kitaptan ne hissettin?):</b>"))
        self.terapi_notu_alani = QTextEdit()
        self.terapi_notu_alani.setPlaceholderText("Bu kitap sana ne hissettirdi? Kendi hayatınla nasıl bir bağ kurdun? Buraya yazabilirsin...")
        self.terapi_notu_alani.setStyleSheet("background-color: #FFF9C4; border: 1px solid #D4AC0D;")
        layout.addWidget(self.terapi_notu_alani)

        self.eski_notu_getir()

        buton_lay_ust = QHBoxLayout()
        buton_lay_alt = QHBoxLayout()
        
        btn_favori = QPushButton("⭐ Okuma Listeme Ekle")
        btn_favori.setStyleSheet("background-color: #F39C12; color: white; font-weight: bold; padding: 5px;")
        btn_favori.clicked.connect(self.favoriye_ekle)

        btn_okudum = QPushButton("✔️ Okudum Olarak İşaretle")
        btn_okudum.setStyleSheet("background-color: #3498DB; color: white; font-weight: bold; padding: 5px;")
        btn_okudum.clicked.connect(self.okudum_isaretle)

        btn_kaydet = QPushButton("📝 Notumu Kaydet")
        btn_kaydet.setStyleSheet("background-color: #27AE60; color: white; font-weight: bold; padding: 5px;")
        btn_kaydet.clicked.connect(self.notu_kaydet)
        
        btn_kapat = QPushButton("❌ Kapat")
        btn_kapat.setStyleSheet("background-color: #E74C3C; color: white; font-weight: bold; padding: 5px;")
        btn_kapat.clicked.connect(self.close)
        
        buton_lay_ust.addWidget(btn_favori)
        buton_lay_ust.addWidget(btn_okudum)
        buton_lay_alt.addWidget(btn_kaydet)
        buton_lay_alt.addWidget(btn_kapat)
        
        layout.addLayout(buton_lay_ust)
        layout.addLayout(buton_lay_alt)

        self.setLayout(layout)

    def eski_notu_getir(self):
        conn = sqlite3.connect("bibliyoterapi.db")
        res = conn.execute("SELECT not_metni FROM terapi_notlari WHERE kullanici_id=? AND kitap_id=?", (self.k_id, self.kitap_id)).fetchone()
        conn.close()
        if res:
            self.terapi_notu_alani.setText(res[0])

    def notu_kaydet(self):
        yeni_not = self.terapi_notu_alani.toPlainText()
        conn = sqlite3.connect("bibliyoterapi.db")
        imlec = conn.cursor()
        res = imlec.execute("SELECT id FROM terapi_notlari WHERE kullanici_id=? AND kitap_id=?", (self.k_id, self.kitap_id)).fetchone()
        if res:
            imlec.execute("UPDATE terapi_notlari SET not_metni=? WHERE id=?", (yeni_not, res[0]))
        else:
            imlec.execute("INSERT INTO terapi_notlari (kullanici_id, kitap_id, not_metni) VALUES (?,?,?)", (self.k_id, self.kitap_id, yeni_not))
        conn.commit()
        conn.close()
        QMessageBox.information(self, "Başarılı", "Terapi notunuz güvenle kaydedildi!")

    def favoriye_ekle(self):
        conn = sqlite3.connect("bibliyoterapi.db")
        imlec = conn.cursor()
        res = imlec.execute("SELECT id FROM favoriler WHERE kullanici_id=? AND kitap_id=?", (self.k_id, self.kitap_id)).fetchone()
        if res:
            QMessageBox.warning(self, "Uyarı", "Bu kitap zaten okuma listenizde bulunuyor!")
        else:
            imlec.execute("INSERT INTO favoriler (kullanici_id, kitap_id) VALUES (?,?)", (self.k_id, self.kitap_id))
            conn.commit()
            QMessageBox.information(self, "Başarılı", "Kitap okuma listenize eklendi!")
        conn.close()

    def okudum_isaretle(self):
        conn = sqlite3.connect("bibliyoterapi.db")
        imlec = conn.cursor()
        res = imlec.execute("SELECT id FROM okunanlar WHERE kullanici_id=? AND kitap_id=?", (self.k_id, self.kitap_id)).fetchone()
        if res:
            QMessageBox.warning(self, "Uyarı", "Bu kitabı zaten okudunuz!")
        else:
            imlec.execute("INSERT INTO okunanlar (kullanici_id, kitap_id) VALUES (?,?)", (self.k_id, self.kitap_id))
            conn.commit()
            QMessageBox.information(self, "Tebrikler", "Kitap okunanlar listenize eklendi. Terapiye devam!")
        conn.close()



class BibliyoterapiApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Bibliyoterapi Sistemi")
        self.setFixedSize(850, 650)
        self.aktif_kullanici_id = None 
        
        self.merkezi_widget = QStackedWidget()
        self.setCentralWidget(self.merkezi_widget)

        self.sayfa_giris = QWidget()     
        self.sayfa_kayit = QWidget()     
        self.sayfa_ana = QWidget()       
        self.sayfa_favoriler = QWidget() 
        self.sayfa_profil = QWidget()    

        self.giris_tasarimi()
        self.kayit_tasarimi()
        self.ana_ekran_tasarimi()
        self.favoriler_tasarimi()
        self.profil_tasarimi()

        self.merkezi_widget.addWidget(self.sayfa_giris) 
        self.merkezi_widget.addWidget(self.sayfa_kayit) 
        self.merkezi_widget.addWidget(self.sayfa_ana)   
        self.merkezi_widget.addWidget(self.sayfa_favoriler) 
        self.merkezi_widget.addWidget(self.sayfa_profil) 

    def giris_tasarimi(self):
        layout = QVBoxLayout(self.sayfa_giris)
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(15)

        baslik = QLabel("BİBLİYOTERAPİ GİRİŞ")
        baslik.setFont(QFont("Arial", 22, QFont.Bold))
        layout.addWidget(baslik, alignment=Qt.AlignCenter)

        self.giris_kadi = QLineEdit(placeholderText="Kullanıcı Adı")
        self.giris_sifre = QLineEdit(placeholderText="Şifre", echoMode=QLineEdit.Password)
        self.giris_kadi.setFixedWidth(300)
        self.giris_sifre.setFixedWidth(300)
        
        layout.addWidget(self.giris_kadi, alignment=Qt.AlignCenter)
        layout.addWidget(self.giris_sifre, alignment=Qt.AlignCenter)

        btn_giris = QPushButton("Giriş Yap")
        btn_giris.setFixedWidth(300)
        btn_giris.clicked.connect(self.giris_kontrol)
        layout.addWidget(btn_giris, alignment=Qt.AlignCenter)

        btn_kayit_git = QPushButton("Kayıt Ol")
        btn_kayit_git.setFixedWidth(300)
        btn_kayit_git.clicked.connect(lambda: self.merkezi_widget.setCurrentIndex(1))
        layout.addWidget(btn_kayit_git, alignment=Qt.AlignCenter)

    def giris_kontrol(self):
        k, s = self.giris_kadi.text(), self.giris_sifre.text()
        if not k or not s:
            QMessageBox.warning(self, "Hata", "Lütfen tüm alanları doldurun!")
            return

        conn = sqlite3.connect("bibliyoterapi.db")
        imlec = conn.cursor()
        res = imlec.execute("SELECT id FROM kullanicilar WHERE kullanici_adi=? AND sifre=?", (k, s)).fetchone()
        if res:
            self.aktif_kullanici_id = res[0] 
            self.aktif_kullanici_adi = k 
            self.merkezi_widget.setCurrentIndex(2) 
            self.giris_kadi.clear()
            self.giris_sifre.clear()
        else:
            QMessageBox.critical(self, "Hata", "Kullanıcı adı veya şifre yanlış!")
        conn.close()

    def kayit_tasarimi(self):
        layout = QVBoxLayout(self.sayfa_kayit)
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(10)

        layout.addWidget(QLabel("<b>YENİ HESAP OLUŞTUR</b>", font=QFont("Arial", 18)), alignment=Qt.AlignCenter)

        self.kayit_kadi = QLineEdit(placeholderText="Kullanıcı Adı Belirleyin")
        self.kayit_s1 = QLineEdit(placeholderText="Şifre", echoMode=QLineEdit.Password)
        self.kayit_s2 = QLineEdit(placeholderText="Şifre Tekrar", echoMode=QLineEdit.Password)
        
        for w in [self.kayit_kadi, self.kayit_s1, self.kayit_s2]:
            w.setFixedWidth(300)
            layout.addWidget(w, alignment=Qt.AlignCenter)

        btn_kayit = QPushButton("Kaydı Tamamla")
        btn_kayit.setFixedWidth(300)
        btn_kayit.clicked.connect(self.kayit_yap)
        layout.addWidget(btn_kayit, alignment=Qt.AlignCenter)

        btn_geri = QPushButton("Geri Dön")
        btn_geri.clicked.connect(lambda: self.merkezi_widget.setCurrentIndex(0))
        layout.addWidget(btn_geri, alignment=Qt.AlignCenter)

    def kayit_yap(self):
        k, s1, s2 = self.kayit_kadi.text(), self.kayit_s1.text(), self.kayit_s2.text()
        if not k or not s1:
            QMessageBox.warning(self, "Hata", "Alanlar boş bırakılamaz!")
            return
        if s1 != s2:
            QMessageBox.warning(self, "Hata", "Şifreler eşleşmiyor!")
            return

        try:
            conn = sqlite3.connect("bibliyoterapi.db")
            imlec = conn.cursor()
            imlec.execute("INSERT INTO kullanicilar (kullanici_adi, sifre) VALUES (?,?)", (k, s1))
            conn.commit()
            conn.close()
            QMessageBox.information(self, "Başarılı", "Kayıt başarıyla oluşturuldu!")
            self.merkezi_widget.setCurrentIndex(0)
        except sqlite3.IntegrityError:
            QMessageBox.critical(self, "Hata", "Bu kullanıcı adı zaten alınmış!")

    def ana_ekran_tasarimi(self):
        layout = QVBoxLayout(self.sayfa_ana)
        
        ust_bar = QHBoxLayout()
        ust_bar.addWidget(QLabel("<b>Bibliyoterapi Önerileri</b>", font=QFont("Arial", 14)))
        
        btn_okuma_listem = QPushButton("📚 Okuma Listem")
        btn_okuma_listem.clicked.connect(self.ekran_favorileri_ac)
        ust_bar.addWidget(btn_okuma_listem)

        btn_profilim = QPushButton("👤 Profilim")
        btn_profilim.clicked.connect(self.ekran_profili_ac)
        ust_bar.addWidget(btn_profilim)

        btn_cikis = QPushButton("Oturumu Kapat")
        btn_cikis.setStyleSheet("background-color: #E74C3C; color: white;")
        btn_cikis.clicked.connect(self.cikis_yap)
        ust_bar.addWidget(btn_cikis)
        layout.addLayout(ust_bar)

        duygu_lay = QHBoxLayout()
        duygular = {"Yalnızlık": 1, "Anlam": 2, "İlham": 3, "Huzur": 4, "Cesaret": 5}
        for isim, d_id in duygular.items():
            btn = QPushButton(isim)
            btn.clicked.connect(lambda ch, arg=d_id: self.listele(arg))
            duygu_lay.addWidget(btn)
        layout.addLayout(duygu_lay)

        self.kitap_listesi = QListWidget()
        self.kitap_listesi.setFont(QFont("Courier New", 11))
        self.kitap_listesi.itemDoubleClicked.connect(self.detay_ac)
        layout.addWidget(self.kitap_listesi)
        layout.addWidget(QLabel("<i>Detay, Notlar ve Listeye Ekleme için kitaba çift tıklayın.</i>"))

    def favoriler_tasarimi(self):
        layout = QVBoxLayout(self.sayfa_favoriler)
        baslik = QLabel("<b>Kişisel Okuma Listem</b>")
        baslik.setFont(QFont("Arial", 16))
        baslik.setAlignment(Qt.AlignCenter)
        layout.addWidget(baslik)

        self.favori_listesi = QListWidget()
        self.favori_listesi.setFont(QFont("Courier New", 11))
        self.favori_listesi.itemDoubleClicked.connect(self.detay_ac) 
        layout.addWidget(self.favori_listesi)

        btn_geri = QPushButton("Ana Sayfaya Dön")
        btn_geri.clicked.connect(lambda: self.merkezi_widget.setCurrentIndex(2))
        layout.addWidget(btn_geri)

    def ekran_favorileri_ac(self):
        self.favori_listesi.clear()
        conn = sqlite3.connect("bibliyoterapi.db")
        sorgu = """SELECT k.kitap_adi, k.yazar, k.puan 
                   FROM kitaplar k 
                   INNER JOIN favoriler f ON k.id = f.kitap_id 
                   WHERE f.kullanici_id = ?"""
        res = conn.execute(sorgu, (self.aktif_kullanici_id,)).fetchall()
        for k in res:
            yildiz = "⭐" * k[2]
            self.favori_listesi.addItem(f"{k[0]:<35} | {k[1]:<25} | {yildiz}")
        conn.close()
        self.merkezi_widget.setCurrentIndex(3)

    def profil_tasarimi(self):
        layout = QVBoxLayout(self.sayfa_profil)

        baslik = QLabel("<b>Profilim ve Duygu Durum Analizi</b>")
        baslik.setFont(QFont("Arial", 16))
        baslik.setAlignment(Qt.AlignCenter)
        layout.addWidget(baslik)
        
        self.lbl_stats = QLabel()
        self.lbl_stats.setAlignment(Qt.AlignCenter)
        self.lbl_stats.setFont(QFont("Arial", 11, QFont.Bold))
        self.lbl_stats.setStyleSheet("color: #2C3E50;")
        layout.addWidget(self.lbl_stats)

        grafik_grup = QGroupBox("Zaman İçindeki Duygu Değişim Eğrin (Okunan Kitaplara Göre)")
        grafik_grup.setStyleSheet("QGroupBox { font-weight: bold; border: 1px solid silver; border-radius: 5px; margin-top: 10px;} QGroupBox::title { subcontrol-origin: margin; left: 10px; }")
        grafik_lay = QVBoxLayout()
        self.cizgi_grafik = DuyguCizgiGrafigi()
        grafik_lay.addWidget(self.cizgi_grafik)
        grafik_grup.setLayout(grafik_lay)
        layout.addWidget(grafik_grup)

        btn_lay = QHBoxLayout()
        btn_profil_okunanlar = QPushButton("📖 Okuduğum Kitaplar")
        btn_profil_okunanlar.setStyleSheet("background-color: #3498DB; color: white; padding: 5px;")
        btn_profil_okunanlar.clicked.connect(self.profilde_okunanlari_listele)

        btn_profil_okuyacaklarim = QPushButton("📌 Okuyacaklarım")
        btn_profil_okuyacaklarim.setStyleSheet("background-color: #F39C12; color: white; padding: 5px;")
        btn_profil_okuyacaklarim.clicked.connect(self.profilde_favorileri_listele)

        btn_lay.addWidget(btn_profil_okunanlar)
        btn_lay.addWidget(btn_profil_okuyacaklarim)
        layout.addLayout(btn_lay)

        self.profil_listesi = QListWidget()
        self.profil_listesi.setFont(QFont("Courier New", 11))
        self.profil_listesi.itemDoubleClicked.connect(self.detay_ac)
        layout.addWidget(self.profil_listesi)

        alt_buton_lay = QHBoxLayout()
        btn_pdf = QPushButton("📄 PDF Raporu Çıktısı Al")
        btn_pdf.setStyleSheet("background-color: #9B59B6; color: white; font-weight: bold; padding: 8px;")
        btn_pdf.clicked.connect(self.pdf_rapor_al)
        
        btn_geri = QPushButton("Ana Sayfaya Dön")
        btn_geri.setStyleSheet("padding: 8px;")
        btn_geri.clicked.connect(lambda: self.merkezi_widget.setCurrentIndex(2))
        
        alt_buton_lay.addWidget(btn_pdf)
        alt_buton_lay.addWidget(btn_geri)
        layout.addLayout(alt_buton_lay)

    def ekran_profili_ac(self):
        conn = sqlite3.connect("bibliyoterapi.db")
        okunan_sayisi = conn.execute("SELECT COUNT(id) FROM okunanlar WHERE kullanici_id=?", (self.aktif_kullanici_id,)).fetchone()[0]
        fav_sayisi = conn.execute("SELECT COUNT(id) FROM favoriler WHERE kullanici_id=?", (self.aktif_kullanici_id,)).fetchone()[0]
        not_sayisi = conn.execute("SELECT COUNT(id) FROM terapi_notlari WHERE kullanici_id=?", (self.aktif_kullanici_id,)).fetchone()[0]
        
        istatistik_metni = f"📚 Okunan: {okunan_sayisi} | 📌 Listede: {fav_sayisi} | 📝 Terapi Notu: {not_sayisi}"
        self.lbl_stats.setText(istatistik_metni)
        
        sorgu = """
        SELECT k.duygu_id FROM kitaplar k 
        INNER JOIN okunanlar o ON k.id = o.kitap_id 
        WHERE o.kullanici_id = ? ORDER BY o.id ASC
        """
        duygu_verileri = conn.execute(sorgu, (self.aktif_kullanici_id,)).fetchall()
        conn.close()

        duygu_dizisi = [d[0] for d in duygu_verileri]
        if not duygu_dizisi:
            duygu_dizisi = [3]

        self.cizgi_grafik.verileri_guncelle(duygu_dizisi)

        self.profil_listesi.clear()
        self.merkezi_widget.setCurrentIndex(4)

    
    def pdf_rapor_al(self):
        try:
            conn = sqlite3.connect("bibliyoterapi.db")
            okunanlar = conn.execute("SELECT k.kitap_adi FROM kitaplar k INNER JOIN okunanlar o ON k.id = o.kitap_id WHERE o.kullanici_id = ?", (self.aktif_kullanici_id,)).fetchall()
            favoriler = conn.execute("SELECT k.kitap_adi FROM kitaplar k INNER JOIN favoriler f ON k.id = f.kitap_id WHERE f.kullanici_id = ?", (self.aktif_kullanici_id,)).fetchall()
            conn.close()

            
            grafik_resmi = self.cizgi_grafik.grab()
            
          
            ba = QByteArray()
            buf = QBuffer(ba)
            buf.open(QIODevice.WriteOnly)
            grafik_resmi.save(buf, "PNG")
            base64_data = ba.toBase64().data().decode()
            
            
            grafik_html = f"<img src='data:image/png;base64,{base64_data}' width='600'>"

            
            html_icerik = f"""
            <h1 style='color: #2C3E50; text-align: center;'>BİBLİYOTERAPİ SİSTEMİ</h1>
            <h2 style='text-align: center;'>Kullanıcı Gelişim Raporu</h2>
            <hr>
            <p><b>Kullanıcı Adı:</b> {self.aktif_kullanici_adi}</p>
            <p><b>Toplam Okunan Kitap Sayısı:</b> {len(okunanlar)}</p>
            <p><b>Okuma Listesindeki Kitap Sayısı:</b> {len(favoriler)}</p>
            <hr>
            
            <h3 style='text-align: center;'>Zaman İçindeki Duygu Değişim Eğrisi</h3>
            <div style='text-align: center;'>
                {grafik_html}
            </div>
            
            <hr>
            <h3>Okunan Kitaplar:</h3>
            <ul>
                {''.join([f"<li>{k[0]}</li>" for k in okunanlar]) if okunanlar else "<li>Henüz okunan kitap yok.</li>"}
            </ul>
            <h3>İleriye Dönük Okuma Listesi:</h3>
            <ul>
                {''.join([f"<li>{k[0]}</li>" for k in favoriler]) if favoriler else "<li>Liste boş.</li>"}
            </ul>
            <br><hr>
            <p style='text-align: center; color: gray;'><i>Bu belge Bibliyoterapi Görsel Programlama Otomasyonu tarafından otomatik üretilmiştir.</i></p>
            """

            yazici = QPrinter(QPrinter.HighResolution)
            yazici.setOutputFormat(QPrinter.PdfFormat)
            yazici.setOutputFileName("Bibliyoterapi_Raporum.pdf")
            
            belge = QTextDocument()
            belge.setHtml(html_icerik)
            belge.print_(yazici)
            
            QMessageBox.information(self, "Başarılı", "Raporunuz (Grafik İçerikli) 'Bibliyoterapi_Raporum.pdf' adıyla proje klasörüne başarıyla kaydedildi!")
        except Exception as e:
            QMessageBox.critical(self, "Hata", f"PDF oluşturulurken bir hata meydana geldi:\n{str(e)}")

    def profilde_okunanlari_listele(self):
        self.profil_listesi.clear()
        conn = sqlite3.connect("bibliyoterapi.db")
        sorgu = "SELECT k.kitap_adi, k.yazar, k.puan FROM kitaplar k INNER JOIN okunanlar o ON k.id = o.kitap_id WHERE o.kullanici_id = ?"
        res = conn.execute(sorgu, (self.aktif_kullanici_id,)).fetchall()
        for k in res:
            yildiz = "⭐" * k[2]
            self.profil_listesi.addItem(f"{k[0]:<35} | {k[1]:<25} | {yildiz}")
        conn.close()

    def profilde_favorileri_listele(self):
        self.profil_listesi.clear()
        conn = sqlite3.connect("bibliyoterapi.db")
        sorgu = "SELECT k.kitap_adi, k.yazar, k.puan FROM kitaplar k INNER JOIN favoriler f ON k.id = f.kitap_id WHERE f.kullanici_id = ?"
        res = conn.execute(sorgu, (self.aktif_kullanici_id,)).fetchall()
        for k in res:
            yildiz = "⭐" * k[2]
            self.profil_listesi.addItem(f"{k[0]:<35} | {k[1]:<25} | {yildiz}")
        conn.close()

    def cikis_yap(self):
        self.aktif_kullanici_id = None 
        self.aktif_kullanici_adi = None
        self.kitap_listesi.clear()
        self.merkezi_widget.setCurrentIndex(0)

    def listele(self, d_id):
        self.kitap_listesi.clear()
        conn = sqlite3.connect("bibliyoterapi.db")
        res = conn.execute("SELECT kitap_adi, yazar, puan FROM kitaplar WHERE duygu_id=?", (d_id,)).fetchall()
        for k in res:
            yildiz = "⭐" * k[2]
            self.kitap_listesi.addItem(f"{k[0]:<35} | {k[1]:<25} | {yildiz}")
        conn.close()

    def detay_ac(self, item):
        k_adi = item.text().split('|')[0].strip()
        conn = sqlite3.connect("bibliyoterapi.db")
        res = conn.execute("SELECT id, kitap_adi, yazar, puan, yayin_yili, sayfa_sayisi, ozet, alinti FROM kitaplar WHERE kitap_adi=?", (k_adi,)).fetchone()
        conn.close()
        
        if res:
            DetayPaneli(res, self.aktif_kullanici_id).exec_()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    pencere = BibliyoterapiApp()
    pencere.show()
    sys.exit(app.exec_())