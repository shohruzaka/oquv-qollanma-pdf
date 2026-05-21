![](https://www.notion.so/icons/font_green.svg)

# C++ da matnlar bilan ishlash. String kutubxonasi metodlari.

## Satrlarga kirish

Dasturlashda matnli ma'lumotlar (ismlar, manzillar, xabarlar) bilan ishlash eng ko'p uchraydigan vazifalardan biridir. C++ tilida buni amalga oshirishning ikkita asosiy yo‘li bor.

### 1.1. C-style string va C++ `std::string`

C++ tili C tilining davomchisi bo‘lgani uchun, unda hali ham eski uslubdagi matnlar ishlatiladi. Lekin zamonaviy dasturlashda `std::string` klassi mutloq yetakchidir.

  * **C-style string:** Bu shunchaki belgilar massivi (`char` array). Uning oxiri har doim maxfiy `\0` (null-terminator) belgisi bilan tugaydi.

    * _Kamchiligi:_ Hajmi chegaralangan, xotira bilan ishlash xavfli, matnlarni qo‘shish yoki solishtirish uchun qo‘shimcha funksiyalar (`strcpy`, `strlen`) kerak.




  * **C++**`**std::string**`**:** Bu maxsus klass bo‘lib, u massivni o‘z ichiga oladi, lekin uni boshqarishni to‘liq avtomatlashtiradi.

    * _Afzalligi:_ Hajmi dinamik ravishda o‘zgaradi, xavfsiz va juda ko‘p tayyor metodlarga ega.




### 1.2. Nega `std::string` ni tanlashimiz kerak?

Talabalarga tushuntirishda quyidagi qiyosni keltirish mumkin:

> **C-style string** — bu qo‘lda yasalgan oddiy qog‘oz quti. Agar unga sig‘maydigan narsa solmoqchi bo‘lsangiz, quti yirtilib ketadi (Buffer Overflow).  
> **std::string** — bu "sehrli" sumka. Ichiga qancha narsa solsangiz, u o‘zi shuncha kengayaveradi.

**Asosiy farqlar jadvali:**

**Xususiyat**| **C-style String (char[])**| **C++ std::string**  
---|---|---  
  
**Turi**|  Belgilar massivi| Klass (Obyekt)  
  
**Hajmi**|  Oldindan belgilangan (Statik)| Dinamik (O'zi o'zgaradi)  
  
**Birlashtirish**| `strcat()` funksiyasi kerak| Shunchaki `+` operatori  
  
**Xotira xavfsizligi**|  Past (Xato qilish oson)| Yuqori (Avtomatlashgan)  
  
### 1.3. Xotira bilan ishlash (Dinamik xotira)

`std::string` ning eng katta siri shundaki, u matnni **Heap** (dinamik xotira) qismida saqlaydi.

  * Agar siz matnga yangi so‘z qo‘shsangiz va u joyga sig‘masa, `std::string` avtomatik ravishda xotiradan kattaroq joy ajratadi, eski matnni ko‘chiradi va bo‘sh joyni kengaytiradi.



  * Dasturchi sifatida siz "xotira yetadimi?" deb qayg‘urmaysiz.



### 1.4. Kutubxonani ulash va ishni boshlash

C++ da matnlar bilan ishlash uchun `#include <string>` sarlavha faylini ulashimiz shart. Shuningdek, u `std` nomlar fazosida joylashgan.

**Eng oddiy namuna:**
    
    
    #include <iostream>
    #include <string> // Satrlar bilan ishlash kutubxonasi
    
    using namespace std;
    
    int main() {
        string salom = "Assalomu alaykum";
        string ism = "Aziz";
        
        // Matnlarni birlashtirish (Concatenation)
        string natija = salom + ", " + ism + "!";
        
        cout << natija << endl; 
        return 0;
    }

💡

`std::string` — bu matnlar ustida amallar bajarishni osonlashtiruvchi kuchli vosita. U xotirani boshqarishni o‘z zimmasiga oladi va bizga faqat natija bilan ishlash imkonini beradi.

* * *

## Satrlarni yaratish va kiritish-chiqarish

### 2.1. Satrlarni yaratish (Initsializatsiya)

C++ da `std::string` obyektini yaratishning bir necha usuli bor. Bu usullar dasturning turli joylarida qulaylik yaratadi:

  * **Bo‘sh satr:** `string s1;` — hozircha ichi bo‘sh.



  * **Qiymat bilan:** `string s2 = "Salom";` — eng ko‘p ishlatiladigan usul.



  * **Konstruktor orqali:** `string s3("Dunyo");` — bevosita qiymat berish.



  * **Nusxa olish:** `string s4 = s2;` — bitta satrni ikkinchisiga nusxalash.



  * **Takrorlanuvchi belgilar:** `string s5(5, 'A');` — natija: `"AAAAA"`. (Juda foydali usul!)



### 2.2. Kiritish va chiqarish (Input/Output)

Mana shu joyda ko‘plab talabalar xatoga yo‘l qo‘yishadi. Satrni foydalanuvchidan o‘qib olishning ikki xil usuli bor:

### A) `cin >>` operatori

Bu usul satrni faqat **birinchi bo‘shliqqa (probel)** gacha o‘qiydi.
    
    
    string ism;
    cout << "To'liq ismingizni kiriting: ";
    cin >> ism; 
    // Agar "Ali Valiyev" deb yozsangiz, 'ism' o'zgaruvchisiga faqat "Ali" yuklanadi.

### B) `getline()` funksiyasi

Agar sizga butun bir gapni (probellari bilan) o‘qib olish kerak bo‘lsa, `getline()` dan foydalanasiz.
    
    
    string toliqIsm;
    cout << "To'liq ismingizni kiriting: ";
    getline(cin, toliqIsm); 
    // "Ali Valiyev" yozsangiz, hammasini o'qiydi.

![](https://www.notion.so/icons/gem_blue.svg)

**Maslahat:** Agar siz `cin >>` dan keyin darrov `getline()` ishlatmoqchi bo‘lsangiz, oraliqda `cin.ignore();` funksiyasini chaqirib qo‘yishingiz shart. Aks holda, `getline()` oldingi kiritishdan qolgan "Enter" belgisini o‘qib oladi va foydalanuvchidan hech narsa so‘ramay o‘tib ketadi.

### 2.3. Satrlarni birlashtirish (Concatenation)

C++ da satrlarni ulash (qo‘shish) juda oson. Buning uchun `+` yoki `+=` operatorlari ishlatiladi.

C++

`string s1 = "Dasturlash";  
string s2 = " kursi";  
  
string jami = s1 + s2; // "Dasturlash kursi"  
s1 += " markazi"; // "Dasturlash markazi"`

**Muhim qoida:** Siz ikkita "oddiy matn"ni (literrallarni) `+` bilan qo‘sha olmaysiz. Kamida bittasi `string` turidagi o‘zgaruvchi bo‘lishi kerak.

  * `string s = "A" + "B";` — **Xato!**



  * `string s = s1 + "B";` — **To‘g‘ri.**



* * *

## O‘lcham va Sig‘im (Capacity) metodlari

C++ da satrlar bilan ishlashda ikki xil tushunchani bir-biridan ajratib olish juda muhim: satrning **haqiqiy uzunligi** va unga xotiradan **ajratilgan joy**.

### 3.1. `size()` va `length()`: Uzunlikni aniqlash

Bu ikki metod mutlaqo bir xil vazifani bajaradi — satrdagi belgilar sonini qaytaradi.

  * **Sintaksis:** `s.size()` yoki `s.length()`



  * **Qaytarish turi:** `size_t` (musbat butun son).


    
    
    string s = "Salom";
    cout << s.size();   // 5
    cout << s.length(); // 5

**Nega ikkita?** `length()` — bu satr tushunchasiga mos keladigan nom, `size()` esa C++ dagi barcha konteynerlar (vector, list va h.k.) uchun umumiy standart nomdir.

### **3.2.**`**capacity()**`**va**`**max_size()**`

Mana bu joyda satrning "kapoti ostidagi" sirlar boshlanadi:  
• `**capacity()**`: Satrga xotiradan hozircha ajratilgan umumiy joy. Bu har doim `size()` dan katta yoki unga teng bo'ladi _size_ ≤ _capacity_. Satrga yangi belgilar qo'shganingizda, u har safar xotiradan yangi joy so'ramaydi, balki zaxiradagi joydan foydalanadi.  
• `**max_size()**`: Tizim va operatsion xotira imkoniyatiga qarab, satr nazariy jihatdan yetishi mumkin bo'lgan maksimal uzunlik.

### 3.3. `empty()` va `clear()`

  * `**empty()**`: Satr bo'sh bo'lsa `true`, aks holda `false` qaytaradi. `s.size() == 0` deb yozishdan ko'ra tezroq va tushunarliroq ishlaydi.



  * `**clear()**`: Satr ichidagi barcha belgilarni o'chirib tashlaydi. Satr hajmi (`size`) 0 ga tushadi, lekin uning xotiradagi joyi (`capacity`) o'zgarmasdan qolishi mumkin.



### 3.4. `resize()` va `shrink_to_fit()`

  * `**resize(n)**`: Satr hajmini `n` belgiga o'zgartiradi.

    * Agar yangi o'lcham kichik bo'lsa, ortiqcha belgilar kesib tashlanadi.

    * Agar katta bo'lsa, bo'sh joylar yoki berilgan belgi bilan to'ldiriladi.




  * `**shrink_to_fit()**`: Satrning sig'imini (`capacity`) uning hajmi (`size`) bilan tenglashtiradi. Ortib qolgan zaxira xotirani tizimga qaytarib beradi.



**Amaliy misol:**
    
    
    string s = "C++";
    cout << "Size: " << s.size() << endl;          // 3
    cout << "Capacity: " << s.capacity() << endl;  // Odatda 15 yoki 31 (kompilyatorga bog'liq)
    
    s.clear();
    if (s.empty()) {
        cout << "Satr bo'shatildi!" << endl;
    }
    
    s = "Dasturlash";
    s.resize(6);
    cout << s << endl; // "Dastur" (qolgan qismi kesildi)

* * *

## Elementlarga murojaat (Access)

Satr bu — belgilar ketma-ketligi. Demak, biz uning ichidagi har bir harfga alohida murojaat qila olishimiz kerak. C++ da bunga bir necha yo'l bilan erishish mumkin.

### 4.1. `operator[]` va `at()`: Qaysi biri yaxshi?

Eng ko'p ishlatiladigan usul — bu massivlar kabi kvadrat qavslar `[]` dan foydalanish. Biroq, professional dasturlashda `at()` metodining ham o'z o'rni bor.

**Metod**| **Tavsifi**| **Xavfsizlik darajasi**  
---|---|---  
  
`**s[i]**`|  To'g'ridan-to'g'ri indeks orqali murojaat.| **Past.** Agar noto'g'ri indeks (masalan, -1) bersangiz, dastur "portlashi" yoki kutilmagan natija berishi mumkin.  
  
`**s.at(i)**`|  Metod orqali murojaat.| **Yuqori.** Agar indeks satr chegarasidan chiqib ketsa, dastur xato (`exception`) beradi va uni ushlab qolish imkoni bo'ladi.  
  
**Misol:**
    
    
    string s = "Dastur";
    cout << s[0] << endl;    // 'D'
    cout << s.at(1) << endl; // 'a'
    
    // s[10] = 'X';    // Xavfli: xotiraning begonalar qismiga yozib yuborishi mumkin
    // s.at(10) = 'X'; // Xavfsiz: "out_of_range" xatosini beradi

### 4.2. `front()` va `back()` (C++11)

Bular satrning eng birinchi va eng oxirgi harfiga tezkor yetib borish uchun "shirin" metodlardir. `s[0]` yoki `s[s.size()-1]` deb yozishdan ko'ra tushunarliroq.

  * `**s.front()**`: Birinchi harfni qaytaradi.



  * `**s.back()**`: Oxirgi harfni qaytaradi.


    
    
    string s = "Learning";
    s.front() = 'l'; // "learning"
    s.back() = '!';  // "learnin!"

### 4.3. `c_str()` va `data()`: "Eski maktab" bilan aloqa

Ba'zan siz C++ ning zamonaviy `string`idan foydalanasiz-u, lekin qaysidir eski kutubxona yoki funksiya (masalan, `printf` yoki fayllar bilan ishlovchi eski funksiyalar) faqat C-style (`char*`) matnni qabul qiladi.

  * `**s.c_str()**`: Satrni oxiri `\0` bilan tugaydigan o'zgarmas `const char*` massiviga aylantiradi.



  * `**s.data()**`: C++17 dan boshlab `c_str()` bilan deyarli bir xil vazifani bajaradi.


    
    
    string s = "Salom";
    const char* c_matn = s.c_str(); 
    // Endi c_matn dan eski C funksiyalarida foydalanish mumkin.

### 4.4. Satr ichida aylanish (Iteratsiya)

Satrning har bir harfini o'zgartirish yoki tekshirish uchun `for` tsiklidan foydalanishning eng zamonaviy usuli (Range-based for loop):
    
    
    string s = "abc";
    for (char &harf : s) {
        harf = toupper(harf); // Har bir harfni katta qiladi
    }
    cout << s; // "ABC"

* * *

## Satrni tahrirlash (Modifiers)

### 5.1. `push_back()` va `pop_back()` (Harfma-harf ishlash)

Agar sizga matnning oxiriga bittagina **belgi (char)** qo'shish yoki oxirgi belgini o'chirib tashlash kerak bo'lsa, bu metodlar juda tez ishlaydi. Ular xuddi `std::vector` dagi kabi mantiqda ishlaydi.

  * `**push_back(char)**`: Matn oxiriga bitta belgi yopishtiradi.



  * `**pop_back()**`: Matnning eng oxirgi belgisini o'chiradi (hech narsa qaytarmaydi).


    
    
    string s = "Salom";
    s.push_back('!'); // Natija: "Salom!"
    s.pop_back();     // Natija: "Salom" (Undov belgisi o'chdi)

> `push_back` faqat bitta belgi (`'A'`) qabul qiladi, matn (`"A"`) emas.

### 5.2. `append()`: Matnni uzaytirish

Biz 2-bobda matnlarni qo'shish uchun `+=` operatorini ko'rgan edik. `append()` ham xuddi shu ishni bajaradi, lekin u ko'proq imkoniyatlarga ega.

Masalan, siz boshqa matnning faqat ma'lum bir qismini yoki bir xil belgini bir necha marta qo'shmoqchi bo'lsangiz:
    
    
    string s = "C++ ";
    string qoshimcha = "juda qiziq til!";
    
    // Oddiy qo'shish (+= bilan bir xil)
    s.append("dasturlash "); // "C++ dasturlash "
    
    // Boshqa matnning faqat bir qismini qo'shish (boshlanish indeksi, uzunligi)
    s.append(qoshimcha, 0, 10); // "C++ dasturlash juda qiziq"
    
    // Belgini takrorlab qo'shish (soni, belgi)
    s.append(3, '!'); // "C++ dasturlash juda qiziq!!!"

### 5.3. `insert()` va `erase()`

Bu ikki metod yordamida siz matnning **istalgan joyiga** aralashishingiz mumkin.

  * `**insert(index, matn)**`: Berilgan `index` (joylashuv) dan boshlab yangi matnni qistirib qo'yadi. Asosiy matnning qolgan qismi o'ngga suriladi.



  * `**erase(index, uzunlik)**`: Berilgan `index` dan boshlab, ko'rsatilgan `uzunlik` dagi belgilarni o'chirib tashlaydi.



**Amaliy misol:**

Tasavvur qiling, bizda talabaning ism-sharifi bor, lekin u yerda xato ketgan.
    
    
    string ism = "Aliyev Valiyev";
    
    // 1. O'rtasiga ism qo'shamiz
    ism.insert(7, "Vali "); 
    cout << ism << endl; // Natija: "Aliyev Vali Valiyev"
    
    // 2. Ortiqcha "Valiyev" ni o'chirib tashlaymiz
    // 12-indeksdan boshlab 7 ta belgini o'chiramiz
    ism.erase(12, 7);
    cout << ism << endl; // Natija: "Aliyev Vali"

### 5.4. `replace()`: Almashtirish san'ati

Agar siz matnning bir qismini o'chirib, o'rniga darhol boshqa narsa yozmoqchi bo'lsangiz, `erase` va `insert` ni alohida ishlatib o'tirmasdan, bitta `replace()` dan foydalanish qulayroq.

  * **Sintaksis:** `replace(boshlash_indeksi, o'chiriladigan_uzunlik, yangi_matn)`


    
    
    string gap = "C++ bu qiyin til.";
    
    // 7-indeksdan boshlab ("qiyin" so'zi), 5 ta belgini o'chirib,
    // o'rniga "kuchli" so'zini qo'yamiz.
    gap.replace(7, 5, "kuchli");
    
    cout << gap << endl; // Natija: "C++ bu kuchli til."

* * *

## Qidiruv va Kesib olish (Operations)

Dasturlashda matn ichidan kerakli ma'lumotni qidirib topish eng ko'p bajariladigan amallardan biridir. Tasavvur qiling, sizda yuzlab talabalarning elektron pochta manzillari ro'yxati bor va siz faqat ma'lum bir domeniga (masalan, `@gmail.com`) ega bo'lganlarini ajratib olmoqchisiz. Buning uchun bizga qidiruv va kesib olish metodlari yordam beradi.

### 6.1. `find()` va yashirin qahramon — `string::npos`

`find()` metodi matn ichidan berilgan so'z yoki belgini qidiradi va uning **birinchi uchragan indeksini** qaytaradi.

  * **Sintaksis:** `s.find("izlanayotgan_soz")`



**Eng muhim qoida:** Agar qidirilayotgan so'z matn ichida umuman yo'q bo'lsa nima bo'ladi? U `-1` qaytarmaydi! Buning o'rniga u C++ dagi maxsus o'zgarmas qiymat — `**string::npos**` ni qaytaradi (bu odatda kompyuter xotirasidagi eng katta musbat sondir).
    
    
    #include <iostream>
    #include <string>
    using namespace std;
    
    int main() {
        string matn = "C++ dasturlash tili juda qiziqarli";
        
        // "dasturlash" so'zi qaysi indeksdan boshlanishini topamiz
        size_t joylashuv = matn.find("dasturlash");
        
        if (joylashuv != string::npos) {
            cout << "So'z topildi! Indeksi: " << joylashuv << endl; // Natija: 4
        } else {
            cout << "So'z topilmadi!" << endl;
        }
        
        return 0;
    }

### 6.2. `rfind()`: Teskari qidiruv

Agar `find()` matnni boshidan (chapdan) o'qishni boshlasa, `rfind()` (reverse find) matnning **oxiridan (o 'ngdan) boshlab** qidiradi. Bu, masalan, faylning kengaytmasini (nuqtadan keyingi qismini) topishda juda qo'l keladi.
    
    
    string fayl = "talabalar_royxati.docx.pdf";
    size_t oxirgi_nuqta = fayl.rfind('.');
    // Bu yerda indeks birinchi nuqtani emas, eng oxirgi nuqtani ko'rsatadi.

### 6.3. `find_first_of()` va `find_last_of()`

Bu metodlar `find()` dan farq qiladi. Ular butun boshli so'zni emas, balki **berilgan belgilar to 'plamidan ixtiyoriy bittasini** qidiradi.

Masalan, matndagi birinchi raqamni topmoqchisiz:
    
    
    string parol = "Passw0rd123";
    // '0' dan '9' gacha bo'lgan ixtiyoriy raqamni qidiradi
    size_t birinchi_raqam = parol.find_first_of("0123456789");
    
    if (birinchi_raqam != string::npos) {
        cout << "Birinchi raqam shu indeksda: " << birinchi_raqam << endl; // Natija: 5 (ya'ni '0' belgisi)
    }

### 6.4. `substr()`: Matndan nusxa kesib olish (Substring)

Bu metod matnning ichidan faqat o'zimizga kerakli qismini "kesib olib", yangi matn sifatida qaytaradi. Asosiy matnning o'zi o'zgarmaydi.

  * **Sintaksis:** `s.substr(boshlash_indeksi, uzunlik)`



  * Agar `uzunlik` berilmasa, ko'rsatilgan indeksdan boshlab to matn oxirigacha kesib oladi.



**Amaliy misol: Elektron pochtadan logini ajratib olish**  
Tasavvur qilaylik, talabaning pochtasi berilgan va biz unga qarab murojaat qilish uchun `@` belgisigacha bo'lgan ismini ajratib olishimiz kerak.
    
    
    string email = "ali.valiyev@university.uz";
    
    // 1. Avval '@' belgisining o'rnini topamiz
    size_t kuchukcha = email.find('@');
    
    if (kuchukcha != string::npos) {
        // 2. 0-indeksdan boshlab, '@' belgisigacha bo'lgan qismni kesib olamiz
        string login = email.substr(0, kuchukcha);
        
        // 3. '@' dan keyingi domen qismini kesib olamiz (uzunlik bermasak, oxirigacha oladi)
        string domen = email.substr(kuchukcha + 1);
        
        cout << "Talaba logini: " << login << endl; // ali.valiyev
        cout << "Universitet domeni: " << domen << endl; // university.uz
    }

* * *

## Taqqoslash va Konvertatsiya (Conversion)

Dasturlashda ko'pincha matnlarni alifbo tartibida saralash (masalan, talabalar ro'yxatini shakllantirish) yoki fayldan o'qilgan matnli raqamlarni (masalan, "123") haqiqiy matematik hisob-kitoblar uchun sonlarga aylantirishga to'g'ri keladi. Bu bobda biz aynan shu jarayonlarni ko'rib chiqamiz.

### 7.1. Matnlarni taqqoslash: `compare()` vs Operatorlar

C++ da ikkita satrni teng yoki teng emasligini tekshirish uchun oddiy `==` va `!=` operatorlaridan foydalanish mumkin. Shuningdek, `<` va `>` operatorlari orqali ularni alifbo bo'yicha solishtirish ham mukammal ishlaydi.

Lekin, `compare()` metodi bizga ko'proq nazorat va batafsil ma'lumot beradi. U ikkita matnni belgi-ba-belgi (ASCII kodlari asosida) solishtiradi.

  * **Sintaksis:** `s1.compare(s2)`



  * **Qaytaradigan natijalari:**

    * `0`: Ikkala matn aynan bir xil.

    * `< 0` (manfiy son): `s1` alifboda `s2` dan **oldin** keladi.

    * `> 0` (musbat son): `s1` alifboda `s2` dan **keyin** keladi.




**Amaliy misol: Talabalarni saralash mantig 'i**
    
    
    #include <iostream>
    #include <string>
    using namespace std;
    
    int main() {
        string ism1 = "Aliyev";
        string ism2 = "Valiyev";
    
        int natija = ism1.compare(ism2);
    
        if (natija == 0) {
            cout << "Ismlar bir xil." << endl;
        } else if (natija < 0) {
            cout << ism1 << " ro'yxatda " << ism2 << " dan oldin turadi." << endl;
        } else {
            cout << ism1 << " ro'yxatda " << ism2 << " dan keyin turadi." << endl;
        }
        // Natija: Aliyev ro'yxatda Valiyev dan oldin turadi.
    
        return 0;
    }

_Qo 'shimcha qulaylik:_ `compare()` yordamida matnning faqat ma'lum bir qismini boshqa matn bilan solishtirish ham mumkin: `s1.compare(boshlash_indeksi, uzunlik, s2)`.

### 7.2. Sonlarni matnga aylantirish: `to_string()`

Dastur interfeysida foydalanuvchiga qandaydir ma'lumotni chiqarmoqchi bo'lsangiz (masalan, "Sizning balingiz: 85"), raqamni matnga qo'shish kerak bo'ladi. Eski C tilida bu biroz mashaqqatli edi, lekin C++11 standartidan boshlab bu juda osonlashdi.

  * **Sintaksis:** `to_string(son)` (U butun va o'nli kasr sonlarni qabul qila oladi).


    
    
    int yosh = 20;
    double baho = 4.5;
    
    string malumot = "Talaba yoshi: " + to_string(yosh) + ", O'rtacha bali: " + to_string(baho);
    cout << malumot << endl; 
    // Natija: Talaba yoshi: 20, O'rtacha bali: 4.500000

### 7.3. Matnni songa aylantirish (Parsing)

Tasavvur qiling, sizga universitet ma'lumotlar bazasidan fayl kelib tushdi. Fayl ichida talabalarning ID raqamlari matn ko'rinishida yozilgan: `"2026105"`. Bu ID ustida arifmetik amal bajarish uchun uni haqiqiy butun songa (`int` yoki `long`) aylantirish kerak.

Buning uchun C++ da maxsus funksiyalar guruhi mavjud:

  * `**stoi()**` (String TO Integer): Matnni `int` ga o'tkazadi.



  * `**stod()**` (String TO Double): Matnni `double` (kasr son) ga o'tkazadi.



  * `**stoll()**` (String TO Long Long): Juda katta sonlar uchun.



**Amaliy misol:**
    
    
    string matn_son = "150";
    string matn_kasr = "3.1415";
    
    int butun_son = stoi(matn_son);       // 150
    double kasr_son = stod(matn_kasr);    // 3.1415
    
    // Endi bemalol arifmetik amallar bajarish mumkin:
    int jami = butun_son + 50;            // 200

![](https://www.notion.so/icons/gem_blue.svg)

**Xavfsizlik qoidasi (Best Practice):**  
Agar foydalanuvchi adashib son o'rniga harf kiritib yuborsa (`string s = "salom"; int x = stoi(s);`), dastur `invalid_argument` xatoligini (exception) berib, qulab tushadi. Professional dasturlarda bunday holatlarni `try-catch` bloki yordamida nazoratga olish tavsiya etiladi.
