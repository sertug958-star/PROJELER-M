#English word quiz
import random
import difflib
import time
def add(ad):
    return str(input(ad))
def x(prompt):
    return int(input(prompt))
def normalize(text):
    text = text.lower().strip()
    text = text.replace("ı", "i")
    text = text.replace("İ", "i")
    text = text.replace("ş", "s")
    text = text.replace("ç", "c")
    text = text.replace("ğ", "g")
    text = text.replace("ö", "o")
    text = text.replace("ü", "u")
    return text
kelimeler = {"Essential":"gerekli","Blast":"patlama","Directly":"doğrudan","Lonely":"yalnız","Resist":"direnmek",
"Wimp":"korkak","Rebellion" : "isyan","Tingling":"karıncalanma","Bring" : "getirmek","Attention":"dikkat",
"Execut":"idam","Carry":"taşımak","Forward": "ileri","Region":"bölge","Predict":"tahmin etme","Rise":"yükselme",
"Cheap":"ucuz","Suddenly":"aniden","Disrupt":"bozmak","Coat":"Ceket","Sensation":"his","Strugle":"Mücadele"}
top_kel = len(kelimeler)
secilen_kelimeler = []
print("quize hoş geldiniz ")
print("bu quizde 22 tane ingilizce kelime bulunur kelimelerin zorluk sıralaması karışıktır")
while True:
    try:
        xh = x("kaç tane kelime bilmek istiyorsunuz: ")
        if xh <= 0:
            print("pozitif tam sayı gir")
            continue
        elif xh > top_kel:
            print(f"en fazla  {top_kel} kadar kelime seçebilirsiniz:")
            continue
        break
    except ValueError:
        print("sayı girmelisiniz")
Drlar = 0
Ynlslar = 0
for i in range(1,xh + 1):
    while True:
        pc_secim = random.choice(list(kelimeler.keys()))
        if pc_secim not in secilen_kelimeler:
            secilen_kelimeler.append(pc_secim)
            break
    print("---Kelime---")
    time.sleep(0.8)
    print(pc_secim)
    kul_cev = add("cevabınız: ").lower()
    oran = difflib.SequenceMatcher(
        None,
        normalize(kul_cev),
        normalize(kelimeler[pc_secim])
    ).ratio()
    if normalize(kul_cev) == normalize(kelimeler[pc_secim])or oran >= 0.85:
        print("doğru bildiniz")
        Drlar += 1
    else:
        print("yanlış cevap")
        print(f"doğrusu =  {kelimeler[pc_secim]}")
        Ynlslar += 1
print(f"oyun bitti doğru sayınız == {Drlar}")
print(f"yanlış sayınız == {Ynlslar}")

#Level Control
bas_oran = (Drlar / xh) * 100
print(f"başarı oranınız:  %{bas_oran}")
if bas_oran >= 90:
    print("üstün başarı  Level = +++")
elif bas_oran >= 75:
    print("yüksek başarı Level = ++")
elif bas_oran >= 60:
    print("ortalama üstü Level = +")
else:
    print("ortalama Level = -")
print(f"{xh} kelimeden {Drlar} tanesini doğru bildiniz")
