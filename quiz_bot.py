import requests
import random
import html

def api_quiz_baslat():
    print("🌐 İnternetten rastgele yazılım soruları çekiliyor, beklemede kal...\n")
    
    url = "https://opentdb.com/api.php?amount=5&category=18&type=multiple"
    
    try:
        response = requests.get(url)
        veri = response.json()
        
        if veri["response_code"] != 0:
            print("❌ Sorular çekilirken bir hata oluştu.")
            return
            
        ham_sorular = veri["results"]
        
    except Exception as e:
        print(f"❌ İnternet bağlantısında veya API'de sorun var: {e}")
        return

    puan = 0
    yanlis_yapilanlar = []
    harfler = ["A", "B", "C", "D"]

    print("=" * 50)
    print("🚀 API DESTEKLİ RASTGELE YAZILIM TESTİ BAŞLIYOR! 🚀")
    print("=" * 50)

    for index, soru_verisi in enumerate(ham_sorular):
        soru_metni = html.unescape(soru_verisi["question"])
        dogru_cevap = html.unescape(soru_verisi["correct_answer"])
        yanlis_cevaplar = [html.unescape(c) for c in soru_verisi["incorrect_answers"]]

        tum_secenekler = yanlis_cevaplar + [dogru_cevap]
        random.shuffle(tum_secenekler)

        print(f"\nSoru {index + 1}: {soru_metni}")
        
        dogru_harf = ""
        for i, secenek in enumerate(tum_secenekler):
            print(f"{harfler[i]}) {secenek}")
            if secenek == dogru_cevap:
                dogru_harf = harfler[i]
        
        cevap = input("Cevabın (A/B/C/D): ").strip().upper()

        if cevap == dogru_harf:
            print("✅ Doğru! +10 Puan")
            puan += 10
        else:
            print(f"❌ Yanlış! Doğru cevap '{dogru_harf}' seçeneğiydi ({dogru_cevap}).")
            
            yanlis_yapilanlar.append({
                "soru": soru_metni,
                "cevap": dogru_cevap,
            })

    print("\n" + "=" * 50)
    print(f"🏆 Oyun Bitti! Toplam Puanın: {puan}/{len(ham_sorular)*10}")
    print("=" * 50)

    if yanlis_yapilanlar:
        dosya_adi = "tekrar_edilmesi_gerekenler.txt"
        with open(dosya_adi, "a", encoding="utf-8") as dosya:
            dosya.write("\n--- YENİ ÇALIŞMA OTURUMU ---\n\n")
            for y in yanlis_yapilanlar:
                dosya.write(f"Soru: {y['soru']}\n")
                dosya.write(f"Doğru Cevap: {y['cevap']}\n")
                dosya.write("-" * 30 + "\n")
        print(f"📂 Bilemediğin sorular '{dosya_adi}' dosyasına eklendi.")
    else:
        print("🌟 Kusursuz! Dosyaya kaydedilecek bir şey yok.")

if __name__ == "__main__":
    api_quiz_baslat()