% C++ Dasturlash Tili: Nazariyadan Amaliyotgacha
% O'quv Qo'llanma

\newpage

![](https://www.notion.so/icons/branch-fork_green.svg)

# Murakkab tiplar(Struct va Enum). Ma’lumotlarni guruhlash.

## Nima uchun bizga murakkab tiplar kerak?

Dasturlashni endi boshlaganlar odatda oddiy (primitiv) ma'lumot tiplari bilan ishlashadi: `int` (butun son), `double` (kasr son), `string` (matn). Lekin real loyihalarda ma'lumotlar kamdan-kam holda yakka holda yuradi. Ular doim qandaydir mantiqiy butunlikning bir qismi bo'ladi.

### 1.1. Ma'lumotlarni tarqoqlikdan qutqarish (Muammo)

Tasavvur qiling, biz universitet talabalari uchun **onlayn dasturlash olimpiadasi platformasini** yaratyapmiz. Har bir ishtirokchi haqida quyidagi ma'lumotlarni saqlashimiz kerak:

  1. Ism-sharifi (`string`)



  2. To'g'ri ishlagan masalalari soni (`int`)



  3. Sarflagan umumiy vaqti (`double`)



Agar bizda bitta ishtirokchi bo'lsa, muammo yo'q. Lekin ishtirokchilar 100 ta bo'lsa, buni qanday saqlaymiz?

**Noto 'g'ri (eski) yondashuv — Parallel massivlar:**
    
    
    string ismlar[100];
    int ishlaganMasalalari[100];
    double sarflaganVaqti[100];

### 1.2. Ma'lumotlarni guruhlash falsafasi (Yechim)

Aynan shu muammoni hal qilish uchun C++ bizga **O 'zimizning shaxsiy ma'lumot tipimizni** yaratish imkonini beradi. Biz tarqoq ma'lumotlarni bitta mantiqiy "quti"ga joylaymiz va unga umumiy nom beramiz.

Bu nafaqat kodni tartibli qiladi, balki inson miyasi ma'lumotlarni qanday qabul qilsa, dastur ham xuddi shunday ishlashini ta'minlaydi.

* * *

## `struct` (Struktura) asoslari

C++ tilida ma'lumotlarni guruhlash uchun `struct` (structure — tuzilma) kalit so'zidan foydalaniladi.

### 2.1. E'lon qilish (Sintaksis)

Yangi tip yaratish qoidasi juda oddiy. Odatda strukturani `main` funksiyasidan tashqarida, yuqoriroqda e'lon qilish tavsiya etiladi (shunda dasturdagi barcha funksiyalar uni taniydi).
    
    
    #include <iostream>
    #include <string>
    using namespace std;
    
    // O'zimizning yangi tipimizni yaratyapmiz
    struct Ishtirokchi {
        string ism;
        int masalalarSoni;
        double vaqt;
    }; // DIQQAT: Struktura oxirida nuqtali vergul (;) qo'yilishi shart!

Bu kod xotiradan hali joy ajratmaydi. U shunchaki kompilyatorga: _" Agar men kelajakda __`Ishtirokchi`_ _degan narsa yaratsam, uning ichida mana shu uchta maydon bo 'lishi kerak"_, deb qolip chizib beradi xolos.

### 2.2. Maydonlarga (Fields) murojaat qilish

Endi biz ushbu qolipdan foydalanib, haqiqiy obyeklar yaratamiz. Struktura ichidagi o'zgaruvchilar **maydonlar (fields)** deb ataladi. Ularga yetib borish uchun   
nuqta (`.`) operatoridan foydalanamiz.
    
    
    int main() {
        // 1. Ishtirokchi tipidagi o'zgaruvchi yaratamiz
        Ishtirokchi talaba1; 
    
        // 2. Ichidagi maydonlarga ma'lumot yozamiz
        talaba1.ism = "Azizbek";
        talaba1.masalalarSoni = 5;
        talaba1.vaqt = 120.5;
    
        // 3. Ma'lumotni o'qiymiz
        cout << "Olimpiada qatnashchisi: " << talaba1.ism << endl;
        cout << "Natija: " << talaba1.masalalarSoni << " ta masala." << endl;
    
        return 0;
    }

### 2.3. Initsializatsiya usullari (Tezkor to'ldirish)

Yuqoridagi kabi har bir maydonni alohida yozib chiqish zerikarli. C++ da qiymatlarni bittada berishning zamonaviy usullari mavjud:

**A) Jingalak qavslar orqali (Uniform Initialization):**  
Siz qiymatlarni qanday ketma-ketlikda e'lon qilgan bo'lsangiz, shunday tartibda yozishingiz mumkin.
    
    
    Ishtirokchi talaba2 = {"Sardor", 4, 145.2};

**B) Standart qiymatlar (Default values - C++11):**

Siz qolipning o'zidayoq ba'zi maydonlarga dastlabki qiymatni berib ketishingiz mumkin.
    
    
    struct Ishtirokchi {
        string ism = "Noma'lum";
        int masalalarSoni = 0; // Yangi ishtirokchi ro'yxatdan o'tsa, bali 0 dan boshlanadi
        double vaqt = 0.0;
    };
    
    // Endi faqat ismini bersak, qolganlari avtomatik 0 bo'ladi
    Ishtirokchi talaba3 = {"Nodira"};

* * *

## `struct` bilan murakkab amallar

Biz bitta ishtirokchi uchun ma'lumotlar "qutisi"ni yaratishni o'rgandik. Lekin real dasturlarda obyeklar har doim ko'p bo'ladi va ular bir-biri bilan uzviy bog'lanadi. Ushbu bobda strukturalarni qanday qilib keng miqyosda ishlatishni ko'rib chiqamiz.

### 3.1. Strukturalar massivi (Array of structs)

Tasavvur qiling, olimpiadaga 100 nafar talaba keldi. Har biri uchun alohida `talaba1`, `talaba2` deb o'zgaruvchi yaratib chiqmaymiz. Buning o'rniga, butun boshli **strukturalar massivini** yaratamiz.

Bu xuddi ichida 100 ta bo'linmasi bor katta javonga o'xshaydi va har bir bo'linmada bittadan `Ishtirokchi` ning to'liq ma'lumoti turadi.
    
    
    #include <iostream>
    #include <string>
    using namespace std;
    
    struct Ishtirokchi {
        string ism;
        int masalalarSoni = 0;
    };
    
    int main() {
        // 100 ta ishtirokchi sig'adigan massiv yaratamiz
        Ishtirokchi ro'yxat[100];
    
        // 0-indeksdagi (birinchi) ishtirokchi ma'lumotlarini to'ldiramiz
        ro'yxat[0].ism = "Azizbek";
        ro'yxat[0].masalalarSoni = 5;
    
        // 1-indeksdagi (ikkinchi) ishtirokchi
        ro'yxat[1].ism = "Nodira";
        ro'yxat[1].masalalarSoni = 8;
    
        // Ularni ekranga chiqarish
        for(int i = 0; i < 2; i++) {
            cout << ro'yxat[i].ism << " " << ro'yxat[i].masalalarSoni << " ta masala yechdi." << endl;
        }
    
        return 0;
    }

Ko'rib turganingizdek, endi chalkashlik yo'q. `ro'yxat[0]` deganda aniq bitta odamning barcha ma'lumotlariga murojaat qilyapmiz. Agar massivni saralash (sort) kerak bo'lsa ham, faqatgina indekslarning o'rni almashadi, ichidagi ma'lumotlar qanday bo'lsa shundayligicha, birgalikda ko'chadi.

### 3.2. Ichma-ich strukturalar (Nested structs)

Ba'zan bir obyektning ichidagi maydonlar ham murakkablashib ketadi. Masalan, ishtirokchining manzili: viloyat, tuman, ko'cha nomlaridan iborat bo'lishi mumkin. Ularni bitta `string` ga yozish o'rniga, mantiqan alohida strukturaga ajratgan ma'qul.

Bu **quti ichidagi quti** degani.
    
    
    // 1. Avval kichik (ichki) strukturani yaratamiz
    struct Manzil {
        string viloyat;
        string shahar;
    };
    
    // 2. Keyin uni katta (tashqi) struktura ichida ishlatamiz
    struct Ishtirokchi {
        string ism;
        Manzil yashashJoyi; // Struktura ichida struktura!
        int masalalarSoni;
    };
    
    int main() {
        Ishtirokchi talaba1;
        talaba1.ism = "Sardor";
        
        // Ichki strukturaga yetib borish uchun nuqtani ikki marta ishlatamiz
        talaba1.yashashJoyi.viloyat = "Farg'ona";
        talaba1.yashashJoyi.shahar = "Marg'ilon";
        talaba1.masalalarSoni = 4;
    
        cout << talaba1.ism << " " << talaba1.yashashJoyi.viloyat << "dan keldi." << endl;
        return 0;
    }

![](https://www.notion.so/icons/gem_blue.svg)

**Muhim qoida:** Ichma-ich struktura yaratayotganda, ichkarida ishlatiladigan struktura (bu yerda `Manzil`) asosiy strukturadan (`Ishtirokchi`) **oldin** e'lon qilingan bo'lishi shart. Kompilyator yuqoridan pastga o'qiydi.

### 3.3. Funksiyalar va strukturalar (Nusxa & Havola)

Strukturalarni xuddi oddiy tiplar kabi funksiyalarga argument sifatida berish yoki funksiyadan qaytarish mumkin. Lekin bu yerda judayam nozik va professional dasturchilar e'tibor beradigan bitta jihat bor: **Xotira sarfi**.

Tasavvur qiling, `Ishtirokchi` strukturasi ichida juda ko'p ma'lumot bor. Uni funksiyaga oddiygina bersak nima bo'ladi?

**Yomon amaliyot (Nusxa olish - Pass by Value):**
    
    
    void malumotChiqar(Ishtirokchi t) { // Funksiya butun boshli strukturaning nusxasi oladi!
        cout << t.ism << "ning natijasi: " << t.masalalarSoni << endl;
    }

Bu yerda har safar funksiya chaqirilganda kompyuter `Ishtirokchi` ning to'liq dublikatini yaratadi. Bu xotira va vaqtni bekorga sarflashdir.

**Yaxshi amaliyot (Havola orqali berish - Pass by Reference):**
    
    
    // '&' belgisi nusxa emas, originalga yo'l ko'rsatishini bildiradi.
    // 'const' esa funksiya ichida xato qilib ma'lumotni o'zgartirib qo'ymaslik uchun himoya!
    void malumotChiqar(const Ishtirokchi& t) { 
        cout << t.ism << "ning natijasi: " << t.masalalarSoni << endl;
    }
    
    // Agar ma'lumotni O'ZGARTIRISH kerak bo'lsa, 'const' qo'yilmaydi:
    void bonusQosh(Ishtirokchi& t, int bonus) {
        t.masalalarSoni += bonus; // Original ma'lumot o'zgaradi!
    }

![](https://www.notion.so/icons/gem_blue.svg)

**Oltin qoida:** Strukturalarni funksiyaga uzatayotganda doimo havola (`&`) orqali uzating. Agar funksiya ichida o'zgartirish kerak bo'lmasa, uni `const` bilan himoyalang.

* * *

## `enum` (Sanaq tiplar) va kod xavfsizligi

Dasturlashda ko‘pincha shunday holatlar bo‘ladiki, bizdagi o‘zgaruvchi faqat ma'lum bir chegaralangan qiymatlarni qabul qilishi kerak. Tasavvur qiling, biz o'sha onlayn dasturlash olimpiadasi platformamizni rivojlantirishda davom etyapmiz. Ishtirokchilarning musobaqadagi joriy holatini (statusini) saqlashimiz kerak.

Ular qanday holatda bo'lishi mumkin?

  1. Ro'yxatdan o'tgan (lekin hali musobaqa boshlanmagan)



  2. Qatnashmoqda (ayni paytda masala yechyapti)



  3. Tugatdi (vaqti tugadi yoki o'zi topshirdi)



  4. Chetlatildi (qoida buzganligi uchun)



### 4.1. "Sehrli raqamlar" (Magic Numbers) muammosi

Buni kodda qanday ifodalaymiz? Tajribasiz dasturchilar odatda oddiy butun sonlardan (`int`) foydalanishadi:
    
    
    int holat = 1; // 1 - qatnashmoqda, degan ma'noni bildiradi

Bu yondashuvning juda katta xavfi bor:

  * **Tushunarsizlik:** Oradan bir oy o'tib kodni o'qiyotganingizda yoki boshqa dasturchi ko'rganda `holat = 3` nima ekanligini qayerdan biladi? Buni dasturlashda **" Sehrli raqamlar"** deb ataladi.



  * **Xavfsizlik yo 'qligi:** Hech kim sizni `holat = 99;` deb yozishdan to'xtata olmaydi. Vaholanki, bizda 99 degan holat umuman yo'q!



### 4.2. Standart `enum` (Enumeration) sintaksisi

Bu muammoni hal qilish uchun C++ bizga inson tiliga yaqin bo'lgan `enum` (sanaq) tipini taklif qiladi. U raqamlarga ma'noli nomlar berish orqali kodni o'qishni juda osonlashtiradi.
    
    
    // Sanaq tipini yaratamiz
    enum Holat {
        ROYXATDAN_OTGAN, // Avtomatik 0 qiymat oladi
        QATNASHMOQDA,    // 1
        TUGATDI,         // 2
        CHETLATILDI      // 3
    };
    
    int main() {
        Holat talabaHolati = QATNASHMOQDA;
        
        if (talabaHolati == CHETLATILDI) {
            cout << "Talaba musobaqadan chetlatilgan!" << endl;
        }
        return 0;
    }

Ko'rib turganingizdek, endi kod xuddi ochiq kitobdek o'qilyapti. Talabalarga tushuntirayotganda, buni xuddi svetoforga o'xshatish mumkin: svetoforda faqat Qizil, Sariq va Yashil bor, unga "Ko'k" rangni berib bo'lmaydi. `enum` ham xuddi shunday qat'iy chegaradir.

### 4.3. Zamonaviy yondashuv — `enum class` (C++11)

Standart `enum` yaxshi, lekin uning eski C tilidan qolib ketgan bitta nozik kamchiligi bor — nomlarning aralashib ketishi (Scope Leak) va oddiy sonlarga o'z-o'zidan aylanib qolishi.

Masalan, agar sizda ikkita alohida `enum` bo'lsa va ularning ichida bir xil so'z ishtirok etsa, kompilyator xato beradi:
    
    
    enum Ulanish { KUTILMOQDA, ULANDI, UZILDI };
    enum Musobaqa { KUTILMOQDA, BOSHLANDI, TUGADI }; // XATO! "KUTILMOQDA" so'zi avval ishlatilgan!

Zamonaviy C++ (C++11 standartidan boshlab) bu muammoni `**enum class**` (Qat'iy tipli sanaq) orqali ajoyib tarzda hal qilgan.

**Qanday yoziladi?**  
Shunchaki `enum` so'zi yoniga `class` so'zini qo'shib qo'yamiz. Endi ularga murojaat qilish uchun har doim "Oila familiyasi"ni, ya'ni tip nomini ko'rsatish shart bo'ladi (`::` operatori yordamida).
    
    
    #include <iostream>
    using namespace std;
    
    // Zamonaviy, xavfsiz yondashuv
    enum class Ulanish { KUTILMOQDA, ULANDI, UZILDI };
    enum class Musobaqa { KUTILMOQDA, BOSHLANDI, TUGADI }; // Endi xato bermaydi!
    
    int main() {
        // Familiyasi bilan chaqiramiz
        Musobaqa joriyHolat = Musobaqa::BOSHLANDI;
        
        if (joriyHolat == Musobaqa::TUGADI) {
            cout << "Musobaqa o'z nihoyasiga yetdi." << endl;
        }
        
        // int x = Musobaqa::BOSHLANDI; // XATO! enum class o'z-o'zidan oddiy songa aylanmaydi. Bu xavfsizlikdir!
        
        return 0;
    }

### 4.4. Nega `enum class` dan foydalanishimiz shart?

Katta arxitekturali tizimlarni loyihalashtirayotganda kod xavfsizligi birinchi o'rinda turadi. `enum class` sizni ikkita narsadan asraydi:

  1. Ismlar to'qnashuvidan (har bir `enum` o'zining yopiq hududiga ega).



  2. Tasodifiy matematik hisob-kitoblardan (tasavvur qiling, `QATNASHMOQDA + TUGATDI` deb yozish mantiqsizlik, standart `enum` bunga ruxsat beradi, lekin `enum class` qat'iyan man qiladi).



## `union` (Birlashma) — Xotirani ekstremal tejash

`struct` da biz turli xil ma'lumotlarni bitta qutiga soldik va ularning har biri quti ichida **o 'zining alohida joyiga** ega edi. Lekin ba'zan shunday vaziyatlar bo'ladiki, biz bitta obyektdagi bir nechta o'zgaruvchilardan **faqat bittasini** bir vaqtning o'zida ishlatamiz.

### 5.1. `union` nima? (Mantiqiy o'xshatish)

Tasavvur qiling, biz xotirasi juda cheklangan qurilmalar (masalan, Raspberry Pi yoki kichik IoT datchiklari) uchun tarmoq himoyasi dasturini yozyapmiz. Tarmoqdan kelayotgan ma'lumot (paket) uch xil ko'rinishda bo'lishi mumkin: yoki butun son (`int`), yoki kasr son (`float`), yoki 4 baytli oddiy matn (`char[4]`). Lekin hech qachon uchtasi birdaniga kelmaydi.

Agar biz buni `struct` bilan qilsak:
    
    
    struct TarmoqPaketi {
        int butunSon;    // 4 bayt
        float kasrSon;   // 4 bayt
        char matn[4];    // 4 bayt
    }; // Umumiy xotira: 12 bayt

Biz har bir paket uchun 12 bayt ajratamiz, garchi uning faqat 4 bayti ishlatilsa ham. Qolgan 8 bayt doim bo'sh turadi. Bu xotirani isrof qilishdir!

Aynan shu muammoni `**union**` hal qiladi. `union` — bu barcha a'zolari **bitta xotira manzilini** ulashadigan maxsus ma'lumot tipidir.

### 5.2. `union` sintaksisi va ishlashi

Keling, yuqoridagi misolni `union` ga o'zgartiramiz:
    
    
    #include <iostream>
    using namespace std;
    
    union SensorMa'lumoti {
        int butunSon;
        float kasrSon;
        char matn[4];
    };
    
    int main() {
        SensorMa'lumoti datchik;
    
        // union hajmi uning eng katta a'zosiga teng bo'ladi (bu yerda 4 bayt)
        cout << "Xotira hajmi: " << sizeof(datchik) << " bayt." << endl;
    
        // 1. Butun son yozamiz
        datchik.butunSon = 404;
        cout << "Son: " << datchik.butunSon << endl;
    
        // 2. Endi kasr son yozamiz (DIQQAT: Oldingi butun son ustidan yoziladi!)
        datchik.kasrSon = 3.14f;
        cout << "Kasr son: " << datchik.kasrSon << endl;
    
        // Agar endi datchik.butunSon ni o'qishga harakat qilsak, tushunarsiz "axlat" qiymat chiqadi,
        // chunki xotiradagi bitlar float formatida yozib bo'lingan.
        
        return 0;
    }

![](https://www.notion.so/icons/gem_blue.svg)

**Asosiy qoida:** `union` ichida o'nlab o'zgaruvchilar bo'lishi mumkin, lekin ulardan **faqat bittasi** faol bo'la oladi. Siz bitta o'zgaruvchiga qiymat yozishingiz bilan, qolganlarining qiymati buziladi (ustidan yozib yuboriladi).

* * *

## C++ "kapoti ostida" — Xotira taqsimoti (Alignment va Padding)

Tasavvur qiling, bizda shunday struktura bor:
    
    
    struct TestNatijasi {
        char baho;      // 1 bayt (A, B, C...)
        double ball;    // 8 bayt (masalan, 95.5)
        int urinishlar; // 4 bayt 
    };

Matematik jihatdan hisoblasak, bu struktura xotiradan qancha joy olishi kerak?

**1 + 8 + 4 = 13 bayt.** Lekin C++ da `sizeof(TestNatijasi)` deb yozib ko'rsangiz, natija **24 bayt** chiqishini ko'rasiz! Nega axir? Qolgan 11 bayt qayerdan keldi?

### 7.1. Protsessorning "dangasaligi" (Alignment)

Gap shundaki, kompyuter protsessori xotiradan ma'lumotni baytma-bayt (1 baytdan) o'qimaydi. Bu juda sekin bo'lardi. U xotirani bloklarga bo'lib (masalan, 4 yoki 8 baytlik bo'laklarda) o'qiydi.

Agar 8 baytlik `double` tipidagi o'zgaruvchi xotiraning yarmidan boshlanib, ikkinchi blokiga o'tib ketsa, protsessor uni o'qish uchun xotiraga ikki marta murojaat qilishiga to'g'ri keladi. Bunga yo'l qo'ymaslik uchun, C++ kompilyatori o'zgaruvchilarni **xotira chegaralariga tekislaydi (Alignment)**.

### 7.2. Bo'shliqlarni to'ldirish (Padding)

Tekislash uchun kompilyator o'zgaruvchilar orasiga bo'sh, hech qanday ma'noga ega bo'lmagan "axlat" baytlarni qo'shib chiqadi. Buni **Padding (To 'ldirish)** deyiladi.

Yuqoridagi misolda kompyuter nima qildi:

  1. `char baho` (1 bayt) yozildi.



  2. Keyin 8 baytlik `double` keldi. Lekin u 8 ga karrali manzildan boshlanishi kerak! Shuning uchun kompilyator `char` dan keyin **7 bayt bo 'sh joy (padding)** tashladi.



  3. Keyin `double` ni yozdi (8 bayt).



  4. Oxirida `int urinishlar` (4 bayt) yozildi. Butun struktura hajmi eng katta elementga (8 ga) karrali bo'lishi uchun oxiriga yana **4 bayt bo 'sh joy** qo'shildi.  
Jami: 1 + 7 (bo'sh) + 8 + 4 + 4 (bo'sh) = **24 bayt**.



### 7.3. Qanday qilib xotirani tejash mumkin?

Juda oddiy "Oltin qoida" mavjud: **Struktura ichidagi o 'zgaruvchilarni hajmi bo'yicha kattasidan kichigiga qarab (yoki bir xil hajmdagilarni yonma-yon) joylashtiring!**

Keling, struktirani qayta yozamiz:
    
    
    struct OptimizatsiyaQilinganNatija {
        double ball;    // 8 bayt
        int urinishlar; // 4 bayt
        char baho;      // 1 bayt
    };

Kompilyator buni qanday saqlaydi:

  1. `double` (8 bayt) yozildi.



  2. `int` (4 bayt) yozildi.



  3. `char` (1 bayt) yozildi.



  4. Oxirida struktura hajmini 8 ga karrali qilish uchun faqatgina **3 bayt bo 'sh joy** qo'shildi.  
Jami: 8 + 4 + 1 + 3 (bo'sh) = **16 bayt**.



**Natija:** Bitta tuzilmadan 8 bayt tejadik. Agar platformamizda millionta shunday yozuv bo'lsa, bu shunchaki qatorlarning o'rnini almashtirish orqali **8 Megabayt** tezkor xotirani tejash deganidir!


\newpage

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


\newpage

![](https://www.notion.so/icons/window_green.svg)

# Obyektga yo‘naltirilgan dasturlash tushunchasi. public, private modifikatorlari. Konstruktor va destruktor. 

## Obyektga Yo'naltirilgan Dasturlash (OOP) falsafasi va asosiy tushunchalar

### 1.1. OOP nima va u nima uchun kerak?

Dasturlashni o'rganishni boshlaganingizda, odatda kodni yuqoridan pastga qarab qadamma-qadam bajariladigan buyruqlar ketma-ketligi sifatida yozasiz. Bunga **Protsedurali dasturlash** deyiladi. Protsedurali yondashuvda asosiy e'tibor funksiyalarga (harakatlarga) qaratiladi, ma'lumotlar (o'zgaruvchilar) esa bu funksiyalardan alohida yashaydi.

Kichik dasturlar uchun bu juda yaxshi usul. Ammo dastur kattalashgani sari (masalan, yuzlab fayllar va minglab qator kodlardan iborat loyihalarda) ma'lumotlar va funksiyalarni alohida boshqarish qiyinlashib ketadi. Xatolar ko'payadi, kodni o'zgartirish esa azobga aylanadi.

Aynan shu muammoni hal qilish uchun **Obyektga Yo 'naltirilgan Dasturlash (Object-Oriented Programming - OOP)** yuzaga kelgan. OOP — bu shunchaki yangi kod yozish usuli emas, balki muammoga butunlay yangicha qarash falsafasidir.

**Protsedurali dasturlashdan asosiy farqi:**

  * **Protsedurali dasturlashda:** "Dastur nima ish qilishi kerak?" degan savol birinchi o'rinda turadi.



  * **OOP da:** "Dastur qanday obyektlar ustida ishlaydi va ular bir-biri bilan qanday aloqa qiladi?" degan savol muhimroq.



OOP da biz ma'lumotlar (xususiyatlar) va shu ma'lumotlar bilan ishlaydigan funksiyalarni (xatti-harakatlarni) bitta "quti" ichiga joylaymiz. Bu quti **Obyekt** deb ataladi. Zamonaviy dasturlashda (o'yinlar yaratish, yirik veb-tizimlar, mobil ilovalar) OOP eng asosiy standart hisoblanadi, chunki u kodni tartibli saqlash, qayta ishlatish va jamoa bo'lib ishlash imkonini beradi.

### 1.2. Sinf (Class) va Obyekt (Object) tushunchalari

OOP ning yuragi — bu Sinf va Obyekt tushunchalaridir. Ularning farqini tushunish OOP ni o'zlashtirishning eng muhim qadami hisoblanadi.

**Sinf (Class) — bu Qolip (Chizma)**  
Tasavvur qiling, siz avtomobil zavodida muhandissiz. Avtomobilni yaratishdan oldin, uning chizmasini chizasiz. Chizmada mashinaning rangi qanday bo'lishi mumkinligi, motor hajmi, shuningdek, uning yurishi yoki to'xtashi kabi xususiyatlari yozilgan bo'ladi.

  * Sinf bu — xuddi shu chizma yoki qolip.



  * Sinf xotiradan (RAM) joy egallamaydi (chunki u faqat qog'ozdagi reja).



  * Sinf o'zida ikkita narsani saqlaydi: **Atributlar** (ma'lumotlar/o'zgaruvchilar) va **Metodlar** (funksiyalar/harakatlar).



**Obyekt (Object) — bu nusxa (haqiqiy mahsulot)**  
Endi o'sha chizma asosida zavoddan haqiqiy mashinalar ishlab chiqarishni boshlaymiz. Biri qizil Tracker, ikkinchisi oq Cobalt bo'lishi mumkin. Chizma bitta, lekin undan chiqqan mashinalar ko'p va har xil.

  * Obyekt — bu sinf asosida yaratilgan haqiqiy nusxa.



  * Obyekt kompyuter xotirasidan aniq joy egallaydi.



  * Dastur ishlashi davomida biz asosan sinflar bilan emas, obyektlar bilan ishlaymiz.



Sinfni aniqlash uchun `class` kalit so‘zidan foydalaniladi va undan keyin sinf nomi yoziladi:
    
    
    class sinf_nomi
    {
    // sinf komponentlari
    };

Sinf nomidan keyin jingalak qavslar ichida sinf komponentlari joylashadi. E’tibor berish kerakki, yopuvchi jingalak qavsdan keyin **nuqta-vergul (**`**;**`**) qo‘yiladi**.

Masalan, eng sodda sinfni aniqlaymiz:
    
    
    class Person
    {
    
    };
    
    int main()
    {
        Person person;
    }

### 1.3. Sinf a'zolari: atributlar va metodlar

Har qanday sinf o'z ichida ikkita asosiy qismni birlashtiradi. Bular obyektning qanday tuzilganligini va nima qila olishini belgilab beradi.

**1\. Atributlar (o 'zgaruvchilar)**.  
Atributlar — bu obyektning xususiyatlari yoki holatini bildiruvchi ma'lumotlar. Ular oddiy o'zgaruvchilarga o'xshaydi, lekin faqat shu sinf ichida yashaydi. Masalan, C++ da mashina obyekti uchun atributlar uning rangi, rusumi yoki yoqilg'i miqdori bo'lishi mumkin. Dasturlashda bularni ma'lumotlar a'zolari deb ham ataymiz.

**2\. Metodlar (funksiyalar)**.  
Metodlar — bu obyekt bajara oladigan xatti-harakatlar yoki amallar. Ular ham oddiy funksiya, faqat sinf ichida yoziladi va o'sha sinfning atributlari bilan to'g'ridan-to'g'ri ishlay oladi. Masalan, mashina obyekti uchun yurish yoki to'xtash kabi metodlar bo'lishi mumkin. C++ tilida bu funksiyalar sinf a'zosi bo'lgan funksiyalar deb yuritiladi.

### C++ da sinf va obyekt yaratish (sodda misol)

Keling, yuqoridagi nazariyani talabalar ro'yxatini yurituvchi dastur misolida ko'rib chiqamiz. Buning uchun `Talaba` nomli sinf yaratamiz.
    
    
    #include <iostream>
    #include <string>
    
    using namespace std;
    
    // 1. Sinf (Qolip) yaratish
    class Talaba {
    public: // Ruxsat berish modifikatori (hamma joydan murojaat qilish mumkin)
        
        // Atributlar (Obyektning xususiyatlari)
        string ism;
        int yosh;
        double ball;
    
        // Metodlar (Obyektning xatti-harakatlari)
        void salomlashish() {
            cout << "Salom, mening ismim " << ism << " va men " << yosh << " yoshdaman." << endl;
        }
    };
    
    int main() {
        // 2. Obyekt yaratish (Nusxa olish)
        Talaba talaba1; 
        
        // Obyektning xususiyatlariga qiymat berish
        talaba1.ism = "Aziz";
        talaba1.yosh = 20;
        talaba1.ball = 85.5;
    
        // Yana bir obyekt yaratish
        Talaba talaba2;
        talaba2.ism = "Malika";
        talaba2.yosh = 19;
        talaba2.ball = 90.0;
    
        // Obyektlarning metodlarini chaqirish
        talaba1.salomlashish(); // Natija: Salom, mening ismim Aziz va men 20 yoshdaman.
        talaba2.salomlashish(); // Natija: Salom, mening ismim Malika va men 19 yoshdaman.
    
        return 0;
    }

**Koddagi muhim izohlar:**

  * `class` kalit so'zi yordamida sinf e'lon qilinadi.



  * Sinf tanasi yopilgandan keyin nuqtali vergul (`;`) qo'yilishi shart. Bu C++ da ko'p uchraydigan xatolardan biridir.



  * Obyektning ma'lumotlariga yoki funksiyalariga murojaat qilish uchun nuqta (`.`) operatoridan foydalanamiz (masalan, `talaba1.ism`).



### 1.4. Ma'lumotlarni himoyalash (Inkapsulyatsiyaga qisqacha nazar)

Yuqoridagi misolda biz `public:` degan yozuvdan foydalandik. Bu degani, obyektdagi ma'lumotlarni (masalan ism yoki yoshni) dasturning istalgan joyidan turib to'g'ridan-to'g'ri o'zgartirish mumkin.

Lekin real dasturlarda bu xavfli! Kimdir xatolik bilan `talaba1.yosh = -5;` deb manfiy yosh kiritib qo'yishi mumkin. Bunday mantiqiy xatolarning oldini olish uchun OOP da **Inkapsulyatsiya** tushunchasi mavjud. Uning yordamida biz ma'lumotlarni yashirib qo'yamiz (`private`) va ularga faqat maxsus funksiyalar (Getter va Setter'lar) orqaligina xavfsiz murojaat qilishga ruxsat beramiz. Bu haqida alohida bobda batafsil to'xtalib o'tamiz, hozircha esa asosiy e'tiborni obyektlar qanday ishlashiga qaratamiz.

## Obyektning hayot sikli: Konstruktor, Destruktor va `this` ko'rsatkichi

Oldingi bobda biz obyektni qanday yaratishni o'rgandik. Lekin tasavvur qiling, zavoddan yangi mashina chiqdi. Uni haydashdan oldin unga raqam taqish, rangini belgilash va motoriga moy quyish kerak. Bularni zavodning o'zidayoq, mashina "tug'ilgan" zahoti qilish ancha qulay emasmi?

OOP da bu jarayon **Konstruktorlar** yordamida amalga oshiriladi. Har bir obyektning o'z yashash davri (hayot sikli) bor: u tug'iladi (xotiradan joy oladi) va dastur ishlashni to'xtatganda o'ladi (xotiradan o'chiriladi).

### 2.1. Konstruktor nima va u oddiy funksiyadan qanday farq qiladi?

**Konstruktor** — bu obyekt yaratilayotgan vaqtda avtomatik ravishda ishga tushadigan va obyektning boshlang'ich holatini sozlab beradigan maxsus funksiyadir.

O'rganuvchilar ko'pincha "Nima uchun oddiy funksiya bilan ham qiymat bersa bo'ladi-ku?" deb so'rashadi. Keling, farqlarni jadval ko'rinishida ko'ramiz:

**Xususiyat**| **Konstruktor**| **Oddiy funksiya (Metod)**  
---|---|---  
  
**Nomi**|  Har doim **klass nomi** bilan bir xil bo'ladi.| Ixtiyoriy nom berish mumkin (`print`, `calculate`).  
  
**Qaytaruvchi qiymati**|  Hech qanday qiymat qaytarmaydi (hatto `void` ham yozilmaydi).| Albatta turi bo'lishi kerak (`int`, `void`, `double`).  
  
**Chaqirilishi**|  Obyekt yaratilgan zahoti **avtomatik** chaqiriladi.| Obyekt nomi orqali **qo 'lda** chaqiriladi (`obj.func()`).  
  
**Maqsadi**|  Obyektni initsializatsiya qilish (tayyorlash).| Ma'lum bir amalni bajarish.  
  
**Kod misolida tushuntirish.**

Keling, oddiy funksiya va konstruktorni solishtiramiz:
    
    
    #include <iostream>
    #include <string>
    using namespace std;
    
    class Robot {
    public:
        string name;
    
        // 1. KONSTRUKTOR
        // Nomi klass bilan bir xil, qaytaruvchi turi yo'q
        Robot() {
            name = "Noma'lum Robot";
            cout << "Konstruktor ishladi! Robot yaratildi." << endl;
        }
    
        // 2. ODDIY FUNKSIYA
        void sayHello() {
            cout << "Salom, mening ismim " << name << endl;
        }
    };
    
    int main() {
        // Obyekt yaratilgan zahoti konstruktor o'zi ishga tushadi
        Robot bot1; 
    
        // Oddiy funksiyani esa o'zimiz chaqirishimiz shart
        bot1.sayHello(); 
    
        return 0;
    }

💡

Konstruktor — bu obyektning "tug'ilish" jarayoni. Inson tug'ilganda unga ism berilishi kabi, obyekt yaratilganda unga boshlang'ich ma'lumotlarni berish konstruktorning vazifasidir.

### 2.2. Default (standart) konstruktor nima va u qachon avtomatik yaratiladi?

**Default konstruktor** — bu hech qanday argument (parametr) qabul qilmaydigan konstruktordir. Uning asosiy vazifasi obyektni "shunchaki" yaratishdir.

C++ ning o'ziga xos qoidasi bor: Agar siz klass ichida **umuman konstruktor yozmasangiz** , kompilyator siz uchun orqa fonda bitta bo'sh va ko'rinmas konstruktor yaratib beradi.

Agar siz klass ichida **o 'zingizning birorta konstruktoringizni** (masalan, parametr qabul qiladigan konstruktor) yozsangiz, C++: _" Ha, sen o'zing boshqarishni boshlading, endi men senga yordam bermayman"_, — deydi va haligi avtomatik yaratilgan standart konstruktorni **o 'chirib tashlaydi**.

**Keling, xato misolida ko 'ramiz:**
    
    
    class Telefon {
    public:
        string model;
    
        // Biz o'zimiz parametrli konstruktor yozdik
        Telefon(string m) {
            model = m;
        }
    };
    
    int main() {
        Telefon t1("iPhone 15"); // Bu ishlaydi!
        
         Telefon t2; // XATO:
        // Bu ishlamaydi! Chunki biz konstruktor yozganimiz zahoti, 
        // argumentlarsiz ishlaydigan standart konstruktor yo'qolib qoldi.
    }

### Agar bizga ikkalasi ham kerak bo'lsa-chi?

Agar biz ham parametrli (`iPhone 15` bilan yaratish), ham oddiy (`t2` kabi bo'sh yaratish) usuldan foydalanmoqchi bo'lsak, ikkala konstruktorni ham o'zimiz yozishimiz kerak:
    
    
    class Telefon {
    public:
        string model;
    
        // 1. O'zimiz yozgan standart konstruktor
        Telefon() {
            model = "Noma'lum";
        }
    
        // 2. Parametrli konstruktor
        Telefon(string m) {
            model = m;
        }
    };

💡

  * **Hech narsa yozmasangiz:** C++ standart konstruktorni o'zi yaratadi.



  * **Bitta bo 'lsa ham parametrli konstruktor yozsangiz:** C++ "sehrli yordamchi"ni olib qo'yadi.



  * **Oqibati:** Agar parametrli konstruktor yozgan bo'lsangiz-u, lekin obyektni bo'sh yaratmoqchi bo'lsangiz (`Telefon t2;`), xatolik yuz beradi.



### 2.3. Constructor Overloading — konstruktorlarni qayta yuklash

Bitta klass ichida nomi bir xil (klass nomi bilan bir xil), lekin qabul qiladigan ma'lumotlari (parametrlari) soni yoki turi har xil bo'lgan bir nechta konstruktor yozishga **konstruktorlarni qayta yuklash** deyiladi.

**Nima uchun bu foydali? (Hayotiy misol)**

Tasavvur qiling, siz biror saytdan ro'yxatdan o'tyapsiz.

  * **1-holat:** Siz barcha ma'lumotlarni (ism, familiya, telefon) to'liq kiritasiz.



  * **2-holat:** Siz faqat ismingizni kiritasiz, qolganini keyin to'ldirmoqchisiz.



  * **3-holat:** Siz "Google orqali kirish"ni bosasiz va tizim sizga vaqtincha "Mehmon" deb nom beradi.



Agar dasturchi har bir holat uchun alohida konstruktor yozgan bo'lsa, obyektni xohlagan usulda yaratish mumkin bo'ladi.

### Kod misolida ko'ramiz

Keling, `Avtomobil` klassini yaratamiz:
    
    
    #include <iostream>
    #include <string>
    using namespace std;
    
    class Avtomobil {
    public:
        string model;
        int yil;
    
        // 1-konstruktor: Hech qanday ma'lumot berilmasa ishlaydi
        Avtomobil() {
            model = "Noma'lum model";
            yil = 2024;
        }
    
        // 2-konstruktor: Faqat model berilsa ishlaydi
        Avtomobil(string m) {
            model = m;
            yil = 2024;
        }
    
        // 3-konstruktor: Ham model, ham yil berilsa ishlaydi
        Avtomobil(string m, int y) {
            model = m;
            yil = y;
        }
    };
    
    int main() {
        Avtomobil moshina1;              // 1-konstruktor ishladi
        Avtomobil moshina2("Tesla");     // 2-konstruktor ishladi
        Avtomobil moshina3("BMW", 2022); // 3-konstruktor ishladi
    
        return 0;
    }

💡

  * **Moslashuvchanlik:** Obyektni har xil vaziyatlarda yaratish imkonini beradi.



  * **Qoida:** Konstruktorlar bir-biridan parametrlari **soni** yoki **turi** bilan farq qilishi shart. Masalan, ikkita `Avtomobil(string m)` yozib bo'lmaydi, chunki kompyuter qaysi birini ishlatishni bilmay qoladi.



### 2.4. Initializer list (initsializatsiya ro'yxati)

Oddiy usulda biz konstruktor qavslari ichida `{ }` amallarni bajaramiz. **Initializer listda** esa qavsdan oldin `:` (ikki nuqta) qo'yiladi va o'zgaruvchilar ro'yxati keltiriladi.

**Taqqoslash:**

  * **Oddiy usul (Assignment):**
        
        Student(string n, int a) {
            name = n;
            age = a;
        }




  * **Initializer list usuli:**
        
        Student(string n, int a) : name(n), age(a) {
            // Konstruktor tanasi bo'sh qolishi mumkin
        }




### Nima uchun bu usul yaxshiroq? (Afzalliklari)

  1. **Tezlik va samaradorlik:**

     * **Oddiy usulda:** Avval o'zgaruvchi yaratiladi (default qiymat bilan), keyin unga yangi qiymat yuklanadi (bu ikki bosqichli ish).

     * **Initializer listda:** O'zgaruvchi yaratilayotgan vaqtning o'zidayoq unga qiymat beriladi (bir bosqichli ish). Bu ayniqsa katta hajmdagi ma'lumotlar bilan ishlaganda dasturni tezlashtiradi.




  2. `**const**`**va**`**reference**`**( &) o'zgaruvchilar:**



C++ da `const` (o'zgarmas) yoki reference turidagi o'zgaruvchilarni yaratgandan keyin ularga qiymat berib bo'lmaydi. Ularni **faqat** yaratilayotgan vaqtda (ya'ni Initializer list orqali) initsializatsiya qilish shart.
    
    
    class MyClass {
        const int id;
    public:
        // BU TO'G'RI:
        MyClass(int i) : id(i) {} 
    
        /* BU XATO:
        MyClass(int i) {
            id = i; // Xatolik! const o'zgaruvchini o'zgartirib bo'lmaydi.
        } */
    };

  3. **Ota klass konstruktorlarini chaqirish:**



Keyinchalik "Merosxo'rlik" (Inheritance) mavzusini o'rganganingizda, ota klass konstruktoriga ma'lumot yuborish uchun faqat shu usuldan foydalanasiz.

💡

**Initializer list** — bu o'zgaruvchilarni "tug'ilmasidan oldin" kiyintirishga o'xshaydi. Oddiy usul esa "tug'ilgandan keyin" kiyintirishdir. C++ da har doim birinchi usul (Initializer list) tavsiya etiladi.

### 2.5. `this` ko'rsatkichi ("Men o'zim")

Yuqoridagi parametrli konstruktorda e'tibor bersangiz, parametr nomlarini `yangiIsm`, `yangiYosh` deb oldik. Lekin haqiqiy loyihalarda parametr nomi va atribut nomi bir xil bo'lishi kodni o'qishni osonlashtiradi. Ammo, quyidagicha yozsak kompyuter chalg'ib qoladi:

`ism = ism;` // Qaysi biri sinfga tegishli, qaysi biri parametrga?

Shu yerda sahnaga `**this**`**ko 'rsatkichi** chiqadi. `this` ingliz tilidan tarjima qilganda "bu" degan ma'noni anglatadi. Dasturlashda esa `this` — **obyektning o 'z-o'ziga murojaat qilish usuli.** `this->ism` yozuvi orqali biz kompyuterga: _" Menga tashqaridan kelgan parametrni emas, aynan shu obyektning o'ziga tegishli bo'lgan ismni ber"_, degan bo'lamiz.
    
    
    // this yordamida yozilgan professional parametrli konstruktor
        Talaba(string ism, int yosh) {
            this->ism = ism;   // this->ism bu obyektning atributi
            this->yosh = yosh;
        

### 2.6. Destruktor (obyektning o'lishi)

Agar konstruktor obyekt tug'ilganda ishlasa, **Destruktor** obyekt o'z ishini tugatib, xotiradan o'chib ketayotganda ishlaydigan eng oxirgi funksiyadir.

**Destruktorning qoidalari:**

  1. Nomi sinf nomi bilan bir xil bo'ladi, faqat oldiga tilda (`~`) belgisi qo'yiladi.



  2. Parametr qabul qilmaydi va qiymat qaytarmaydi.



  3. Sinfda faqat bitta destruktor bo'lishi mumkin.



Hozirgi bosqichda yozayotgan sodda dasturlarimizda destruktorning o'rni unchalik bilinmaydi. Ammo kelajakda kompyuterning operativ xotirasi (`new` va `delete` operatorlari orqali) bilan dinamik ishlaganingizda, obyekt "o'layotganda" u egallab turgan xotirani tozalab ketish uchun destruktor suv va havodek zarur bo'ladi.

### 2.7. Umumiy amaliy mashq: 

Keling, o'rganganlarimizni bitta to'liq va ixcham kodda birlashtiramiz
    
    
    #include <iostream>
    #include <string>
    
    using namespace std;
    
    class Mashina {
    public:
        string rusumi;
        int yili;
    
        // Parametrli Konstruktor (this ko'rsatkichi bilan)
        Mashina(string rusumi, int yili) {
            this->rusumi = rusumi;
            this->yili = yili;
            cout << "[+] " << this->rusumi << " obyekti yaratildi ." << endl;
        }
    
        // Obyektning xatti-harakati (Metod)
        void malumot() {
            cout << "Mashina: " << rusumi << ", Ishlab chiqarilgan yili: " << yili << endl;
        }
    
        // Destruktor
        ~Mashina() {
            cout << "[-] " << rusumi << " obyekti o'chirildi (Xotira tozalandi)." << endl;
        }
    };
    
    int main() {
        cout << "--- Dastur boshlandi ---" << endl;
        
        // Blok ichida obyekt yaratamiz, blok tugashi bilan u o'chib ketadi
        {
            Mashina m1("Malibu", 2023);
            m1.malumot();
        } // Shu yerda m1 o'z umrini tugatadi va Destruktor avtomatik chaqiriladi
    
        cout << "--- Dastur tugadi ---" << endl;
        return 0;
    }


\newpage

![](https://www.notion.so/icons/flag-pennant_green.svg)

# Inkapsulyatsiya (Encapsulation) prinsipi. getter va setter funksiyalari. this ko‘rsatkichi.

* * *

## Inkapsulyatsiya (Encapsulation)

### 1.1 Encapsulation tamoyili nima va nima uchun `private` tavsiya etiladi?

Dasturlashda **Encapsulation** — bu ma'lumotlarni va u ma'lumotlar bilan ishlovchi funksiyalarni bitta "qobiqqa" (klassga) o'rash hamda ularni tashqi aralashuvdan himoya qilishdir.

### Nima uchun `private` qilish kerak? (Hayotiy misol)

Tasavvur qiling, sizda **" Hamyon"** degan klass bor. Unda `int pul_miqdori` degan o'zgaruvchi bor.

  * Agar u `**public**` bo'lsa, istalgan odam (dasturning istalgan qismi) hamyoningizni ochib, ichidagi pulni o'zgartirishi mumkin: `hamyon.pul_miqdori = 0;` (Hatto minus qilib qo'yishi ham mumkin).



  * Agar u `**private**` bo'lsa, unga hech kim to'g'ridan-to'g'ri tega olmaydi. Pul qo'shish yoki olish uchun faqat siz ruxsat bergan "tugmalar" (metodlar) orqali ishlashga majbur bo'ladi.



### `private` saqlashning 3 ta asosiy sababi:

  1. **Nazorat (Control):** Foydalanuvchi ma'lumotni noto'g'ri o'zgartirib qo'ymasligi uchun. Masalan, "Yosh" o'zgaruvchisiga -100 deb qiymat berishning oldini olasiz.



  2. **Xavfsizlik (Security):** Klassning ichki ishlash mexanizmini yashirasiz. Tashqaridagi foydalanuvchi klass qanday ishlashini bilishi shart emas, u shunchaki tayyor funksiyadan foydalansa bo'ldi.



  3. **O 'zgartirish osonligi (Flexibility):** Agar kelajakda klass ichidagi o'zgaruvchi nomini o'zgartirsangiz (masalan, `ism`ni `full_name`ga), `private` bo'lgani uchun faqat klass ichini to'g'rilaysiz. Agar u `public` bo'lganida, butun dastur bo'ylab o'sha o'zgaruvchi ishlatilgan yuzlab joylarni tahrirlashingiz kerak bo'lardi.



**Kodda ko 'rinishi:**
    
    
    class BankHisobi {
    private:
        double balans; // Tashqaridan ko'rinmaydi
    
    public:
        // Faqat shu funksiya orqali balansni ko'rish mumkin
        double getBalans() {
            return balans;
        }
    };

## Getter va Setter funksiyalari qanday vazifani bajaradi?

Yuqorida biz o'zgaruvchilarni `private` (maxfiy) qilishni o'rgandik. Endi savol tug'iladi: **" Agar o'zgaruvchi maxfiy bo'lsa, undagi ma'lumotni qanday o'qiymiz yoki o'zgartiramiz?"**

Aynan shu yerda bizga **Getter** va **Setter** yordamga keladi. Bular maxfiy ma'lumotlar omboriga kirish uchun xizmat qiladigan "shisha darcha" va "maxsus eshik"ka o'xshaydi.

**Getter nima?**

**Getter** — bu `private` o'zgaruvchining qiymatini **faqat o 'qish** (olish) uchun xizmat qiladigan funksiya.

  * U har doim o'zgaruvchi bilan bir xil turdagi qiymat qaytaradi (`int`, `string` va h.k.).



  * Odatda nomi `get` so'zi bilan boshlanadi (masalan: `getName()`).



**Setter nima?**

**Setter** — bu `private` o'zgaruvchining qiymatini **o 'zgartirish** (yangi qiymat berish) uchun xizmat qiladigan funksiya.

  * U hech qanday qiymat qaytarmaydi (`void`).



  * U bitta parametr qabul qiladi (yangi beriladigan qiymat).



  * Odatda nomi `set` so'zi bilan boshlanadi (masalan: `setName()`).



### Kod misolida ko'ramiz

Keling, `Shaxs` degan klass yaratamiz:
    
    
    #include <iostream>
    #include <string>
    using namespace std;
    
    class Shaxs {
    private:
        string ism; // Maxfiy o'zgaruvchi
    
    public:
        // SETTER - qiymat o'rnatish uchun
        void setIsm(string n) {
            ism = n;
        }
    
        // GETTER - qiymatni olish uchun
        string getIsm() {
            return ism;
        }
    };
    
    int main() {
        Shaxs odam;
        
        // odam.ism = "Ali"; // XATO! Chunki ism private.
        
        odam.setIsm("Ali"); // Setter orqali qiymat berdik
        cout << "Ismi: " << odam.getIsm(); // Getter orqali ekranga chiqardik
        
        return 0;
    }

### Nima uchun bu kerak?

Siz: "Baribir o'zgaruvchini o'zgartiryapmiz-ku, nega to'g'ridan-to'g'ri `public` qilib qo'ya qolmadik?" deb so'rashingiz mumkin.

**Asosiy sabab:** Biz Setter funksiyasi ichida **nazorat** o'rnata olamiz. Masalan, ism bo'sh bo'lmasligini yoki juda uzun bo'lib ketmasligini tekshirishimiz mumkin. Oddiy `public` o'zgaruvchida bunday qilib bo'lmaydi.

💡

  * **Getter** — "Menga qiymatni ko'rsat".



  * **Setter** — "Qiymatni mana bunga o'zgartir".



## Ma'lumotlarni tekshirish (Validation) nima?

Setter funksiyasi ichida ma'lumotlarni tekshirish (validation) nima uchun muhim? Masalan, "Yosh" o'zgaruvchisiga -5 qiymati berilishining oldini qanday olish mumkin?

Agar o'zgaruvchi `public` bo'lsa, foydalanuvchi unga mantiqsiz qiymatlarni (masalan, yoshga -5, haroratga -1000) berib yuborishi mumkin. Bu esa dasturning xato ishlashiga yoki "qulashiga" olib keladi.

**Validation nima?**

Bu — Setter funksiyasi ichiga qo'yilgan kichik "bojxona" yoki "filtr"dir. Ma'lumot o'zgaruvchiga yetib bormasidan oldin, u bizning shartlarimizga mos kelish-kelmasligi tekshiriladi.

### Kod misolida tahlil qilamiz

Tasavvur qiling, bizda `User` (Foydalanuvchi) klassi bor va uning yoshi hech qachon manfiy bo'lishi mumkin emas:
    
    
    #include <iostream>
    using namespace std;
    
    class User {
    private:
        int yosh;
    
    public:
        // Setter funksiyasi - tekshirish bilan
        void setYosh(int y) {
            if (y >= 0 && y <= 150) { // Shart: Yosh 0 dan kichik va 150 dan katta bo'lmasligi kerak
                yosh = y;
                cout << "Yosh muvaffaqiyatli saqlandi." << endl;
            } else {
                // Agar shart bajarilmasa, qiymat o'zgartirilmaydi
                cout << "XATO: Noto'g'ri yosh kiritildi! (0-150 oraliqda bo'lsin)" << endl;
            }
        }
    
        int getYosh() {
            return yosh;
        }
    };
    
    int main() {
        User prof;
        
        prof.setYosh(-5);  // Ekranda XATO xabari chiqadi, yosh o'zgarmaydi
        prof.setYosh(35);  // Bu to'g'ri, yosh 35 ga teng bo'ladi
        
        return 0;
    }

### Nima uchun bu juda muhim?

  1. **Dastur barqarorligi:** Dasturingiz kutilmagan mantiqiy xatolardan himoyalanadi.



  2. **Ma 'lumotlar butunligi:** Bazangizga yoki xotiraga faqat toza va to'g'ri ma'lumotlar yoziladi.



  3. **Foydalanuvchiga yordam:** Noto'g'ri ma'lumot kiritilganda dastur jimgina xato ishlash o'rniga, foydalanuvchini ogohlantirishi mumkin.



💡

Setter — bu shunchaki qiymat beruvchi funksiya emas, u klassning qo'riqchisidir. U ruxsat bermasa, hech qanday noto'g'ri ma'lumot klass ichkarisiga kirmaydi.

* * *

# `this` ko'rsatkichi (pointer)

### 3.1 `this` nima va u aynan nimaga ishora qiladi?

C++ tilida `this` — bu har bir klass metodining (funksiyasining) ichida yashirincha mavjud bo'lgan maxsus ko'rsatkichdir. Uni tushunish uchun oddiygina "o'zim" degan so'zni eslang.

`**this**`**nima degani?**

`this` — bu **hozirgi vaqtda ishlayotgan obyektning xotiradagi manzili**.

Tasavvur qiling, sizda `Talaba` klassi bor va undan `ali` hamda `vali` degan ikkita obyekt yaratdingiz.

  * Agar `ali.tanishish()` funksiyasi ishlayotgan bo'lsa, u funksiya ichidagi `this` aynan **ali** ga ishora qiladi.



  * Agar `vali.tanishish()` ishlayotgan bo'lsa, `this` aynan **vali** ga ishora qiladi.



### Nima uchun u kerak?

Kompyuter bir vaqtning o'zida o'nlab obyektlar bilan ishlashi mumkin. Metod (funksiya) ichida kod yozayotganingizda, o'sha funksiya qaysi obyekt uchun chaqirilganini kompyuter aynan `this` orqali bilib oladi.

### Kodda qanday ko'rinadi?

Aslida, siz klass ichida biror o'zgaruvchini ishlatganingizda, C++ uni orqa fonda `this->` orqali chaqiradi, lekin biz buni ko'rmaymiz.
    
    
    class Mashina {
    public:
        string model;
    
        void chopEt() {
            // Biz odatda bunday yozamiz:
            cout << model << endl;
    
            // Lekin kompyuter buni aslida bunday tushunadi:
            cout << this->model << endl; 
        }
    };

### Hayotiy misol

Tasavvur qiling, o'qituvchi sinfga qarab: **" Ismingni ayt"** dedi.

  * Agar u Aliga qarab gapirayotgan bo'lsa, **Ali o 'z ismini** aytadi.



  * Agar Valiga qarab gapirayotgan bo'lsa, **Vali o 'z ismini** aytadi.



Bu yerda "ismingni" degan so'z — bu o'zgaruvchi, o'qituvchi kimga qarayotgani esa — bu `this`.

💡

`this` — bu obyektning o'z-o'ziga ishora qilishi. U har doim klassning **metodlari ichidagina** mavjud bo'ladi (statik metodlardan tashqari).

### 3.2 Ismlar to'qnashuvi (Naming Conflict) va yechimi

Agar sizda `ism` degan o'zgaruvchi bo'lsa va funksiya parametri ham `ism` deb nomlansa, kompyuter qaysi biri qaysi ekanini ajrata olmay qoladi. U eng "yaqin" o'zgaruvchini (ya'ni parametrni) oladi.

**Xato kod misoli:**
    
    
    class Talaba {
    public:
        string ism;
    
        void setIsm(string ism) {
            ism = ism; // BU XATO! Kompyuter parametrni parametrga o'zlashtiradi.
                       // Klassning o'zgaruvchisi o'zgarmay qolaveradi.
        }
    };

**Yechim:**`**this**`**orqali ajratish**

`this->` prefiksi kompyuterga: **" Bu o'zgaruvchi hozirgi klassga tegishli"** deb aniq ko'rsatma beradi. `this` ishlatilmagan o'zgaruvchi esa funksiya parametri deb qabul qilinadi.

**To 'g'ri kod misoli:**
    
    
    class Talaba {
    public:
        string ism;
    
        void setIsm(string ism) {
            // this->ism — bu klassning a'zosi
            // ism — bu funksiyaga kelgan parametr
            this->ism = ism; 
        }
    };

💡

`this->` — bu **" Mening ichimdagi ..."** degan ma'noni beradi.

  * `this->yosh = yosh;` — mening ichimdagi `yosh` o'zgaruvchisiga, tashqaridan kelgan `yosh` qiymatini ber.



### 3.3 Method Chaining — `this` yordamida metodlar zanjiri

Bu mavzu C++ tilida kodni juda chiroyli va qisqa yozish imkonini beradi. Odatda biz har bir funksiyani alohida qatorda chaqiramiz. **Method Chaining** esa ularni xuddi zanjirdek bir-biriga ulab yuboradi.

**Oddiy chaqirish & zanjirli chaqirish**

Tasavvur qiling, bizda `Robot` klassi bor. Uni sozlash uchun quyidagicha yozishimiz mumkin:

  * **Oddiy usul:**
        
        myRobot.setName("Titan");
        myRobot.setVersion(2.0);
        myRobot.setPower(100);




  * **Zanjirli usul (Method Chaining):**
        
        myRobot.setName("Titan").setVersion(2.0).setPower(100);




### Bu qanday ishlaydi?

Bunday zanjir hosil qilish uchun har bir `set` funksiyasi o'z ishini bajarib bo'lgach, **obyektning o 'zini (manzilini)** qaytarishi kerak. Shunda keyingi funksiya o'sha qaytib kelgan obyekt ustida ishlashni davom ettiradi.

Buning uchun bizga ikki narsa kerak:

  1. Funksiya turi sifatida klass nomini va `&` (reference) belgisini yozish.



  2. Funksiya oxirida `return *this;` (mening o'zimni qaytar) deb yozish.



### Kod misolida tushunish:
    
    
    #include <iostream>
    #include <string>
    using namespace std;
    
    class Robot {
    private:
        string name;
        int power;
    
    public:
        // E'tibor bering: Robot& - bu klass turidagi silka qaytaradi
        Robot& setName(string name) {
            this->name = name;
            return *this; // Obyektning o'zini qaytaryapmiz
        }
    
        Robot& setPower(int power) {
            this->power = power;
            return *this; // Obyektning o'zini qaytaryapmiz
        }
    
        void info() {
            cout << name << " quvvati: " << power << "%" << endl;
        }
    };
    
    int main() {
        Robot bot;
        
        // Zanjir hosil qilamiz:
        bot.setName("Optimus").setPower(95).info();
    
        return 0;
    }

### Nima uchun `this`?

  * `this` — bu obyektning **manzili** (ko'rsatkich).



  * `*this` — bu o'sha manzildagi **obyektning o 'zi**.



💡

`return *this;` — bu "Men o'zimni qaytarayapman" degan ma'noni anglatadi. Shunday qilib, keyingi metod ham xuddi shu obyekt ustida ishlashni davom ettira oladi.


\newpage

![](https://www.notion.so/icons/gears_green.svg)

# Merosxo‘rlik tushunchasi. Kodni qayta ishlatish (Reusability).

## Merosxo'rlik tushunchasi

C++ dasturlash tilida **merosxo 'rlik (inheritance)** — bu **bir klassning boshqa klassning xususiyatlari va metodlarini o 'zlashtirishi** imkonini beradigan mexanizm hisoblanadi. OOP (Object Oriented Programming) ning asosiy tamoyillaridan biri bo'lib, u **kodni qayta ishlatish (code reuse)** va **klasslar o 'rtasida ierarxiya yaratish** imkonini beradi.

Oddiy qilib aytganda, yangi klass yaratishda hamma narsani boshidan yozish shart emas. Agar oldindan yaratilgan klass sizga kerakli funksionallikning bir qismini allaqachon bajarayotgan bo'lsa, yangi klass o'sha klassdan **meros olishi** mumkin.

Bu jarayonda ikki asosiy tushuncha mavjud:

  * **Base class (bazaviy klass)** — xususiyatlari meros qilib olinadigan klass



  * **Derived class (hosila klass)** — bazaviy klassdan meros oladigan klass



Hosila klass bazaviy klassdagi **o 'zgaruvchilarni (fields)** va **metodlarni (functions)** ishlata oladi.

### 1.1. U dasturlashdagi qanday asosiy muammolarni hal qiladi?

  1. **Kodni qayta ishlatish (Code Reusability):** Dasturlashda ko'pincha turli xil ob'yektlar o'xshash xususiyatlarga ega bo'ladi. Har bir ob'yekt uchun bir xil kodni qayta-qayta yozavermaslik uchun, umumiy xususiyatlar bitta asosiy sinfga jamlanadi. Boshqa sinflar esa shu kodni shunchaki "meros qilib" oladi.



  2. **Kod takrorlanishining oldini olish (DRY - Don 't Repeat Yourself):** Agar kod takrorlansa va kelajakda o'zgartirish kiritish kerak bo'lsa, uni har bir joyda alohida tahrirlab chiqishga to'g'ri keladi. Merosxo'rlikda esa faqat asosiy sinfdagi kodni o'zgartirish kifoya qiladi, bu esa xatolar (bug) kelib chiqish ehtimolini kamaytiradi.



  3. **Mantiqiy iyerarxiya va tartib:** Dastur arxitekturasini real hayotdagi ob'yektlar munosabatiga moslashtirishga yordam beradi. Ya'ni mantiqiy "is-a" (bu - shunday) munosabatini quradi. Masalan, "Mashina - bu Transport vositasi".



### 1.2. Asosiy sinf va Hosila sinf

OOP da sinflar iyerarxiyasi daraxtsimon tuzilmani tashkil qiladi. Bu tuzilmada sinflar asosan ikki turga bo'linadi:

**1\. Asosiy sinf (Base yoki Parent class):**

  * **Vazifasi:** Bir nechta boshqa sinflar uchun umumiy bo'lgan xususiyat (o'zgaruvchilar) va xatti-harakatlarni (metodlar) o'zida jamlagan "shablon" hisoblanadi.



  * **Xususiyati:** Asosiy sinf o'zidan qaysi sinflar meros olayotganini (ya'ni o'zining "farzandlarini") umuman bilmaydi. U ko'proq mavhum va umumiy tushunchani anglatadi.



**2\. Hosila sinf (Derived yoki Child class):**

  * **Vazifasi:** Asosiy sinfning barcha ruxsat etilgan xususiyat va metodlarini tayyor holda oladi hamda o'zining ustiga qo'shimcha, o'ziga xos bo'lgan yangi xususiyatlarni qo'shadi.



  * **Xususiyati:** Hosila sinf o'zining asosiy (ota) sinfini aniq biladi. U umumiy tushunchaning xususiylashtirilgan, aniqroq ko'rinishi hisoblanadi.



* * *

## C++ da merosxo'rlik sintaksisi

C++ da merosxo'rlik quyidagi sintaksis orqali yoziladi:
    
    
    class DerivedClass : access_modifier BaseClass
    {
    };

Bu yerda:

  * **DerivedClass** — hosila klass



  * **BaseClass** — bazaviy klass



  * **access_modifier** — meros turi (`public`, `protected`, `private`)



### 2.1. Amaliy misol

Tasavvur qiling, sizda `Inson` va `Talaba` sinflari bor. Har bir talaba baribir inson hisoblanadi (is-a munosabati). Demak, `Talaba` sinfi `Inson` sinfidan meros olishi mantiqan to'g'ri.
    
    
    #include <iostream>
    #include <string>
    using namespace std;
    
    // Asosiy (Base) sinf
    class Inson {
    public:
        string ism;
        int yosh;
    
        void malumotKorsat() {
            cout << "Ismi: " << ism << ", Yoshi: " << yosh << endl;
        }
    };
    
    // Hosila (Derived) sinf - Inson sinfidan meros olyapti
    class Talaba : public Inson {
    public:
        string universitetNomi;
    
        void oqishJoyi() {
            cout << ism << " " << universitetNomi << " da o'qiydi." << endl;
        }
    };
    
    int main() {
        Talaba talaba1;
        // 'ism' va 'yosh' Inson sinfidan meros bo'lib o'tdi
        talaba1.ism = "Aziz"; 
        talaba1.yosh = 20;
        talaba1.universitetNomi = "TATU";
    
        // Meros olingan metodni chaqirish
        talaba1.malumotKorsat(); 
        
        // O'zining metodini chaqirish
        talaba1.oqishJoyi();     
    
        return 0;
    }

Yuqoridagi misolda `Talaba` sinfi ichida `ism`, `yosh` o'zgaruvchilarini yoki `malumotKorsat()` metodini qaytadan yozib o'tirmadik. Biz ularni shunchaki `Inson` sinfidan meros qilib oldik va faqat talabaga xos bo'lgan `universitetNomi` degan yangi xususiyat qo'shdik.

* * *

## Ruxsat berish darajalari (Access Modifiers) va meros olish turlari

Bu mavzuni to'liq tushunish uchun avvalo sinf a'zolarining (o'zgaruvchi va metodlarning) ruxsat darajalarini, so'ngra **meros olish turini** (Inheritance mode) farqlash kerak.

### 3.1. Sinf a'zolarining ruxsat darajalari

Asosiy sinf ichida ma'lumotlar 3 xil qutida saqlanishi mumkin:

  * `**public**`**(Ochiq):** Bu a'zolarga hamma joydan (sinf ichidan, hosila sinfdan va `main` funksiyasidan) to'g'ridan-to'g'ri murojaat qilish mumkin.



  * `**private**`**(Yopiq):** Faqat va faqat o'sha sinfning o'z ichidan murojaat qilish mumkin. **Eng muhim qoida:** Hosila sinf asosiy sinfning `private` a'zolarini o'zlashtiradi, lekin ularga _to 'g'ridan-to'g'ri murojaat qila olmaydi_. Ular faqat asosiy sinfning `public` yoki `protected` metodlari orqali boshqariladi.



  * `**protected**`**(Himoyalangan):** Bu maxsus merosxo'rlik uchun yaratilgan daraja. U tashqaridan (masalan, `main` dan) xuddi `private` kabi yopiq bo'ladi. Ammo **hosila sinflar ichidan** unga bemalol murojaat qilish ruxsat etiladi.



### 3.2. Meros olish turlari (Inheritance Mode)

Hosila sinf asosiy sinfdan meros olayotganda, qaysi yo'l bilan meros olishini ko'rsatadi (masalan, `class Hosila : public Asosiy`). Bu asosiy sinfdan kelayotgan a'zolarning hosila sinfda qanday maqomga ega bo'lishini belgilab beradi.

Quyidagi jadval orqali bu jarayonni oson vizualizatsiya qilish mumkin:

**Asosiy sinfdagi a 'zo**| `**public**`**meros olinganda**| `**protected**`**meros olinganda**| `**private**`**meros olinganda**  
---|---|---|---  
  
`**public**` a'zolar| `public` bo'lib qoladi| `protected` ga aylanadi| `private` ga aylanadi  
  
`**protected**` a'zolar| `protected` bo'lib qoladi| `protected` bo'lib qoladi| `private` ga aylanadi  
  
`**private**` a'zolar| Murojaat qilib bo'lmaydi| Murojaat qilib bo'lmaydi| Murojaat qilib bo'lmaydi  
  
💡

Eslatma: Dasturlash amaliyotida 95% hollarda `**public**` meros olish turidan foydalaniladi, chunki **" … is a …"** munosabatini faqat shu tur to'liq ifodalay oladi.

### 3.3. Amaliy kod misoli (`protected` qanday ishlaydi?)
    
    
    #include <iostream>
    #include <string>
    using namespace std;
    
    class Shaxs {
    private:
        string maxfiyParol; // Hosila sinf bunga to'g'ridan-to'g'ri kira OLMAYDI
        
    protected:
        int yosh; // Hosila sinf kira oladi, lekin main() kira olmaydi
        
    public:
        string ism; // Hamma kira oladi
        
        void parolOrnat(string p) {
            maxfiyParol = p; // private a'zoga faqat o'zining metodi orqali kiriladi
        }
    };
    
    // public usulida meros olish
    class Oqituvchi : public Shaxs {
    public:
        void malumotKirit() {
            ism = "Alisher";   // Ruxsat bor (public)
            yosh = 35;         // Ruxsat bor (protected)
            
            // maxfiyParol = "12345"; // XATO! private a'zoga to'g'ridan-to'g'ri ruxsat yo'q
            parolOrnat("12345");      // TO'G'RI! public metod orqali qiymat berish
        }
        
        void korsatish() {
            cout << "Ism: " << ism << ", Yosh: " << yosh << endl;
        }
    };
    
    int main() {
        Oqituvchi ustoz;
        ustoz.ism = "Vali"; // TO'G'RI: public
        
        // ustoz.yosh = 40; // XATO: protected a'zoga tashqaridan (main) kirib bo'lmaydi
        
        ustoz.malumotKirit();
        ustoz.korsatish();
    
        return 0;
    }
    
    

**Xulosa qilib aytganda:** Agar biror ma'lumot tashqi dunyodan yopiq bo'lishini, lekin kelajakda undan meros oladigan sinflar uchun ochiq bo'lishini xohlasangiz, uni `**protected**` qilasiz.

* * *

## Konstruktor va Destruktorlarning ishlash ketma-ketligi

Merosxo'rlik zanjirida ob'yekt yaratilganda va dastur yakunlanib ob'yekt xotiradan o'chirilayotganda, konstruktor va destruktorlar qat'iy bir qonuniyat asosida ishlaydi.

Buni bino qurish va uni buzish jarayoniga o'xshatish mumkin: binoni qurishda avval poydevor (Asosiy sinf) quyiladi, keyin ustki qavatlar (Hosila sinf) quriladi. Binoni buzishda esa avval ustki qavatlar (Hosila sinf) buziladi, eng oxirida poydevor (Asosiy sinf) buziladi.

### 4.1. Konstruktorlarning ishlash tartibi (Yuqoridan pastga)

Hosila sinfdan ob'yekt yaratganingizda, avvalo uning **Asosiy sinfi (Base class) konstruktori** ishga tushadi. Undan keyingina **Hosila sinf (Derived class) konstruktori** ishlaydi.

  * **Sababi:** Hosila sinf o'zining ishlashi davomida Asosiy sinfdan meros qilib olingan o'zgaruvchilardan foydalanishi mumkin. Shuning uchun, avval o'sha meros olinayotgan qism to'liq tayyor bo'lishi, xotiradan joy olib, boshlang'ich qiymatlarga ega bo'lishi shart.



### 4.2. Destruktorlarning ishlash tartibi (Pastdan yuqoriga)

Ob'yektning yashash tsikli tugab, xotiradan o'chirilayotganda jarayon teskarisiga aylanadi. Avval **Hosila sinf destruktori** , eng oxirida esa **Asosiy sinf destruktori** ishlaydi.

  * **Sababi:** Hosila sinf o'ziga tegishli bo'lgan resurslarni (masalan, dinamik xotira, ochiq fayllar) o'zi tozalashi kerak. Agar avval Asosiy sinf o'chirilib ketsa, Hosila sinf havoda osilib qoladi va uning ichidagi meros olingan ma'lumotlarga murojaat qilib bo'lmay qoladi.



### 4.3. Amaliy kod misoli

Bu jarayonni quyidagi oddiy kod orqali yaqqol ko'rish mumkin:
    
    
    #include <iostream>
    using namespace std;
    
    // Asosiy sinf
    class Asosiy {
    public:
        Asosiy() {
            cout << "1. Asosiy sinf konstruktori ishladi." << endl;
        }
        
        ~Asosiy() {
            cout << "4. Asosiy sinf destruktori ishladi." << endl;
        }
    };
    
    // Hosila sinf
    class Hosila : public Asosiy {
    public:
        Hosila() {
            cout << "2. Hosila sinf konstruktori ishladi." << endl;
        }
        
        ~Hosila() {
            cout << "3. Hosila sinf destruktori ishladi." << endl;
        }
    };
    
    int main() {
        cout << "--- Obyekt yaratilmoqda ---" << endl;
        Hosila obyekt; // Shu yerda konstruktorlar zanjiri ishga tushadi
        
        cout << "--- Dastur tugamoqda ---" << endl;
        // main funksiyasi tugashi bilan obyekt o'chiriladi va destruktorlar ishlaydi
        return 0;
    }

Dastur natijasi quyidagicha bo'ladi:
    
    
    --- Obyekt yaratilmoqda ---
    1. Asosiy sinf konstruktori ishladi.
    2. Hosila sinf konstruktori ishladi.
    --- Dastur tugamoqda ---
    3. Hosila sinf destruktori ishladi.
    4. Asosiy sinf destruktori ishladi.

### 4.4. Muhim qoida: parametrli konstruktorlar

Agar Asosiy sinf parametrli konstruktorga ega bo'lsa (ya'ni qiymat qabul qilsa), Hosila sinf yaratilayotganda bu qiymatni qanday berish kerak? Bunda **Member Initializer List** (A'zolarni initsializatsiya qilish ro'yxati) dan foydalaniladi:
    
    
    class Asosiy {
    public:
        Asosiy(int x) { cout << "Asosiy qiymat: " << x << endl; }
    };
    
    class Hosila : public Asosiy {
    public:
        // Hosila sinf konstruktori Asosiy sinf konstruktorini maxsus chaqirmoqda
        Hosila(int x, int y) : Asosiy(x) { 
            cout << "Hosila qiymat: " << y << endl; 
        }
    };

* * *

## Metodlarni qayta aniqlash (Method Overriding)

Tasavvur qiling, Asosiy sinfda biror harakatni amalga oshiradigan metod bor. Hosila sinf ham shu harakatni bajarishi kerak, lekin **o 'ziga xos usulda**. Ana shunday holatda Hosila sinf Asosiy sinfdagi metodni xuddi o'sha nom, xuddi o'sha parametrlar va xuddi o'sha qaytarish turi bilan qaytadan yozadi. Bu jarayon **Method Overriding (Metodlarni qayta aniqlash)** deb ataladi.

**Nima uchun kerak?**

Kodni umumlashtirish (Asosiy sinfda qolip yaratish) va shu bilan birga har bir ob'yektga individual xususiyat berish (Hosila sinfda aniq ishlash mantiqini yozish) uchun.

### 5.1. Asosiy sinfdagi asl metodga qanday murojaat qilinadi?

Hosila sinfda metodni qayta yozganimizdan so'ng, Asosiy sinfdagi asl metod "yashirinib" qoladi. Hosila sinf ob'yekti orqali chaqirilganda, faqat yangi yozilgan metod ishlaydi.

Lekin ba'zida bizga baribir Asosiy sinfdagi eski metod ham kerak bo'lib qoladi. Uni chaqirish uchun **Scope Resolution Operator (**`**::**`**)**(Qamrovni aniqlash operatori) dan foydalaniladi.

Sintaksis: 
    
    
    AsosiySinfNomi::metodNomi();

### 5.2. Amaliy kod misoli

Talabalarga tushuntirishda ko'pincha "Overloading" (metodlarni yuklash) va "Overriding" (qayta aniqlash) tushunchalari chalkashib ketadi. Quyidagi misol ayni Overriding jarayonini va asl metodni chaqirishni yaqqol ko'rsatadi:
    
    
    #include <iostream>
    using namespace std;
    
    // Asosiy sinf
    class Hayvon {
    public:
        void ovozChiqarish() {
            cout << "Hayvon qandaydir umumiy ovoz chiqarmoqda..." << endl;
        }
    };
    
    // Hosila sinf
    class Kuchuk : public Hayvon {
    public:
        // 1. Asosiy sinfdagi metodni override qilish (qayta aniqlash)
        void ovozChiqarish() {
            cout << "Kuchuk vovullamoqda: Vov-vov!" << endl;
        }
    
        // 2. Ichki metod orqali asl metodni chaqirish
        void eskiOvozniChaqirish() {
            cout << "Asl metodni chaqiramiz: ";
            Hayvon::ovozChiqarish(); // '::' operatori orqali murojaat
        }
    };
    
    int main() {
        Kuchuk oqtoy;
        
        // Bu Hosila sinfdagi yangi metodni ishga tushiradi
        oqtoy.ovozChiqarish(); 
        
        cout << "----------------------" << endl;
        
        // Bu yordamchi metod orqali eski metodni ishga tushiradi
        oqtoy.eskiOvozniChaqirish();
        
        cout << "----------------------" << endl;
        
        // Yoki main() funksiyasi ichidan to'g'ridan-to'g'ri eski metodni chaqirish:
        cout << "Main ichidan to'g'ridan-to'g'ri: ";
        oqtoy.Hayvon::ovozChiqarish(); 
    
        return 0;
    }

**Dastur natijasi:**
    
    
    Kuchuk vovullamoqda: Vov-vov!
    ----------------------
    Asl metodni chaqiramiz: Hayvon qandaydir umumiy ovoz chiqarmoqda...
    ----------------------
    Main ichidan to'g'ridan-to'g'ri: Hayvon qandaydir umumiy ovoz chiqarmoqda...

## 5.3. Muhim farq: Overloading va Overriding

  * **Overloading:** Bitta sinfning ichida bir xil nomli, lekin _parametrlari har xil_ bo'lgan metodlar yaratish.



  * **Overriding:** Asosiy va Hosila sinflar o'rtasida bir xil nomli va _parametrlari ham bir xil_ bo'lgan metodni qayta yozish.




\newpage

![](https://www.notion.so/icons/fireworks_green.svg)

# Polimorfizm va Virtual funksiyalar.

**Polimorfizm** termini yunoncha "poly" (ko‘p) va "morph" (shakl) so‘zlaridan tashkil topgan bo‘lib, "ko‘p shakllilik" ma’nosini anglatadi. Kompyuter fanlari va dasturlash metodologiyasida **polimorfizm** -bu turli tipli obyektlarga yagona interfeys orqali murojaat qilish imkoniyatidir.

Ilmiy nuqtai nazardan polimorfizm dasturiy ta’minotni yanada yuqori darajada **abstrakt**(ya’ni batafsil narsalarni yashiradigan) qiladi. Boshqacha aytganda, dasturning asosiy qismi “bu nima qilishi kerak”ni biladi, lekin “buni qanday amalga oshirish kerak” degan batafsil ichki mexanizmni bilishga majbur emas.

### Eng muhim qismi - **ajratish (decoupling)** :

Polimorfizm tizimning qolgan qismini **obyektning aniq (konkret) realizatsiyasidan ajratib qo‘yadi**.

Ya’ni:

  * Dasturning bir qismi faqat **umumiy shartnoma** (interfeys) bilan ishlaydi.



  * Har xil obyektlar o‘zining ichki “qanday qilish” usulini o‘zi hal qiladi.



  * Natijada, siz biror joyni o‘zgartirsangiz, butun dastur buzilmaydi.



### Oddiy hayotiy misol:

Avtomobil haydashni tasavvur qiling. Siz faqat “gaz pedalini bosish”ni bilasiz (bu - yagona interfeys).  
Pedal ostida benzinli, elektr yoki gibrid dvigatel bo‘lsa ham, sizga farqi yo‘q - pedal bir xil ishlaydi.  
Bu yerda **polimorfizm** dvigatelning ichki tuzilishini sizdan ajratib qo‘yadi. Shuning uchun mashinani yangi modelga almashtirsangiz ham, haydash usulingiz o‘zgarmaydi.

**Xulosa:**  
Polimorfizm kodni “qattiq bog‘lanish”dan qutqarib, uni **moslashuvchan va kengaytiriladigan** qiladi. Bu zamonaviy dasturlashning eng kuchli vositalaridan biri - chunki katta loyihalarda kodni doimiy ravishda o‘zgartirish va kengaytirish kerak bo‘ladi.

* * *

### 1.2. Polimorfizmning dasturlashdagi o‘rni va ahamiyati

Polimorfizm bo‘lmagan taqdirda, dasturchi har bir yangi ma’lumot turi uchun alohida funksiyalar yoki mantiqiy shartlar (`if-else` yoki `switch-case`) yozishiga to‘g‘ri kelardi(_quyida batafsil kod bilan tushuntirilgan_). Polimorfizm quyidagi strategik afzalliklarni taqdim etadi:

  * **Kodning qayta ishlatilishi (Reusability):** Umumiy interfeys yoziladi va u ko‘plab turli klasslar uchun xizmat qiladi.



  * **Ochiqlik/Yopiqlik tamoyili (Open/Closed Principle):** Tizim yangi funksionallik qo‘shish uchun ochiq, lekin mavjud kodni o‘zgartirish uchun yopiq bo‘ladi.



  * **Murakkablikni boshqarish:** Dasturchi "qanday bajarish" (implementation) haqida emas, balki "nima qilish" (interface) haqida qayg‘uradi.



**Open/Closed Principle (Ochiqlik/Yopiqlik tamoyili) — batafsil va sodda tushuntirish**

Bu tamoyil dasturlashdagi **SOLID** tamoyillarining ikkinchisi (O harfi) bo‘lib, Robert C. Martin (Uncle Bob) tomonidan 2000-yillarda taklif qilingan. U zamonaviy dasturlashning eng muhim qoidalaridan biri hisoblanadi.

### Oddiy til bilan aniq ta’rifi:

> **Dasturiy ta’minotning har qanday komponenti (class, modul, funksiya va h.k.) yangi funksiyalarni qo‘shish uchun ochiq bo‘lishi kerak, lekin mavjud kodni o‘zgartirish uchun yopiq bo‘lishi kerak.**

Ya’ni:

  * **Ochiq (Open)** = Yangi xususiyat yoki yangi turdagi ob’yekt qo‘shish oson bo‘lsin.



  * **Yopiq (Closed)** = Allaqaqon yozilgan va sinovdan o‘tgan kodni hech qachon o‘zgartirmaslik kerak.



Open/Closed Principle — “Yangi narsalarni qo‘shish uchun faqat yangi kod yoz, eski kodga qo‘l tegizma” degan qoida. Polimorfizm (virtual funksiyalar, interfeyslar) esa bu qoidani C++ da eng oson va toza amalga oshirish usulidir.

* * *

### 1.3. Polimorfizmning tasnifi (Taxonomiyasi)

C++ va zamonaviy dasturlash tillarida polimorfizm asosan ikki yirik guruhga bo‘linadi:

#### Statik Polimorfizm (Compile-time Polymorphism)

Statik polimorfizmda qaysi funksiya yoki metod chaqirilishi **kompilyatsiya jarayonida** aniqlanadi. Bu "Erta bog‘lanish" (**Early Binding**) deb ham ataladi.

  * **Funksiyalarni qayta yuklash (Function Overloading):** Bir xil nomli, ammo parametrlari soni yoki turi bilan farq qiluvchi funksiyalar.



  * **Operatorlarni qayta yuklash (Operator Overloading):** Standart operatorlarning (`+`, , , `<<`) maxsus klasslar uchun yangi ma’no kasb etishi.



  * **Parametrik Polimorfizm (Templates):** Tipdan mustaqil algoritmlar yaratish.



#### Dinamik Polimorfizm (Run-time Polymorphism)

Dinamik polimorfizmda qaysi funksiya bajarilishi dastur **ishlab turgan vaqtda (runtime)** obyektning haqiqiy turiga qarab aniqlanadi. Bu "Kech bog‘lanish" (**Late Binding**) deb ataladi va asosan **Virtual funksiyalar** yordamida amalga oshiriladi.

* * *

### 1.4. Statik va Dinamik polimorfizmning qiyosiy tahlili

Quyidagi jadvalda ushbu ikki yondashuvning texnik farqlari keltirilgan:

**Xususiyat**| **Statik Polimorfizm**| **Dinamik Polimorfizm**  
---|---|---  
  
**Bog 'lanish vaqti**| Kompilyatsiya vaqtida| Dastur ijrosi (Runtime) vaqtida  
  
**Mexanizm**|  Overloading, Templates| Virtual functions, Inheritance  
  
**Tezkorlik**|  Yuqori (chunki manzil oldindan ma'lum)| Bir oz pastroq (VTable orqali qidirish)  
  
**Moslashuvchanlik**|  Chegaralangan| Juda yuqori  
  
**Xotira sarfi**|  Kamroq| Ko'proq (VTable va VPTR hisobiga)  
  
* * *

**1.5. "Yagona interfeys — ko'p shakllilik" tamoyili**  
Polimorfizmning mohiyatini matematik tarzda quyidagicha ifodalash mumkin:  
Faraz qilaylik, bizda _**A**_ asosiy klassi va undan meros olgan _**B**_ hamda _**C**_ klasslari mavjud. Agar _f_ funksiyasi _**A**_ turidagi ko‘rsatkichni qabul qilsa: 

f(A∗ptr)f(A* ptr)f(A∗ptr)﻿

Dastur ijrosi vaqtida `ptr` obyekti _**B**_ ga ham, _**C**_ ga ham ishora qilishi mumkin va _**f**_ funksiyasi o‘zini har bir holatda turlicha tutadi: 

f(ptr)−>Executef(ptr) -> Executef(ptr)−>Execute﻿ B::method() B::method()B::method()﻿ or C::method()C::method()C::method()﻿

Ushbu mexanizm dasturiy ta’minot iyerarxiyasini barpo etishda poydevor vazifasini o‘taydi. Keyingi boblarda biz ushbu nazariyani amaliyotga ko‘chirish uchun C++ tilining maxsus instrumentlari — virtual funksiyalar va ko‘rsatkichlar bilan ishlashni batafsil ko‘rib chiqamiz.

* * *

## Statik Polimorfizm (Kompilyatsiya vaqtidagi bog‘lanish)

Statik polimorfizm — bu dastur hali ishga tushmasidan oldin, ya’ni kodimiz kompilyatsiya qilinayotgan vaqtda qaysi funksiya ishlashini aniqlab olishdir. Buni "Erta bog‘lanish" (**Early Binding**) deb ham atashadi.

### 2.1. Funksiyalarni qayta yuklash (Function Overloading)

Bu statik polimorfizmning eng keng tarqalgan turi. Bir xil nomli, lekin turli vazifalarni bajaruvchi funksiyalarni yaratishni anglatadi.

**Hayotiy misol:** "Chizmoq" buyrug‘ini olaylik. Agar sizga "Aylana chiz" desam, siz aylanaga xos parametrlarni (radius) ishlatasiz. Agar "To‘rtburchak chiz" desam, boshqa parametrlarni (bo‘yi va eni) ishlatasiz. Buyruq bitta ("Chiz"), lekin bajarilish usuli har xil.
    
    
    #include <iostream>
    using namespace std;
    
    class Hisoblagich {
    public:
        // Ikkita butun sonni qo'shish
        int qoshish(int a, int b) {
            return a + b;
        }
    
        // Uchta butun sonni qo'shish
        int qoshish(int a, int b, int c) {
            return a + b + c;
        }
    
        // Ikkita haqiqiy (double) sonni qo'shish
        double qoshish(double a, double b) {
            return a + b;
        }
    };

Bu yerda kompilyator qaysi `qoshish` funksiyasini ishlatishni siz bergan argumentlar soni va turiga qarab **oldindan** bilib oladi.

* * *

### 2.2. Operatorlarni qayta yuklash (Operator Overloading)

C++ tilida biz standart operatorlarni (`+`, `-`, `*`, `<<`) o‘zimiz yaratgan klasslar uchun ham ishlatishimiz mumkin. Bu kodni o‘qishni ancha osonlashtiradi.

**Misol:** Ikkita kompleks sonni qo‘shish kerak bo‘lsin. `son1.add(son2)` deb yozgandan ko‘ra, oddiygina `son1 + son2` deb yozish tabiiyroq ko‘rinadi.

* * *

### 2.3. Shablonlar (Templates)

Andozalar bizga shunday funksiya yoki klass yaratishga imkon beradiki, u har qanday ma’lumot turi (`int`, `float`, `double`) bilan birdek ishlayveradi. Bu ham statik polimorfizmga kiradi, chunki kompilyator har bir ma’lumot turi uchun funksiyaning alohida nusxasini o‘zi avtomatik yaratib chiqadi.
    
    
    template <typename T>
    T maksimal(T a, T b) {
        return (a > b) ? a : b;
    }
    
    // Ishlatilishi:
    maksimal(10, 20);       // int uchun ishlaydi
    maksimal(5.5, 2.1);     // double uchun ishlaydi

* * *

### 2.4. Nima uchun "Erta bog‘lanish"?

Statik polimorfizmda barcha qarorlar **kompilyator** tomonidan qabul qilinadi. Dastur ishga tushganida ("Runtime"), qaysi kod segmenti bajarilishi allaqachon aniq bo‘ladi. Bu dasturning juda tez ishlashini ta’minlaydi, chunki qo‘shimcha qidirish jarayonlariga vaqt sarflanmaydi.

**Xulosa:**

  * **Afzalligi:** Tezkorlik (speed).



  * **Kamchiligi:** Dastur ishga tushgandan keyin o‘zgaruvchan (dinamik) qarorlar qabul qila olmaydi.



* * *

## Dinamik Polimorfizm va Vorislik (Inheritance)

Dinamik polimorfizm — bu dastur **ishlab turgan vaqtda (Runtime)** qaysi funksiya chaqirilishini aniqlashdir. Bu asosan klasslar o'rtasidagi vorislik munosabatlariga tayanadi.

#### 3.1. Ko'rsatkichlar va Vorislikning o'zaro bog'liqligi

C++ tilining juda muhim qoidasi bor: **Asosiy klass (Base class) turidagi ko 'rsatkich orqali uning istalgan hosilaviy klass (Derived class) obyektiga murojaat qilish mumkin.**

**Sodda misol:**  
Universitetda har bir **Student** (Talaba) aslida bir **User** (Foydalanuvchi) hisoblanadi. Shuning uchun tizimda talabani "Foydalanuvchi" sifatida ro'yxatga olishimiz mumkin.
    
    
    User* u = new Student(); // Bu mutlaqo to'g'ri kod!

#### 3.2. Muammo: Nega bizga polimorfizm kerak?

Tasavvur qiling, bizda barcha foydalanuvchilarning ma'lumotlarini ekranga chiqaradigan funksiya bor. Har bir foydalanuvchi turiga qarab (Talaba bo'lsa - baholari, O'qituvchi bo'lsa - fani) turlicha ma'lumot chiqishi kerak.

**Keling, virtual funksiyalarsiz kodni ko 'ramiz:**
    
    
    #include <iostream>
    #include <string>
    using namespace std;
    
    // Ota klass
    class User {
    public:
        void info() {
            cout << "Bu tizim foydalanuvchisi." << endl;
        }
    };
    
    // Farzand klass
    class Student : public User {
    public:
        void info() {
            cout << "Bu talaba. Uning o'rtacha bali: 4.5" << endl;
        }
    };
    
    int main() {
        User* userPtr;      // Ota klass ko'rsatkichi
        Student s;          // Talaba obyekti
    
        userPtr = &s;       // Ko'rsatkichni talabaga yo'naltirdik
    
        // DIQQAT: Mana shu joyda muammo chiqadi!
        userPtr->info(); 
    
        return 0;
    }

**Natija:**`Bu tizim foydalanuvchisi` chiqadi.

**Kutilgan natija:**`Bu talaba. Uning o'rtacha bali: 4.5` chiqishi kerak edi.

#### 3.3. Nima uchun bunday bo'ldi? (Erta bog'lanish)

Kompilyator kodni o'qiyotganda shunday o'ylaydi:

> "Menga `userPtr` degan ko'rsatkich berildi. Uning turi `User` klassiga tegishli. Demak, men `User` klassidagi `info()` funksiyasini chaqiraman."

Kompilyator ko'rsatkichning ichida **haqiqatda kim turganiga** (Talabami yoki O'qituvchimi) qaramaydi. U faqat ko'rsatkichning **turiga** qaraydi. Buni dasturlashda **Erta bog 'lanish (Early Binding)** deyiladi.

### 3.4. Bu muammo qachon halal beradi?

Agar sizda 1000 ta foydalanuvchi bo'lsa va ularning ichida talabalar, o'qituvchilar, adminlar aralash bo'lsa, siz bitta sikl (`loop`) ichida hamma uchun `info()` funksiyasini chaqirmoqchi bo'lsangiz, hammasi uchun bir xil "Bu tizim foydalanuvchisi" degan yozuv chiqaveradi. Bu esa xato.

Bizga shunday mexanizm kerakki, u ko'rsatkichning turiga emas, **ko 'rsatkich ishora qilib turgan obyektning asl turiga** qarab ish tutsin.

* * *

## Virtual funksiyalar — Polimorfizmning asosi

Oldingi bobda ko'rdikki, ota klass ko'rsatkichi har doim o'zining funksiyasini chaqirishga harakat qilar ekan. Dasturimiz ko'rsatkich ishora qilib turgan **haqiqiy obyektni** (Talabami yoki O'qituvchimi) tanishi uchun bizga **Virtual funksiyalar** kerak.

#### 4.1. `virtual` kalit so'zi

`virtual` so'zi — bu kompilyatorga berilgan maxsus buyruqdir. U: _" Hoy kompilyator, bu funksiyaga hozir tegma, uning qaysi birini ishlatishni dastur ishga tushganda, obyektning turiga qarab aniqlaymiz"_, degan ma'noni anglatadi.

#### 4.2. Muammoning yechimi (Amaliy kod)

Keling, `User` va `Student` misolimizni `virtual` yordamida qayta yozamiz:
    
    
    #include <iostream>
    #include <string>
    using namespace std;
    
    class User {
    public:
        // Funksiya oldiga 'virtual' so'zini qo'shamiz
        virtual void info() {
            cout << "Bu umumiy tizim foydalanuvchisi." << endl;
        }
    };
    
    class Student : public User {
    public:
        // Ota klassdagi funksiyani qayta yozamiz (Override)
        void info() override { 
            cout << "Bu talaba. Uning o'rtacha bali: 4.5" << endl;
        }
    };
    
    class Teacher : public User {
    public:
        void info() override {
            cout << "Bu o'qituvchi. Uning fani: Ma'lumotlar tuzilmasi." << endl;
        }
    };
    
    int main() {
        User* u1 = new Student();
        User* u2 = new Teacher();
    
        u1->info(); // Natija: Bu talaba. Uning o'rtacha bali: 4.5
        u2->info(); // Natija: Bu o'qituvchi. Uning fani: Ma'lumotlar tuzilmasi.
    
        return 0;
    }

#### 4.3. Bu qanday ishladi? (Kech bog'lanish / Late Binding)

Endi `u1->info()` chaqirilganda, kompilyator shunchaki `User` klassiga yugurib bormaydi. U obyektning ichiga qaraydi va u yerda **Student** turganini ko'radi. `virtual` so'zi borligi sababli, u aynan `Student` klassidagi `info()` funksiyasini ishga tushiradi.

Buni **Kech bog 'lanish (Late Binding)** deyiladi, chunki qaror kompilyatsiya vaqtida emas, dastur ishlab turgan vaqtda qabul qilindi.

#### 4.4. `override` spetsifikatori (C++11)

Kodda e'tibor bergan bo'lsangiz, `Student` va `Teacher` klasslarida `override` so'zini ishlatdik. Bu majburiy emas, lekin juda foydali:

  * U kompilyatorga: "Men hozir ota klassdagi funksiyani atayin qayta yozyapman", deb aytadi.



  * Agar siz ota klassdagi funksiya nomini xato yozib qo'ysangiz (masalan, `Info()` o'rniga `infoo()`), kompilyator darrov xato beradi. Bu xavfsizlik uchun kerak.



#### 4.5. Nima uchun bu juda muhim?

Tasavvur qiling, sizda universitetdagi barcha foydalanuvchilar ro'yxati (massiv) bor:
    
    
    User* users[2];
    users[0] = new Student();
    users[1] = new Teacher();
    
    for(int i = 0; i < 2; i++) {
        users[i]->info(); // Har biri o'ziga xos ma'lumotni chiqaradi!
    }

Siz massiv ichida kim borligini bilishingiz shart emas. Har bir obyekt "o'zini tanitishni" o'zi biladi. Mana shu haqiqiy **Polimorfizm**!

* * *

## Ichki mexanizm: VTable va VPTR

Dastur ishga tushganida (Runtime) qaysi funksiya chaqirilishini aniqlash uchun C++ maxsus ma'lumotlar tuzilmasidan foydalanadi.

### 5.1. VTable (Virtual Table) nima?

**VTable** — bu kompilyator tomonidan virtual funksiyalari bor har bir klass uchun yaratiladigan **statik massiv (jadval)**.

  * Agar klassda kamida bitta `virtual` funksiya bo'lsa, kompilyator shu klass uchun bitta VTable yaratadi.



  * Bu jadvalda shu klassga tegishli virtual funksiyalarning **xotiradagi manzillari (address)** saqlanadi.



**Misol:** Bizning `User`, `Student` va `Teacher` klasslarimiz uchun alohida jadvallar tuziladi:

  1. **User VTable:** `User::info()` manzili.



  2. **Student VTable:** `Student::info()` manzili.



  3. **Teacher VTable:** `Teacher::info()` manzili.



### 5.2. VPTR (Virtual Pointer) nima?

**VPTR** — bu virtual funksiyalari bor klassdan olingan har bir **obyekt** ichiga kompilyator tomonidan yashirincha qo'shib qo'yiladigan **ko 'rsatkich (pointer)**.

  * Har safar yangi obyekt olinganda (`new Student()`), u bilan birga yashirin `vptr` ham yaratiladi.



  * Bu `vptr` aynan shu klassga tegishli bo'lgan **VTable** 'ga ishora qilib turadi.



### 5.3. Funksiya chaqirilish jarayoni (Zanjir)

Qachonki biz `u1->info()` deb yozsak, protsessor quyidagi ketma-ketlikni bajaradi:

  1. **Obyektga boradi:** `u1` ishora qilayotgan xotira blokini topadi.



  2. **VPTR 'ni topadi:** Obyekt ichidagi yashirin ko'rsatkichni o'qiydi.



  3. **VTable 'ga o'tadi:** `vptr` orqali tegishli jadvalga (masalan, Student VTable) boradi.



  4. **Manzilni oladi:** Jadval ichidan `info()` funksiyasining xotiradagi aniq manzilini oladi.



  5. **Bajaradi:** O'sha manzilga sakrab, kodni ishga tushiradi.



### 5.4. Xotira va Tezlikka ta'siri

Virtual funksiyalardan foydalanishning "to'lovi" bor:

  * **Xotira sarfi:** Har bir obyekt ichida bitta ko'rsatkich (odatda 8 bayt) uchun qo'shimcha joy ketadi.



  * **Tezlik:** Oddiy funksiyaga qaraganda virtual funksiya bir oz (mikro-soniyalarda) sekinroq ishlaydi, chunki u jadval orqali "qidirish" (lookup) bosqichidan o'tadi.



> **Qiziqarli fakt:** Agar klassingizda hech qanday o'zgaruvchi bo'lmasa-yu, lekin bitta virtual funksiyasi bo'lsa, `sizeof(Klass)` kamida 8 baytni (ko'rsatkich hajmini) ko'rsatadi.

* * *

## Virtual Destruktorlar 

Obyekt bilan ishni tugatganimizdan so'ng, u egallab turgan xotirani bo'shatishimiz kerak. Buning uchun `delete` operatori va **destruktor** ishlatiladi.

#### 6.1. Muammo: Xotira "sizib chiqishi" (Memory Leak)

Agar biz ota klass (`User`) ko'rsatkichi orqali farzand klass (`Student`) obyektini o'chirmoqchi bo'lsak va ota klassning destruktori `virtual` bo'lmasa, kutilmagan holat yuz beradi.

**Keling, xatoli kodni ko 'ramiz:**
    
    
    #include <iostream>
    using namespace std;
    
    class User {
    public:
        User() { cout << "User yaratildi\n"; }
        ~User() { cout << "User o'chirildi (Destruktor)\n"; } // Oddiy destruktor
    };
    
    class Student : public User {
        int* baholar;
    public:
        Student() { 
            baholar = new int[100]; // Dinamik xotira ajratish
            cout << "Student yaratildi va xotira ajratildi\n"; 
        }
        ~Student() { 
            delete[] baholar; // Xotirani bo'shatish
            cout << "Student o'chirildi va xotira tozalandi\n"; 
        }
    };
    
    int main() {
        User* u = new Student();
        delete u; // DIQQAT: Bu yerda nima sodir bo'ladi?
        return 0;
    }

**Natija:**

  1. User yaratildi



  2. Student yaratildi...



  3. **User o 'chirildi (Destruktor)**



**Muammo nimada?** `Student` klassining destruktori ishlamay qoldi! Natijada `baholar` uchun ajratilgan xotira bo'shatilmadi. Bu dastur xotirasining to'lib qolishiga (memory leak) olib keladi.

#### 6.2. Yechim: `virtual` destruktor

Kompilyatorga "avval farzandning destruktorini, keyin otanikini ishlat" deb aytishimiz uchun ota klassning destruktori oldiga `virtual` so'zini qo'shishimiz shart.

**To 'g'rilangan kod:**
    
    
    class User {
    public:
        virtual ~User() { // Virtual destruktor
            cout << "User o'chirildi\n"; 
        }
    };

Endi `delete u;` buyrug'i berilganda, C++ **VTable** orqali qaradi va obyekt aslida `Student` ekanini ko'rib, birinchi bo'lib `~Student()` ni, keyin esa `~User()` ni chaqiradi. Xotira to'liq tozalanadi!

#### 6.3. Oltin qoida

Agar klassingizda kamida bitta `virtual` funksiya bo'lsa yoki bu klassdan kimdir meros olishi ehtimoli bo'lsa — **har doim destruktorni virtual qiling.**

### 6.4. Nima uchun hamma destruktorlar `virtual` emas?

C++ da hech narsa "tekin" emas. Agar destruktorni `virtual` qilsangiz, klassga **VPTR** va **VTable** qo'shiladi (5-bobda ko'rganimizdek). Agar siz meros olishni rejalashtirmagan bo'lsangiz, ortiqcha xotira sarflamaslik uchun destruktor oddiy qoldiriladi.

* * *

## Eng oddiy va amaliy misol: Shakllar (Shape)
    
    
    #include <iostream>
    #include <vector>
    #include <memory>   // smart pointer uchun
    
    // ====================== YAGONA INTERFEYS ======================
    class Shakl {
    public:
        virtual ~Shakl() = default;                    // virtual destructor — muhim!
        virtual void chiz() const = 0;                 // sof virtual funksiya (pure virtual)
        virtual double yuzaHisobla() const = 0;        // yana bir sof virtual funksiya
    };
    
    // ====================== KONKRET SINFLAR ======================
    class Doira : public Shakl {
        double radius;
    public:
        Doira(double r) : radius(r) {}
        void chiz() const override {
            std::cout << "🟢 Doira chizildi (radius = " << radius << ")\n";
        }
        double yuzaHisobla() const override {
            return 3.14159 * radius * radius;
        }
    };
    
    class Kvadrat : public Shakl {
        double tomon;
    public:
        Kvadrat(double t) : tomon(t) {}
        void chiz() const override {
            std::cout << "🔲 Kvadrat chizildi (tomon = " << tomon << ")\n";
        }
        double yuzaHisobla() const override {
            return tomon * tomon;
        }
    };
    
    class Uchburchak : public Shakl {
        double a, b, c;
    public:
        Uchburchak(double aa, double bb, double cc) : a(aa), b(bb), c(cc) {}
        void chiz() const override {
            std::cout << "🔺 Uchburchak chizildi\n";
        }
        double yuzaHisobla() const override {
            double p = (a + b + c) / 2.0;               // Heron's formula
            return sqrt(p * (p - a) * (p - b) * (p - c));
        }
    };
    
    // ====================== CLIENT KODI (decoupling namoyishi) ======================
    void barchaShakllarniChiz(const std::vector<std::unique_ptr<Shakl>>& shakllar) {
        for (const auto& shakl : shakllar) {
            shakl->chiz();                    // yagona interfeys orqali chaqirilmoqda!
            std::cout << "Yuzasi: " << shakl->yuzaHisobla() << "\n\n";
        }
    }
    
    int main() {
        std::vector<std::unique_ptr<Shakl>> shakllar;
    
        shakllar.push_back(std::make_unique<Doira>(5.0));
        shakllar.push_back(std::make_unique<Kvadrat>(4.0));
        shakllar.push_back(std::make_unique<Uchburchak>(3, 4, 5));
    
        std::cout << "=== Barcha shakllar chizilmoqda ===\n";
        barchaShakllarniChiz(shakllar);
    
        return 0;
    }


\newpage

![](https://www.notion.so/icons/ghost_green.svg)

# Abstrakt classlar va Interfeyslar orqali dastur dizaynini qurish.

> **Abstrakt klasslar va Toza (Pure) virtual funksiyalar** \- bu OYDning (Obyektga Yo‘naltirilgan Dasturlash) "arxitektura" qismi hisoblanadi. Agar avvalgi mavzular kod yozish haqida bo'lsa, bu mavzu **tizimni loyihalash** haqida.

## Abstraksiya falsafasi va ehtiyoj

### 1.1. Abstraksiya nima? (Sodda tushuntirish)

Tasavvur qiling, siz universitet rektori sifatida buyruq beryapsiz: _" Barcha __**foydalanuvchilar**_ _tizimga kirishda o‘z parolini tasdiqlasin! "_.

Bu yerda "Foydalanuvchi" (User) tushunchasi - bu **abstraksiya**.

  * Haqiqiy hayotda siz ko‘chada shunchaki "Foydalanuvchi"ni uchratmaysiz.



  * Siz yoki **Talaba** ni, yoki **O‘qituvchi** ni uchratasiz.



  * "Foydalanuvchi" \- bu umumiy g'oya, xolos. Uning vazifasi hamma uchun umumiy bo'lgan qoidalarni (masalan: ism, familiya, login) belgilab berishdir.



### 1.2. Nega bizga "noma'lum" klasslar kerak?

Sizda savol tug‘ilishi mumkin: _" Nega darrov Student klassini yozib qo‘ya qolmaymiz?"_.

**Sababi:** Agar bizda `User` degan umumiy tushuncha bo‘lmasa, biz har bir yangi turdagi odam (masalan, Admin, Mehmon, Kutubxonachi) uchun hamma narsani boshidan yozishimiz kerak bo‘ladi.

Abstrakt klass bizga **" Shartnoma"** vazifasini o‘taydi. U aytadi: _" Agar sen ushbu universitet tizimida foydalanuvchi bo'lmoqchi bo'lsang, isming bo'lishi shart va albatta profil ma'lumotlarini ko'rsata olishing (info) shart!"_. Lekin u ma'lumotlar qanday ko'rinishda chiqishini o'zi belgilamaydi, buni farzandlariga qoldiradi.

### 1.3. Real hayotiy misol: Geometrik shakllar

Bu mavzuni tushunish uchun eng klassik misol - **Shakl** (Shape).

  * Sizdan kimdir "Menga shakl chizib ber" deb so'rasa, siz to'xtab qolasiz. "Qanaqa shakl? Aylanami? Kvadratmi?".



  * "Shakl" klassi o'z-o'zidan mavjud bo'la olmaydi. Siz shaklning yuzasini hisoblay olmaysiz, chunki uning formulasi yo'q.



  * Lekin har qanday shaklning (aylana bo'ladimi, kvadratmi) **yuzasi bo 'lishi kerakligi** aniq haqiqat.



### 1.4. Dasturlashdagi o‘rni

Abstrakt klasslar dastur arxitekturasini qurishda **poydevor** vazifasini bajaradi. Ular:

  1. **Standart o‘rnatadi:** Hamma farzand klasslar bir xil metodlarga ega bo‘lishini ta’minlaydi.



  2. **Xatolikdan asraydi:** Dasturchi adashib "umumiy foydalanuvchi" yaratib qo'ymasligini (chunki u hali kimligi aniq emas) ta'minlaydi.



  3. **Tizimni kengaytiradi:** Keyinchalik yangi turdagi foydalanuvchi qo'shilsa, tizimning boshqa qismlarini o'zgartirish shart bo'lmaydi.



💡

Abstrakt klass - bu hali to‘liq bitmagan, lekin kelajakdagi barcha farzandlar amal qilishi kerak bo‘lgan **yo‘riqnoma**. U "Nima qilish kerak?" degan savolga javob beradi, lekin "Qanday qilishni?" farzandlarining o'ziga qo'yib beradi.

* * *

## Toza virtual funksiyalar (Pure Virtual Functions)

Oddiy virtual funksiya va toza virtual funksiyaning farqi shundaki, toza virtual funksiyaning **tanasi (body)** bo‘lmaydi. U shunchaki: "Shunday funksiya bo‘lishi shart!" degan talabdir.

### 2.1. Sintaksis: Nega aynan `= 0`?

C++ yaratuvchisi Bjarne Stroustrup yangi kalit so‘z qo‘shib tilni murakkablashtirmaslik uchun, funksiyani nolga tenglab qo‘yish usulini tanlagan. Bu kompilyatorga: "Bu funksiyaning manzili hozircha yo‘q (nol)", deb aytishning bir yo‘li.

**Umumiy sintaksis:**
    
    
    virtual qaytarish_turi funksiya_nomi(parametrlar) = 0;

### 2.2. "Majburiyat" tushunchasi

Toza virtual funksiya — bu ota klassning o‘z farzandlariga qo‘ygan **qatiy talabi**.

Tasavvur qiling, `User` klassida `login()` degan funksiya bor.

  * **Talaba** login qilishi uchun ID-karta kerak.



  * **O‘qituvchi** login qilishi uchun esa Face-ID yoki maxsus token kerak.



  * `User` klassi hamma qanday login qilishini bilmaydi, shuning uchun u shunchaki: "Login funksiyasi bo‘lishi shart, uni har kim o‘zi uchun yozib olsin", deydi.



### 2.3. Amaliy kod: User klassi misolida
    
    
    #include <iostream>
    using namespace std;
    
    // Bu klass endi "Abstrakt" hisoblanadi
    class User {
    public:
        string name;
    
        // Toza virtual funksiya (Pure virtual function)
        virtual void login() = 0; 
    
        void logout() { // Oddiy funksiya ham bo'lishi mumkin
            cout << name << " tizimdan chiqdi." << endl;
        }
    };
    
    class Student : public User {
    public:
        void login() override {
            cout << "Talaba ID-karta orqali tizimga kirdi." << endl;
        }
    };
    
    class Teacher : public User {
    public:
        void login() override {
            cout << "O'qituvchi login va parol orqali tizimga kirdi." << endl;
        }
    };

### 2.4. Kompilyator nazorati

Toza virtual funksiyaning eng zo‘r tomoni — bu uning **majburiyligidir**.  
Agar siz `Student` klassini yaratib, lekin uning ichida `login()` funksiyasini yozishni (override qilishni) unutib qoldirsangiz, dastur **ishga tushmaydi**. Kompilyator sizga: _" Hoy, sen shartnomani buzyapsan! Student klassi login qila olmaydi!"_ deb xato beradi.

### 2.5. Nega undan obyekt olib bo'lmaydi?

Agar siz `User u1;` deb yozmoqchi bo'lsangiz, C++ bunga ruxsat bermaydi.  
**Mantiqan o 'ylab ko'ring:** Agar `u1.login()` deb chaqirsangiz, u nima qilishi kerak? Axir `User`ning ichida `login` funksiyasining kodi yo'q-ku! Shu sababli, toza virtual funksiyasi bor klassdan hech qachon obyekt yaratib bo'lmaydi.

* * *

## Abstrakt klasslar (Abstract Classes)

Agar klassning ichida kamida bitta **toza virtual funksiya** (`= 0`) bo‘lsa, u avtomatik ravishda **Abstrakt klass** ga aylanadi. Bu shunchaki "yarim tayyor" klass bo‘lib, u mustaqil yashay olmaydi.

### 3.1. Abstrakt klassning asosiy xususiyatlari

Abstrakt klasslarning o‘ziga xos "oltin qoidalari" mavjud:

  * **Obyekt olib bo‘lmaydi:** Siz `User u;` deb yozsangiz, kompilyator xato beradi. Chunki u "tugallanmagan" chizmadir.



  * **Ko‘rsatkich (Pointer) yaratish mumkin:** Garchi obyekt olib bo‘lmasa-da, `User* uPtr;` deb yozish mumkin. Bu polimorfizmning asosi hisoblanadi (eslang, 5-bobdagi VPTR).



  * **Oddiy a 'zolarga ega bo‘lishi mumkin:** Abstrakt klass faqat virtual funksiyalardan iborat bo‘lishi shart emas. Unda oddiy o‘zgaruvchilar (`string name`), konstruktorlar va oddiy metodlar bo‘lishi mumkin.



### 3.2. Abstrakt klass va Oddiy (Konkret) klass farqi

Keling, ularni bir-biriga solishtiramiz:

**Xususiyat**| **Abstrakt Klass**| **Oddiy (Konkret) Klass**  
---|---|---  
  
**Obyekt yaratish**|  Taqiqlangan| Ruxsat etilgan  
  
**Toza virtual funksiya**|  Kamida bitta bo'lishi shart| Bo'lmaydi  
  
**Vorislik (Meros)**|  Asosan meros berish uchun| Ham meros beradi, ham ishlatiladi  
  
**Maqsad**|  Umumiy qolip (shartnoma) yaratish| To'liq funksionallikni ta'minlash  
  
### 3.3. Nega abstrakt klassda o'zgaruvchilar bo'lishi mumkin?

Tasavvur qiling, bizda `Student` va `Teacher` bor. Ularning ikkalasida ham `ism` va `yosh` degan ma'lumotlar bor. Biz bu ma'lumotlarni har birida alohida yozib o'tirmaslik uchun abstrakt `User` klassiga joylashtiramiz.

> **Muhim eslatma:** Abstrakt klass o'zining "farzandlari" uchun umumiy ma'lumotlarni saqlaydigan **omborxona** vazifasini ham bajaradi.

### 3.4. Abstrakt klass konstruktori

Savol tug‘iladi: _" Agar abstrakt klassdan obyekt olib bo‘lmasa, unga konstruktor nega kerak?"_  
Javob oddiy: Farzand klass (`Student`) yaratilayotgan vaqtda, u o‘zining ota klassidagi o‘zgaruvchilarni (masalan, `name`) initsializatsiya qilishi uchun ota klass konstruktori baribir chaqiriladi.
    
    
    class User {
    public:
        string name;
        User(string n) : name(n) {} // Konstruktor mavjud
        virtual void login() = 0;   // Toza virtual funksiya
    };
    
    class Student : public User {
    public:
        // Otaning konstruktorini chaqirish
        Student(string n) : User(n) {} 
        
        void login() override {
            cout << name << " talaba sifatida kirdi." << endl;
        }
    };

💡

Abstrakt klass — bu loyihaning **arxitekturasi**. U nima bo‘lishi kerakligini belgilaydi, lekin "qanday" bo‘lishini farzandlariga topshiradi.

* * *

## Vorislik va majburiyatlar 

Abstrakt klass bilan ishlashda vorislik (inheritance) shunchaki xususiyatlarni ko‘chirib olish emas, balki **mas’uliyatni bo‘yinga olish** hisoblanadi.

### 4.1. "Shartnomani imzolash" qoidasi

Dasturlash tilida aytganda: Agar biror klass abstrakt klassdan meros olsa, u ota klassdagi **barcha** toza virtual funksiyalarni qayta yozishi (implement/override qilishi) shart.

Buni real hayotdagi litsenziya shartnomasiga o'xshatish mumkin. Agar siz "Universitet Foydalanuvchisi" bo'lmoqchi bo'lsangiz, tizim qo'ygan "Login qilish" va "Profilni ko'rsatish" talablarini bajarishingiz shart. Agar birortasini bajarmasangiz, sizga "Foydalanuvchi" maqomi berilmaydi.

### 4.2. Majburiyat bajarilmasa nima bo'ladi?

Agar farzand klass ota klassdagi toza virtual funksiyani qayta yozmasa, u ham **abstrakt klass** bo'lib qolaveradi. Bu degani, o'sha farzand klassdan ham obyekt olib bo'lmaydi.

**Misol:**
    
    
    class User { // Abstrakt
    public:
        virtual void login() = 0;
        virtual void showRole() = 0;
    };
    
    class Student : public User { 
    public:
        void login() override {
            cout << "Talaba login qildi." << endl;
        }
        // DIQQAT: showRole() funksiyasi yozilmadi!
    };
    
    // ... main ichida ...
    // Student s; // Xatolik! Student ham abstrakt klass hisoblanadi.

### 4.3. Zanjirsimon abstraksiya

Ba'zan iyerarxiya bir necha bosqichdan iborat bo'lishi mumkin. Masalan:

  1. **User** (Abstrakt) — `login()` va `showRole()` talablari bor.



  2. **BaseStudent** (Abstrakt) — `login()` ni yozdi, lekin `showRole()` ni yozmadi.



  3. **BachelorStudent** (Konkret) — nihoyat `showRole()` ni ham yozdi.



Faqatgina eng oxirgi, barcha majburiyatlarni bajargan klassdan obyekt olish mumkin bo'ladi.

### 4.4. `override` kalit so'zining o'rni

Majburiyatlarni bajarayotgan vaqtda `override` so'zidan foydalanish juda muhim. U kompilyatorga: "Men hozir ota klassdagi o'sha toza virtual funksiyani bajaryapman, tekshirib ko'r", deydi. Agar siz funksiya nomini yoki parametrini ozgina bo'lsa ham xato yozsangiz, kompilyator darrov xato beradi va sizni "shartnomani buzishdan" asraydi.

💡

Farzand klass ota klassning talablarini bajargandan keyin, u "Konkret klass"ga aylanadi va biz undan bemalol foydalanishimiz, obyektlar yaratishimiz mumkin bo'ladi.

* * *

## C++ da Interfeyslar (Interfaces)

C++ tilida boshqa tillardan (masalan, Java yoki C#) farqli o'laroq, `interface` degan maxsus kalit so'z mavjud emas. Biroq, biz **Abstrakt klasslar** yordamida interfeys tushunchasini mukammal darajada amalga oshira olamiz.

### 5.1. Interfeys nima? (Eng oliy darajadagi abstraksiya)

Interfeys — bu shunday klasski, unda:

  1. Barcha funksiyalar **toza virtual** (`= 0`) bo'ladi.



  2. Hech qanday o'zgaruvchi (field) bo'lmaydi (faqat metodlar).



  3. Hech qanday funksiyaning tanasi (body) bo'lmaydi.



Interfeys — bu shunchaki **" Xulq-atvor qolipi"**. U obyektning "kim" ekanligini emas, balki "nima qila olishini" belgilaydi.

### 5.2. Nega C++ da interfeys kalit so'zi yo'q?

C++ yaratuvchilari tilni ortiqcha murakkablashtirmaslikka qaror qilishgan. Abstrakt klasslar mexanizmi shunchalik kuchliki, u interfeys vazifasini ham bemalol bajara oladi. Shuning uchun C++ dasturchilari interfeys klasslarining nomini ko'pincha **" I"** harfi bilan boshlashadi (masalan, `IPayment`, `IDatabase`).

### 5.3. Amaliy misol: To'lov tizimi (IPayment)

Tasavvur qiling, sizning dasturingiz turli to'lov tizimlari (Payme, Click, Visa) bilan ishlashi kerak. Sizga har bir tizim uchun alohida kod yozish shart emas, bitta umumiy interfeys kifoya.
    
    
    #include <iostream>
    #include <string>
    using namespace std;
    
    // INTERFEYS
    class IPayment {
    public:
        virtual void pay(double amount) = 0; // To'lov qilish majburiyati
        virtual string getStatus() = 0;      // Holatni tekshirish majburiyati
        virtual ~IPayment() {}               // Virtual destruktor shart!
    };
    
    // Realizatsiya: Payme
    class PaymeProvider : public IPayment {
    public:
        void pay(double amount) override {
            cout << amount << " so'm Payme orqali to'landi." << endl;
        }
        string getStatus() override {
            return "Payme: To'lov muvaffaqiyatli.";
        }
    };
    
    // Realizatsiya: Click
    class ClickProvider : public IPayment {
    public:
        void pay(double amount) override {
            cout << amount << " so'm Click orqali o'tkazildi." << endl;
        }
        string getStatus() override {
            return "Click: SMS tasdiqlash kutilmoqda.";
        }
    };

### 5.4. Interfeyslarning afzalliklari

  * **Mustaqillik (Decoupling):** Asosiy dastur `Payme` yoki `Click` qanday ishlashini bilishi shart emas. U faqat `IPayment` interfeysidagi `pay()` funksiyasini chaqirishni bilsa kifoya.



  * **Oson kengayish:** Ertaga yana bitta yangi to'lov tizimi (masalan, UzumPay) qo'shilsa, asosiy kodni o'zgartirmasdan, shunchaki yangi klass qo'shish yetarli bo'ladi.



  * **Ko 'p tomonlama meros (Multiple Inheritance):** C++ da bir nechta interfeysdan meros olish mumkin. Masalan, bir klass ham `IPayment`, ham `ILoggable` (log yozuvchi) bo'lishi mumkin.



### Interfeys va Abstrakt klass farqi (Nozik chegara)

  * **Abstrakt klassda** ba'zi funksiyalar tayyor kodga ega bo'lishi mumkin.



  * **Interfeysda** esa hech qanday tayyor kod bo'lmaydi — faqat "quruq" talablar.



## Amaliy loyiha — "Universitet xizmatlari”

Ushbu bobda biz o‘rgangan barcha nazariy bilimlarimizni (abstrakt klasslar, toza virtual funksiyalar va polimorfizm) bitta butun tizimga jamlaymiz. Tasavvur qiling, biz universitetning raqamli infratuzilmasi uchun xizmatlar platformasini yaratyapmiz.

### 6.1. Arxitektura: `BaseService` abstrakt klassi

Har qanday universitet xizmati (kutubxona, oshxona, IT-yordam) uchun umumiy bo'lgan qoidalarni belgilab olamiz. Bu bizning "shartnomamiz" bo'ladi.
    
    
    #include <iostream>
    #include <vector>
    #include <string>
    
    using namespace std;
    
    // ABSTRAKT KLASS (Interfeys vazifasini bajaradi)
    class BaseService {
    protected:
        string serviceName;
    public:
        BaseService(string name) : serviceName(name) {}
    
        // Toza virtual funksiyalar - har bir xizmat buni o'zicha bajarishi shart!
        virtual void executeAction() = 0; 
        virtual void showStatus() = 0;
    
        // Virtual destruktor - xotira xavfsizligi uchun
        virtual ~BaseService() {
            cout << serviceName << " xizmati yopildi." << endl;
        }
    
        string getName() { return serviceName; }
    };

### 6.2. Xizmatlarni amalga oshirish (Realizatsiya)

Endi ushbu "qolip"dan foydalanib, ikkita aniq xizmatni yaratamiz:
    
    
    // 1. Kutubxona xizmati
    class LibraryService : public BaseService {
    public:
        LibraryService() : BaseService("Kutubxona") {}
    
        void executeAction() override {
            cout << "[Kutubxona]: Kitob ijaraga berildi." << endl;
        }
    
        void showStatus() override {
            cout << "[Status]: Kutubxonada 5000 ta kitob mavjud." << endl;
        }
    };
    
    // 2. Oshxona xizmati
    class CafeteriaService : public BaseService {
    public:
        CafeteriaService() : BaseService("Oshxona") {}
    
        void executeAction() override {
            cout << "[Oshxona]: Talaba tushlik sotib oldi." << endl;
        }
    
        void showStatus() override {
            cout << "[Status]: Oshxona ochiq. Menyu: Palov, Sho'rva." << endl;
        }
    };

### 6.3. Polimorfizmning kuchi: Xizmatlarni boshqarish

Endi bizda turli xizmatlar bor. Biz ularni bitta ro‘yxatga (massivga) yig‘ib, bir xil buyruq orqali boshqara olamiz. Dastur ularning ichida aynan qaysi xizmat turganini o‘zi aniqlab oladi.
    
    
    int main() {
        // Turli xizmatlarni bitta ko'rsatkichlar massiviga yig'amiz
        vector<BaseService*> universityServices;
    
        universityServices.push_back(new LibraryService());
        universityServices.push_back(new CafeteriaService());
    
        cout << "--- Universitet xizmatlari ishga tushdi ---" << endl;
    
        for (BaseService* service : universityServices) {
            cout << "\nXizmat nomi: " << service->getName() << endl;
            service->showStatus();   // Dinamik polimorfizm
            service->executeAction(); // Dinamik polimorfizm
        }
    
        cout << "\n--- Xizmatlarni tozalash ---" << endl;
        for (BaseService* service : universityServices) {
            delete service; // Virtual destruktor ishga tushadi
        }
    
        return 0;
    }

### 6.4. Nega bu yondashuv eng yaxshisi?

  1. **Kengayuvchanlik:** Agar ertaga "Sport kompleksi" xizmatini qo'shmoqchi bo'lsangiz, `main` funksiyasidagi kodga deyarli tegmasdan, shunchaki yangi klass qo'shasiz.



  2. **Xatolardan himoya:** Siz adashib `BaseService`dan obyekt yarata olmaysiz (chunki u abstrakt).



  3. **Yagona interfeys:** Barcha xizmatlar `executeAction()` funksiyasiga ega ekanligi kafolatlangan.



### Talabalar uchun topshiriq:

> Yuqoridagi kodga `ITSupportService` klassini qo'shing. U ham `BaseService`dan meros olsin va o'zining "Kompyuterlarni sozlash" funksiyasini bajarsin.


\newpage

![](https://www.notion.so/icons/iterate_green.svg)

# Operatorlarni qayta yuklash (Operator Overloading). Operatorlarni classlar uchun moslashtirish.

C++ dasturlash tilida kompilyator faqat asosiy tiplar (`int`, `float`, `double`, `char`) ustida qanday amal bajarishni "biladi". Masalan, `5 + 10` deganda u protsessorga "qo'shish" buyrug'ini berishni biladi. Lekin siz yaratgan sinf (class) yoki struktura (struct) — bu murakkab tuzilma. Kompilyator ikki "Talaba" ni yoki ikki "Koordinata" ni qo'shish deganda nima qilish kerakligini bilmaydi. **Operatorlarni qayta yuklash (Operator Overloading)** — bu kompilyatorga "Mening sinfim uchun `+` belgisi ishlatilganda mana bu funksiyani ishga tushir" deb o'rgatish mexanizmidir. Ushbu qo'llanmada biz operatorlarni qayta yuklashning barcha jihatlarini batafsil ko'rib chiqamiz.

* * *

# 1-bob. Operatorlarni qayta yuklash tushunchasi

## 1.1. Muammo: sinflar ustida amallar

Oddiy sonlar ustida amallar bajarish juda oson — C++ buni biladi:
    
    
    int a = 10, b = 5;
    int c = a + b;     // 15 — kompilyator buni tushunadi
    bool d = (a == b); // false — buni ham tushunadi

Lekin o'zimiz yaratgan sinf bilan shunday qilsak, kompilyator xato beradi:
    
    
    class Point {
    public:
        int x, y;
        Point(int xVal, int yVal) : x(xVal), y(yVal) {}
    };
    
    int main() {
        Point p1(10, 20);
        Point p2(5, 15);
    
        // Point p3 = p1 + p2;  // ❌ XATO! Kompilyator buni tushunmaydi
        // if (p1 == p2) {}      // ❌ XATO! Buni ham tushunmaydi
    }

Kompilyator "qo'shish" deganda nimani qo'shish kerakligini bilmaydi — x larni qo'shishmi? y larni qo'shishmi? Yoki boshqa mantiq bo'ladimi?

## 1.2. Yechim: operatorni qayta yuklash

**Operatorlarni qayta yuklash** — bu mavjud operatorlarga (`+`, `-`, `==`, `<<` va boshqalar) o'z sinflarimiz uchun yangi ma'no berish imkoniyatidir. Bunda biz `operator` kalit so'zi va tegishli belgi nomidan iborat maxsus funksiya yozamiz.
    
    
    #include <iostream>
    
    class Point {
    public:
        int x, y;
    
        Point(int xVal = 0, int yVal = 0) : x(xVal), y(yVal) {}
    
        // + operatorini qayta yuklash
        Point operator+(const Point& obj) {
            Point yangiNuqta;
            yangiNuqta.x = this->x + obj.x;
            yangiNuqta.y = this->y + obj.y;
            return yangiNuqta;
        }
    
        void chopEtish() {
            std::cout << "(" << x << ", " << y << ")" << std::endl;
        }
    };
    
    int main() {
        Point p1(10, 20);
        Point p2(5, 15);
    
        Point p3 = p1 + p2;  // ✅ Endi ishlaydi!
    
        std::cout << "Natija: ";
        p3.chopEtish();  // (15, 35)
    
        return 0;
    }

## 1.3. Orqa fonda nima sodir bo'ladi?

`p3 = p1 + p2;` yozganimizda, kompilyator orqa fonda quyidagi funksiyani chaqiradi:
    
    
    p3 = p1.operator+(p2);

Bu yerda:

  * `**p1**` — funksiyani chaqirayotgan ob'yekt (`this` ko'rsatkichi orqali).



  * `**+**` — funksiya nomi (`operator+`).



  * `**p2**` — funksiyaga argument sifatida berilayotgan ob'yekt.



Funksiya ichidagi mantiq:

  * `this->x` (p1 ning x'i: 10) + `obj.x` (p2 ning x'i: 5) = **15**



  * `this->y` (p1 ning y'i: 20) + `obj.y` (p2 ning y'i: 15) = **35**



  * Natijada yangi `Point(15, 35)` hosil bo'ladi va `p3` ga yuklanadi.



## 1.4. Nima uchun bu foydali?

Agar biz operatorni yuklamaganimizda, kodimizni shunday yozishga majbur bo'lardik:
    
    
    Point p3 = p1.qoshish(p2);     // Noqulay
    Point p3 = qoshish(p1, p2);    // Yanada noqulay

Operatorni yuklash kodni **tabiiy** va **o 'qishga oson** qiladi:
    
    
    Point p3 = p1 + p2 + p4;  // Matematik formulaga o'xshab qoladi!

💡

Operatorlarni qayta yuklash — bu foydalanuvchi yaratgan tiplar (User-Defined Types) ustida amallarni xuddi oddiy tiplar (int, float) kabi bajarish imkoniyatini beruvchi kuchli vosita.

* * *

# 2-bob. Sintaksis va asosiy qoidalar

## 2.1. Umumiy sintaksis

C++ da operatorlarni qayta yuklash uchun `operator` kalit so'zidan foydalaniladi. Bu shunchaki funksiya, lekin uning nomi `operator` so'zi va unga qo'shilgan **belgi** dan iborat:
    
    
    Qaytaruvchi_Tur operatorBelgi (Argumentlar) {
        // Amallar
    }

Masalan:

  * Qo'shish uchun: `operator+`



  * Ayirish uchun: `operator-`



  * Tenglikni tekshirish uchun: `operator==`



  * Chiqarish oqimi uchun: `operator<<`



## 2.2. Amaliy misol: bir nechta operator

Keling, `Point` sinfiga ayirish va skalyar ko'paytirish operatorlarini ham qo'shamiz:
    
    
    #include <iostream>
    
    class Point {
    public:
        int x, y;
    
        Point(int xVal = 0, int yVal = 0) : x(xVal), y(yVal) {}
    
        // QO'SHISH OPERATORI
        Point operator+(const Point& obj) {
            return Point(this->x + obj.x, this->y + obj.y);
        }
    
        // AYIRISH OPERATORI
        Point operator-(const Point& obj) {
            return Point(this->x - obj.x, this->y - obj.y);
        }
    
        // SKALYAR KO'PAYTIRISH: p1 * 5
        Point operator*(int son) {
            return Point(this->x * son, this->y * son);
        }
    
        void chopEtish() {
            std::cout << "(" << x << ", " << y << ")" << std::endl;
        }
    };
    
    int main() {
        Point p1(10, 20);
        Point p2(3, 5);
    
        Point p3 = p1 - p2;  // p1.operator-(p2)
        Point p4 = p1 * 2;   // p1.operator*(2)
    
        std::cout << "Ayirish: "; p3.chopEtish();      // (7, 15)
        std::cout << "Ko'paytirish: "; p4.chopEtish();  // (20, 40)
    
        return 0;
    }

## 2.3. Qayta yuklanishi mumkin bo'lgan operatorlar

C++ da faqat tilda mavjud bo'lgan operatorlarni qayta yuklash mumkin. Yangi belgilar (`@`, `$`, `**`) operator sifatida **ishlatib bo 'lmaydi**.

**Qayta yuklanishi MUMKIN bo 'lgan operatorlar:**

`+` `-` `*` `/` `%` `^` `&` `|` `~` `!` `=` `<` `>` `+=` `-=` `*=` `/=` `%=` `^=` `&=` `|=` `<<` `>>` `<<=` `>>=` `==` `!=` `<=` `>=` `&&` `||` `++` `--` `[]` `()` `->` `->*` `,` `new` `delete`

**Qayta yuklanishi MUMKIN BO 'LMAGAN operatorlar:**

`::` (scope resolution), `.` (a'zo murojaat), `.*` (a'zo ko'rsatkich murojaat), `?:` (shartli operator), `sizeof`, `typeid`

## 2.4. Muhim qoidalar

  1. **Yangi belgilar taqiqlanadi:** `operator@`, `operator$` — bunday operatorlar yo'q.



  2. **Operandlar sonini o 'zgartirib bo'lmaydi:** `+` har doim ikki operandli (binary), `!` har doim bir operandli (unary) bo'lib qoladi.



  3. **Ustuvorlik tartibini o 'zgartirib bo'lmaydi:** `*` har doim `+` dan oldin bajariladi — bu qoida o'zgarmaydi.



  4. **Mantiqni o 'zgartirmang (Tavsiya):** Garchi siz `operator+` ichiga ayirish amalini yozib qo'ysangiz ham kompilyator xato demaydi, lekin bu mantiqsiz va boshqa dasturchilarni chalg'itadi. `+` belgisi har doim qo'shish ma'nosini bildirishi kerak.



* * *

# 3-bob. Member vs Global funksiya

## 3.1. Argumentlar soni va joylashuvi

Binar operator (masalan, `a + b`) ishlashi uchun ikkita operand kerak: chap (`a`) va o'ng (`b`). Bu operandlarning funksiyaga qanday uzatilishi operatorning **sinf a 'zosi** yoki **global funksiya** ekanligiga bog'liq.

**Sinf a 'zosi (Member Function) bo'lsa:**

  * Chap tomondagi ob'yekt funksiyani **chaqiruvchi** hisoblanadi (`this` ko'rsatkichi orqali yashirincha uzatiladi).



  * Faqat o'ng tomondagi ob'yekt funksiyaga **argument** sifatida beriladi.



  * Natija: **1 ta argument** yozasiz.



**Global funksiya (Non-member/Friend) bo 'lsa:**

  * Hech qaysi ob'yekt funksiyani chaqirmaydi.



  * Ikkala tomon ham funksiyaga **argument** sifatida beriladi.



  * Natija: **2 ta argument** yozasiz.



## 3.2. Qachon global funksiya kerak?

Eng muhim holat: **chap tomondagi operand sizning sinfingiz bo 'lmasa**. Masalan, `10 + p1` yozganda `int` (10) bu oddiy son, uning ichida `operator+` funksiyasi yo'q. Shuning uchun `10.operator+(p1)` deya olmaymiz. Bunday holatda **global funksiya** kerak.
    
    
    #include <iostream>
    
    class Point {
    private:
        int x, y;
    
    public:
        Point(int xVal = 0, int yVal = 0) : x(xVal), y(yVal) {}
    
        // 1. MEMBER FUNCTION: Point + Point
        Point operator+(const Point& obj) {
            return Point(this->x + obj.x, this->y + obj.y);
        }
    
        void show() { std::cout << "(" << x << ", " << y << ")\n"; }
    
        // Friend e'loni (private ma'lumotlarga kirish uchun)
        friend Point operator+(int son, const Point& obj);
    };
    
    // 2. GLOBAL FUNCTION: int + Point
    Point operator+(int son, const Point& obj) {
        return Point(son + obj.x, son + obj.y);
    }
    
    int main() {
        Point p1(5, 5);
        Point p2(10, 10);
    
        // Member function: p1.operator+(p2)
        Point p3 = p1 + p2;
        std::cout << "p1 + p2 = "; p3.show();  // (15, 15)
    
        // Global function: operator+(10, p1)
        Point p4 = 10 + p1;
        std::cout << "10 + p1 = "; p4.show();  // (15, 15)
    
        return 0;
    }

## 3.3. `friend` kalit so'zi

`friend` — bu sinfning "do'sti" degan ma'noni anglatadi. `friend` deb e'lon qilingan funksiya sinf a'zosi bo'lmasa ham, uning `private` maydonlariga kira oladi. Bu ayniqsa global operator funksiyalari uchun zarur:
    
    
    class Point {
    private:
        int x, y;  // Private maydonlar
    
    public:
        // friend e'loni — bu funksiya x va y ni o'qiy oladi
        friend Point operator+(int son, const Point& obj);
    };

💡

  * Agar operatorning **chap tomoni** sizning sinfingiz bo'lsa (`Point + ...`), **Member function** qulayroq (1 ta argument).



  * Agar operatorning **chap tomoni** boshqa tur bo'lsa (`10 + Point` yoki `cout << Point`), majburan **Global funksiya** ishlatasiz (2 ta argument).



* * *

# 4-bob. `<<` va `>>` operatorlari — oqimlar bilan ishlash

## 4.1. `cout` bilan ishlash (`<<` operatori)

O'zimiz yaratgan ob'yektni `std::cout << obyekt;` deb chiqarmoqchi bo'lsak, `<<` operatorini qayta yuklashimiz kerak. Lekin bu yerda muhim muammo bor:

`cout << p1;` deb yozganimizda, operatorning **chap tomonida** `std::cout` (bu `ostream` sinfiga tegishli ob'yekt) turadi. Bu bizning sinfimiz emas! Shuning uchun `<<` operatori **doimo global funksiya** sifatida yoziladi.
    
    
    #include <iostream>
    
    class Point {
    private:
        int x, y;
    
    public:
        Point(int xVal = 0, int yVal = 0) : x(xVal), y(yVal) {}
    
        // friend e'loni
        friend std::ostream& operator<<(std::ostream& os, const Point& obj);
        friend std::istream& operator>>(std::istream& is, Point& obj);
    };
    
    // << operatori (chiqarish)
    std::ostream& operator<<(std::ostream& os, const Point& obj) {
        os << "Nuqta(" << obj.x << ", " << obj.y << ")";
        return os;  // Zanjir uchun oqimni qaytarish
    }
    
    // >> operatori (kiritish)
    std::istream& operator>>(std::istream& is, Point& obj) {
        std::cout << "x ni kiriting: ";
        is >> obj.x;
        std::cout << "y ni kiriting: ";
        is >> obj.y;
        return is;
    }
    
    int main() {
        Point p1(10, 20);
        Point p2(5, 5);
    
        // Chiqarish
        std::cout << p1 << std::endl;              // Nuqta(10, 20)
        std::cout << p1 << " va " << p2 << std::endl; // Zanjir
    
        // Kiritish
        Point p3;
        std::cin >> p3;  // Foydalanuvchidan so'raydi
        std::cout << "Kiritildi: " << p3 << std::endl;
    
        return 0;
    }

## 4.2. Nima uchun `ostream&` qaytarish kerak?

Agar funksiya `void` qaytarsa, faqat `cout << p1;` yozish mumkin bo'lardi. Lekin `cout << p1 << p2;` yozish uchun birinchi qismdan `cout` qaytib kelishi kerak. `ostream&` qaytarish **zanjirli chiqarish (chain)** ni ta'minlaydi:
    
    
    std::cout << p1 << " va " << p2 << std::endl;
    // 1. (cout << p1)  → cout qaytadi
    // 2. (cout << " va ") → cout qaytadi
    // 3. (cout << p2)  → cout qaytadi
    // 4. (cout << endl) → yangi satr

* * *

# 5-bob. Taqqoslash operatorlari

## 5.1. `==` va `!=` operatorlari

Taqqoslash operatorlari har doim `**bool**` turi qaytaradi, chunki natija faqat `true` yoki `false` bo'lishi mumkin:
    
    
    class Point {
    private:
        int x, y;
    
    public:
        Point(int xVal = 0, int yVal = 0) : x(xVal), y(yVal) {}
    
        // TENGLIK OPERATORI
        bool operator==(const Point& obj) const {
            return (x == obj.x) && (y == obj.y);
        }
    
        // TENG EMASLIK OPERATORI
        bool operator!=(const Point& obj) const {
            return !(*this == obj);  // == natijasini teskari qilish
        }
    
        // KICHIKLIK OPERATORI (masalan, masofasi bo'yicha)
        bool operator<(const Point& obj) const {
            double masofa1 = x * x + y * y;       // Boshlanish nuqtadan masofa^2
            double masofa2 = obj.x * obj.x + obj.y * obj.y;
            return masofa1 < masofa2;
        }
    };
    
    int main() {
        Point p1(10, 20);
        Point p2(10, 20);
        Point p3(5, 5);
    
        if (p1 == p2) std::cout << "p1 va p2 teng!" << std::endl;
        if (p1 != p3) std::cout << "p1 va p3 har xil." << std::endl;
        if (p3 < p1)  std::cout << "p3 boshlanishga yaqinroq." << std::endl;
    
        return 0;
    }

## 5.2. `const` ning ahamiyati

`bool operator==(const Point& obj) const` deklaratsiyasida ikkita `const` bor:

  * **Argumentdagi**`**const**`**:** Biz solishtiriyotgan ikkinchi ob'yektni o'zgartirib qo'ymasligimiz kerak.



  * **Funksiya oxiridagi**`**const**`**:** Solishtirish jarayonida `this` (birinchi ob'yekt) ham o'zgarmasligi kerak. Taqqoslash — bu faqat o'qish amali.



* * *

# 6-bob. O'zlashtirish operatori (`=`) va nusxalash

## 6.1. Standart o'zlashtirish operatori

C++ kompilyatori har bir sinf uchun **standart o 'zlashtirish operatorini** avtomatik yaratadi. U barcha maydonlarni birma-bir nusxalaydi (shallow copy). Ko'p hollarda bu yetarli, lekin **dinamik xotira** ishlatilganda muammo kelib chiqadi.

## 6.2. Muammo: Shallow Copy

Agar sinf ichida `new` bilan ajratilgan xotira bo'lsa, standart o'zlashtirish operatori faqat **ko 'rsatkichni** nusxalaydi, xotirani emas. Natijada ikki ob'yekt bitta xotira blokiga ishora qiladi — bu xavfli:
    
    
    class Massiv {
        int* data;
        int hajm;
    public:
        Massiv(int n) : hajm(n) { data = new int[n]; }
        ~Massiv() { delete[] data; }
    };
    
    Massiv a(5);
    Massiv b = a;  // ❌ Xavfli! b.data va a.data bitta joyga ishora qiladi
    // Destruktor ikki marta bir xil xotirani o'chiradi → xato!

## 6.3. Yechim: O'z o'zlashtirish operatorimizni yozish
    
    
    #include <iostream>
    #include <algorithm>
    
    class Massiv {
        int* data;
        int hajm;
    
    public:
        Massiv(int n) : hajm(n) {
            data = new int[n];
            for (int i = 0; i < n; i++) data[i] = 0;
        }
    
        // Destruktor
        ~Massiv() { delete[] data; }
    
        // Nusxalash konstruktori
        Massiv(const Massiv& boshqa) : hajm(boshqa.hajm) {
            data = new int[hajm];
            for (int i = 0; i < hajm; i++) data[i] = boshqa.data[i];
        }
    
        // O'zlashtirish operatori
        Massiv& operator=(const Massiv& boshqa) {
            if (this == &boshqa) return *this;  // O'ziga o'zini tekshirish
    
            delete[] data;  // Eski xotirani bo'shatish
    
            hajm = boshqa.hajm;
            data = new int[hajm];  // Yangi xotira ajratish
            for (int i = 0; i < hajm; i++) data[i] = boshqa.data[i];
    
            return *this;  // Zanjir uchun
        }
    
        // [] operatori
        int& operator[](int index) {
            return data[index];
        }
    
        int olcham() const { return hajm; }
    
        friend std::ostream& operator<<(std::ostream& os, const Massiv& m);
    };
    
    std::ostream& operator<<(std::ostream& os, const Massiv& m) {
        os << "[";
        for (int i = 0; i < m.hajm; i++) {
            os << m.data[i];
            if (i < m.hajm - 1) os << ", ";
        }
        os << "]";
        return os;
    }
    
    int main() {
        Massiv a(5);
        a[0] = 10; a[1] = 20; a[2] = 30;
    
        Massiv b(3);
        b = a;  // ✅ O'zlashtirish operatori ishladi (deep copy)
    
        b[0] = 999;  // b ni o'zgartirish a ga ta'sir qilmaydi!
    
        std::cout << "a: " << a << std::endl;  // [10, 20, 30, 0, 0]
        std::cout << "b: " << b << std::endl;  // [999, 20, 30, 0, 0]
    
        return 0;
    }

## 6.4. O'ziga o'zini o'zlashtirish tekshiruvi

`if (this == &boshqa) return *this;` qatori juda muhim. Agar bu tekshiruv bo'lmasa va `a = a;` yozilsa, avval `delete[] data` eski xotirani o'chiradi, keyin o'sha o'chirilgan xotiradan nusxalashga urinadi — bu xatoga olib keladi.

* * *

# 7-bob. Inkrement va dekrement operatorlari (`++`, `--`)

## 7.1. Prefiks va postfiks farqi

C++ da `++` operatorining ikki xil ko'rinishi bor: **prefiks** (`++a` — avval oshiradi) va **postfiks** (`a++` — keyin oshiradi). Ularni ajratish uchun maxsus usul qo'llaniladi:
    
    
    class Counter {
        int qiymat;
    
    public:
        Counter(int v = 0) : qiymat(v) {}
    
        // PREFIKS: ++counter (avval oshiradi, keyin qaytaradi)
        Counter& operator++() {
            ++qiymat;
            return *this;
        }
    
        // POSTFIKS: counter++ (avval eski qiymatni qaytaradi, keyin oshiradi)
        // Parametrdagi 'int' — faqat farqlash uchun (ishlatilmaydi)
        Counter operator++(int) {
            Counter eski = *this;  // Eski qiymatni saqlash
            ++qiymat;              // Hozirgi qiymatni oshirish
            return eski;           // Eski qiymatni qaytarish
        }
    
        // Xuddi shu tartibda -- uchun
        Counter& operator--() {
            --qiymat;
            return *this;
        }
    
        Counter operator--(int) {
            Counter eski = *this;
            --qiymat;
            return eski;
        }
    
        friend std::ostream& operator<<(std::ostream& os, const Counter& c) {
            os << c.qiymat;
            return os;
        }
    };
    
    int main() {
        Counter c(10);
    
        std::cout << "Boshlang'ich: " << c << std::endl;  // 10
        std::cout << "Prefiks ++c: " << ++c << std::endl;  // 11
        std::cout << "Postfiks c++: " << c++ << std::endl; // 11 (eski qiymat)
        std::cout << "Keyin: " << c << std::endl;          // 12
    
        return 0;
    }

## 7.2. Nima uchun postfiksda `int` parametr bor?

Prefiks va postfiks `++` ning funksiya nomi bir xil — `operator++`. Ularni ajratish uchun C++ maxsus qoida qo'llaydi: postfiks versiyasiga **ishlatilmaydigan**`**int**`**parametri** qo'shiladi. Bu faqat kompilyatorga "bu postfiks" deb aytish uchun kerak.

* * *

# 8-bob. `[]` va `()` operatorlari

## 8.1. `[]` — indeks operatori

`[]` operatori sinfingizni massivga o'xshash qilib ishlatish imkonini beradi:
    
    
    class XavfsizMassiv {
        int data[100];
        int hajm;
    
    public:
        XavfsizMassiv(int n) : hajm(n) {
            for (int i = 0; i < 100; i++) data[i] = 0;
        }
    
        // [] operatori — chegarani tekshiradi
        int& operator[](int index) {
            if (index < 0 || index >= hajm) {
                throw std::out_of_range("Indeks chegaradan chiqdi: " + std::to_string(index));
            }
            return data[index];
        }
    
        // const versiya — faqat o'qish uchun
        const int& operator[](int index) const {
            if (index < 0 || index >= hajm) {
                throw std::out_of_range("Indeks chegaradan chiqdi!");
            }
            return data[index];
        }
    };
    
    int main() {
        XavfsizMassiv arr(5);
        arr[0] = 10;   // Yozish
        arr[1] = 20;
        std::cout << arr[0] << std::endl;  // O'qish: 10
    
        // arr[100] = 5;  // out_of_range xatosi!
        return 0;
    }

## 8.2. `()` — funksiya chaqirish operatori (Funktor)

Ob'yektni funksiya kabi chaqirish imkonini beradi. Bunday ob'yektlar **funktor** deb ataladi:
    
    
    class Kopaytiruvchi {
        int koeffitsient;
    public:
        Kopaytiruvchi(int k) : koeffitsient(k) {}
    
        int operator()(int qiymat) const {
            return qiymat * koeffitsient;
        }
    };
    
    int main() {
        Kopaytiruvchi ikkilantrish(2);
        Kopaytiruvchi uchlantrish(3);
    
        std::cout << ikkilantrish(10) << std::endl;  // 20
        std::cout << uchlantrish(10) << std::endl;  // 30
    
        return 0;
    }

Funktorlar STL algoritmlari (`sort`, `for_each`) bilan ishlashda juda foydali.

* * *

# 9-bob. `+=` va boshqa qisqartirilgan operatorlar

## 9.1. `+=`, `-=`, `*=` operatorlari

Bu operatorlar ob'yektning o'zini o'zgartiradi va `*this` ni qaytaradi:
    
    
    class Point {
        int x, y;
    public:
        Point(int xVal = 0, int yVal = 0) : x(xVal), y(yVal) {}
    
        // += operatori
        Point& operator+=(const Point& obj) {
            x += obj.x;
            y += obj.y;
            return *this;  // O'zgartirilgan ob'yektni qaytarish
        }
    
        // -= operatori
        Point& operator-=(const Point& obj) {
            x -= obj.x;
            y -= obj.y;
            return *this;
        }
    
        // + operatorini += orqali yozish (DRY tamoyili)
        Point operator+(const Point& obj) const {
            Point natija = *this;  // Nusxa yaratish
            natija += obj;         // += ni ishlatish
            return natija;
        }
    
        friend std::ostream& operator<<(std::ostream& os, const Point& p) {
            os << "(" << p.x << ", " << p.y << ")";
            return os;
        }
    };
    
    int main() {
        Point p1(10, 20);
        Point p2(5, 5);
    
        p1 += p2;
        std::cout << "p1 += p2: " << p1 << std::endl;  // (15, 25)
    
        Point p3 = p1 + p2;
        std::cout << "p1 + p2: " << p3 << std::endl;    // (20, 30)
    
        return 0;
    }

💡

Yaxshi amaliyot: Avval `+=` ni yozing, keyin `+` ni `+=` orqali ifodalang. Bu kodni takrorlanishdan saqlaydi (DRY — Don't Repeat Yourself).

* * *

# 10-bob. Amaliy loyiha — Kasrlar (Fraction) sinfi

Keling, barcha o'rgangan operatorlarimizni bitta loyihada qo'llaymiz. Bu sinf matematik kasrlar (`1/2`, `3/4`) bilan ishlaydi:
    
    
    #include <iostream>
    #include <cmath>
    using namespace std;
    
    class Fraction {
        int surat;   // Numerator
        int maxraj;  // Denominator
    
        // Eng katta umumiy bo'luvchi (GCD)
        int ekub(int a, int b) const {
            a = abs(a); b = abs(b);
            while (b) { int t = b; b = a % b; a = t; }
            return a;
        }
    
        // Qisqartirish
        void qisqartir() {
            int ek = ekub(surat, maxraj);
            surat /= ek;
            maxraj /= ek;
            if (maxraj < 0) { surat = -surat; maxraj = -maxraj; }
        }
    
    public:
        Fraction(int s = 0, int m = 1) : surat(s), maxraj(m) {
            if (maxraj == 0) throw invalid_argument("Maxraj 0 bo'lishi mumkin emas!");
            qisqartir();
        }
    
        // ===== ARIFMETIK OPERATORLAR =====
        Fraction operator+(const Fraction& f) const {
            return Fraction(surat * f.maxraj + f.surat * maxraj, maxraj * f.maxraj);
        }
    
        Fraction operator-(const Fraction& f) const {
            return Fraction(surat * f.maxraj - f.surat * maxraj, maxraj * f.maxraj);
        }
    
        Fraction operator*(const Fraction& f) const {
            return Fraction(surat * f.surat, maxraj * f.maxraj);
        }
    
        Fraction operator/(const Fraction& f) const {
            if (f.surat == 0) throw invalid_argument("Nolga bo'lish!");
            return Fraction(surat * f.maxraj, maxraj * f.surat);
        }
    
        // ===== TAQQOSLASH OPERATORLARI =====
        bool operator==(const Fraction& f) const {
            return surat == f.surat && maxraj == f.maxraj;
        }
    
        bool operator!=(const Fraction& f) const { return !(*this == f); }
    
        bool operator<(const Fraction& f) const {
            return surat * f.maxraj < f.surat * maxraj;
        }
    
        bool operator>(const Fraction& f) const { return f < *this; }
        bool operator<=(const Fraction& f) const { return !(f < *this); }
        bool operator>=(const Fraction& f) const { return !(*this < f); }
    
        // ===== INKREMENT =====
        Fraction& operator++() {
            surat += maxraj;  // 1 qo'shish: surat/maxraj + maxraj/maxraj
            return *this;
        }
    
        Fraction operator++(int) {
            Fraction eski = *this;
            ++(*this);
            return eski;
        }
    
        // ===== OQIM OPERATORLARI =====
        friend ostream& operator<<(ostream& os, const Fraction& f) {
            if (f.maxraj == 1)
                os << f.surat;
            else
                os << f.surat << "/" << f.maxraj;
            return os;
        }
    
        friend istream& operator>>(istream& is, Fraction& f) {
            char belgi;
            is >> f.surat >> belgi >> f.maxraj;
            if (f.maxraj == 0) throw invalid_argument("Maxraj 0!");
            f.qisqartir();
            return is;
        }
    };
    
    int main() {
        Fraction a(1, 2);  // 1/2
        Fraction b(1, 3);  // 1/3
    
        cout << a << " + " << b << " = " << (a + b) << endl;  // 5/6
        cout << a << " - " << b << " = " << (a - b) << endl;  // 1/6
        cout << a << " * " << b << " = " << (a * b) << endl;  // 1/6
        cout << a << " / " << b << " = " << (a / b) << endl;  // 3/2
    
        cout << a << " == " << b << "? " << (a == b ? "Ha" : "Yo'q") << endl;
        cout << a << " > " << b << "? " << (a > b ? "Ha" : "Yo'q") << endl;
    
        Fraction c(3, 4);
        cout << "\nc = " << c << endl;
        cout << "++c = " << ++c << endl;  // 7/4
        cout << "c++ = " << c++ << endl;  // 7/4 (eski)
        cout << "keyin = " << c << endl;  // 11/4
    
        // Kasrni kiritish
        cout << "\nKasr kiriting (surat/maxraj): ";
        Fraction d;
        cin >> d;
        cout << "Kiritildi: " << d << endl;
    
        return 0;
    }

* * *

# 11-bob. Xulosa va tavsiyalar

## 11.1. Qayta yuklanishi mumkin bo'lgan operatorlar xulosa jadvali

**Operator**| **Tur**| **Qaytarish turi**| **Tavsiya**  
---|---|---|---  
  
`+`, `-`, `*`, `/`| Arifmetik| Yangi ob'yekt| Member yoki Global  
  
`+=`, `-=`, `*=`| Qisqartirilgan| `SinfNomi&` (reference)| Member  
  
`==`, `!=`, `<`, `>`| Taqqoslash| `bool`| Member (const)  
  
`=`| O'zlashtirish| `SinfNomi&` (reference)| Faqat Member  
  
`++`, `--` (prefiks)| Inkrement| `SinfNomi&` (reference)| Member  
  
`++`, `--` (postfiks)| Inkrement| Yangi ob'yekt (eski qiymat)| Member + `int` parametr  
  
`<<`, `>>`| Oqim| `ostream&` / `istream&`| Faqat Global + friend  
  
`[]`| Indeks| Reference| Faqat Member  
  
`()`| Funktor| Istalgan tur| Faqat Member  
  
## 11.2. Eng ko'p yo'l qo'yiladigan xatolar

  1. `**< <**`**operatorini member function sifatida yozish** — bu `p1 << cout;` deb yozishga majbur qiladi. `<<` har doim global funksiya bo'lishi kerak.



  2. **Taqqoslash operatorlarida**`**const**`**ni unutish** — `bool operator==(const Point& obj) const` — ikkala `const` ham kerak.



  3. **O 'zlashtirish operatorida o'ziga o'zini tekshirmaslik** — `if (this == &boshqa) return *this;` yozmaslik `a = a;` da xatoga olib keladi.



  4. **Postfiks**`**++**`**da**`**int**`**parametrini unutish** — kompilyator prefiks va postfiksni ajrata olmaydi.



  5. **Operatorning mantiqini buzish** — `operator+` ichiga ayirish yozish texnik jihatdan ishlaydi, lekin dasturni tushunish imkonsiz bo'ladi.



## 11.3. Mustaqil mashqlar

**1-mashq (oson):** `Vektor2D` sinfi yarating (`x`, `y` maydonlari). Unga `+`, `-`, `==`, `!=` va `<<` operatorlarini qayta yuklang.

**2-mashq (o 'rta):** `Vaqt` sinfi yarating (`soat`, `daqiqa`, `soniya` maydonlari). Unga `+`, `-`, `++` (prefiks/postfiks), `<`, `>`, `==` va `<<` operatorlarini qayta yuklang. 60 soniyadan oshganda daqiqaga, 60 daqiqadan oshganda soatga o'tishni to'g'ri amalga oshiring.

**3-mashq (murakkab):** `Matritsa` (2x2) sinfi yarating. Unga `+`, `-`, `*` (matritsa ko'paytirish), `==`, `[]` (qatorga murojaat), `<<` operatorlarini qayta yuklang.

**4-mashq (qo 'shimcha):** 10-bobdagi `Fraction` sinfiga `double` ga aylantirish operatorini (`operator double()`) va `string` bilan qo'shish imkoniyatini qo'shing.


\newpage

![](https://www.notion.so/icons/luggage-cart_green.svg)

# Class ichidagi static o‘zgaruvchi va metodlar. const metodlar va o‘zgarmas obyektlar.

Ushbu bobda C++ tilining `static` va `const` kalit so'zlari batafsil ko'rib chiqiladi. `static` a'zolar barcha obyektlarga umumiy bo'lgan resurslarni saqlash uchun xizmat qiladi, `const` esa ma'lumotlarning o'zgarmasligini kafolatlaydi va kutilmagan xatolarning oldini oladi.

* * *

## Static tushunchasi — nima va nima uchun?

### 1.1 Muammo: har bir obyektning o'z nusxasi

Odatda, har bir obyekt o'zining alohida maydonlariga ega bo'ladi. Ammo ba'zan barcha obyektlarga umumiy bo'lgan bitta o'zgaruvchi kerak bo'ladi.

**Hayotiy misol:** Universitetdagi talabalar sonini saqlash uchun har bir `Talaba` obyektida alohida hisoblagich tutish mantiqsiz. Bu ma'lumot sinfning o'ziga tegishli — demak, u **static** bo'lishi lozim.

### 1.2 Static o'zgaruvchi xotirada qayerda joylashadi?

C++ dasturi xotirani uchta hududga ajratadi:

**Stack** — lokal o'zgaruvchilar saqlanadi; funksiya tugashi bilan yo'qoladi.

**Heap** — `new` orqali ajratilgan dinamik xotira; dasturchi tomonidan boshqariladi.

**Data Segment** — `static` o'zgaruvchilar aynan shu yerda joylashadi; dastur boshidan oxirigacha yashaydi.

Shu sababli static o'zgaruvchi dastur davomida hech qachon yo'qolmaydi va barcha obyektlar uchun **yagona manzilda** saqlanadi.

### 1.3 Static qachon ishlatiladi?

**Umumiy holat boshqaruvi** — yaratilgan obyektlar soni, umumiy resurslar.

**Singleton namunasi** — dastur davomida faqat bitta nusxada mavjud bo'ladigan sinf.

**Yordamchi funksiyalar** — matematik formulalar, konvertatsiya funksiyalari kabi obyektsiz chaqiriladigan metodlar.

**Sinf darajasidagi konstantalar** — `static const` yoki `static constexpr` yordamida aniqlangan doimiy qiymatlar.

* * *

## Static o'zgaruvchilar

### 2.1 E'lon va ta'rif qoidasi

Static o'zgaruvchi **sinf ichida e 'lon** qilinadi, lekin **sinf tashqarisida ta 'rif** beriladi:
    
    
    class Talaba {
        static int jami;        // e'lon (sinf ichida)
    public:
        Talaba()  { ++jami; }
        ~Talaba() { --jami; }
        static int getJami() { return jami; }
    };
    int Talaba::jami = 0;       // ta'rif (sinf tashqarisida)

**Sababi:** sinf ta'rifi (`.h` faylda) bir nechta joyda `#include` qilinishi mumkin. Agar ta'rif sinf ichida yozilsa, o'zgaruvchi ko'p marta yaratiladi va kompilyatsiya xatoligi yuz beradi.

### 2.2 Amaliy misol: obyekt hisoblagich
    
    
    class Talaba {
        string ism;
        static int jami;
    public:
        Talaba(const string& i) : ism(i) { ++jami; }
        ~Talaba() { --jami; }
        static int getJami() { return jami; }
    };
    int Talaba::jami = 0;
    
    int main() {
        { Talaba a("Alisher"), b("Malika"), c("Jasur");
          cout << "Jami: " << Talaba::getJami() << "\n"; }  // 3
        cout << "Blokdan keyin: " << Talaba::getJami();      // 0
    }

Blok ichida uchta obyekt yaratiladi — hisoblagich 3 ga yetadi. Blok tugagach destruktorlar ishga tushadi va hisoblagich 0 ga qaytadi.

### 2.3 Static o'zgaruvchi qoidalari

**Qoida**| **Izoh**  
---|---  
  
Sinf ichida faqat e'lon| `static int x;` — bu ta'rif emas, shunchaki e'lon  
  
Sinf tashqarisida ta'rif| `int ClassName::x = 0;` — bu majburiy  
  
Dastur davomida yashaydi| Hech qachon yo'q qilinmaydi  
  
`::` orqali kirish| `ClassName::variable` yoki `obj.variable`  
  
`this` ko'rsatkichi yo'q| Static o'zgaruvchi hech qanday obyektga bog'liq emas  
  
* * *

## Static metodlar

### 3.1 Static metod nima?

Static metodlar sinfning o'ziga tegishli bo'lib, hech qanday konkret obyektga bog'lanmaydi. Ularni obyekt yaratmasdan, to'g'ridan-to'g'ri sinf nomi orqali chaqirish mumkin.

Asosiy cheklovlari:

  * `**this**`**ko 'rsatkichi mavjud emas** — metod hech qanday obyektga bog'liq emas.



  * **Oddiy a 'zolarga kira olmaydi** — ular `this` orqali mavjud, `this` esa yo'q.



  * **Faqat static a 'zolar bilan ishlaydi** — static o'zgaruvchilar va boshqa static metodlar.



### 3.2 Static va oddiy metod farqi
    
    
    class Sinf {
        int a = 10;
        static int b;
    public:
        void oddiy()        { cout << a << b; }   // OK: this mavjud
        static void statik() { cout << b; }        // OK: faqat static
        // static ichida a ni o'qib bo'lmaydi — this yo'q!
    };
    int Sinf::b = 5;

### 3.3 Amaliy misol: Singleton namunasi

**Singleton** — dastur davomida faqat bitta nusxada mavjud bo'ladigan obyektlar uchun dizayn namunasi (masalan: konfiguratsiya, log yozuvchisi).
    
    
    class Konfig {
        Konfig() = default;
        static Konfig* misol;
        static string til;
    public:
        static Konfig* getInstance() {
            if (!misol) misol = new Konfig();
            return misol;
        }
        static void setTil(const string& t) { til = t; }
        static string getTil() { return til; }
        static void tozala() { delete misol; misol = nullptr; }
    };
    Konfig* Konfig::misol = nullptr;
    string  Konfig::til    = "uz";
    
    int main() {
        Konfig::setTil("en");
        Konfig* k1 = Konfig::getInstance();
        Konfig* k2 = Konfig::getInstance();
        cout << (k1 == k2 ? "ha" : "yo'q");  // ha — bitta obyekt
        Konfig::tozala();
    }

> `k1 == k2` ifodasi `ha` qaytaradi, chunki ikkala marta ham **bitta** obyekt qaytariladi.

* * *

## const metodlar

### 4.1 const metod nima?

`const` metod — bu sinf obyektini **o 'zgartirmasligini kafolat beruvchi** metod. E'lon oxiriga `const` kalit so'zi qo'yiladi:
    
    
    class Raqam {
        int qiymat;
    public:
        int get() const { return qiymat; }   // faqat o'qiydi — const
        void set(int v) { qiymat = v; }      // o'zgartiradi — const emas
    };

### 4.2 const metodda nima mumkin, nima emas?

**Amal**| **Holati**| **Sababi**  
---|---|---  
  
A'zoni o'qish| ✅ Mumkin| O'zgartirmaydi  
  
A'zoni o'zgartirish| ❌ Mumkin emas| const kafolatini buzadi  
  
Boshqa const metodlarni chaqirish| ✅ Mumkin| Ular ham o'zgartirmaydi  
  
Non-const metodlarni chaqirish| ❌ Mumkin emas| Ular o'zgartirishi mumkin  
  
Static a'zolarni o'zgartirish| ✅ Mumkin| Static a'zolar `this`ga bog'liq emas  
  
mutable a'zolarni o'zgartirish| ✅ Mumkin| mutable — maxsus istisno  
  
### 4.3 Amaliy misol: to'rtburchak sinfi
    
    
    class Tortburchak {
        double eni, boyi;
    public:
        Tortburchak(double e, double b) : eni(e), boyi(b) {}
    
        double yuza()     const { return eni * boyi; }
        double perimetr() const { return 2 * (eni + boyi); }
        double diagonal() const { return sqrt(eni*eni + boyi*boyi); }
        bool kvadratMi()  const { return eni == boyi; }
    
        void kattalashtir(double k) { eni *= k; boyi *= k; }  // non-const
    };
    
    int main() {
        Tortburchak t(5.0, 3.0);
        cout << "Yuza: " << t.yuza() << "\n";         // 15
        t.kattalashtir(2.0);
        cout << "Yangi yuza: " << t.yuza() << "\n";   // 60
    }

* * *

# O'zgarmas (const) obyektlar

### 5.1 const obyekt nima?

`const` bilan yaratilgan obyektni **umuman o 'zgartirib bo'lmaydi**. Bunday obyektda faqat `const` deb belgilangan metodlarni chaqirish mumkin:
    
    
    const Tortburchak t(4.0, 6.0);
    cout << t.yuza();        // ✅ yuza() — const metod
    // t.kattalashtir(2);    // ❌ XATO! non-const metod

### 5.2 const referens parametrlar

Funksiyaga katta obyekt uzatilganda **const referens** ishlatish — professional C++ kodning belgisi:
    
    
    // ❌ Yomon: nusxa oladi — sekin
    void chiqar(Tortburchak t);
    
    // ❌ Yomon: o'zgartirishi mumkin — xavfli
    void chiqar(Tortburchak& t);
    
    // ✅ Yaxshi: tez va xavfsiz
    void chiqar(const Tortburchak& t);

`const referens` = **tezlik** (nusxa yo'q) + **xavfsizlik** (o'zgartirish mumkin emas).

### 5.3 const va non-const versiyalar (overloading)

Bitta metodning ikki versiyasini yozish mumkin — biri `const` obyektlar, biri oddiy obyektlar uchun:
    
    
    class IntArray {
        vector<int> data;
    public:
        IntArray(initializer_list<int> l) : data(l) {}
        int& operator[](int i)             { return data[i]; }  // o'zgartirish
        const int& operator[](int i) const { return data[i]; }  // faqat o'qish
        int size() const { return data.size(); }
    };

Kompilyator obyektning `const` yoki non-const ekaniga qarab tegishli versiyani tanlaydi.

* * *

## mutable kalit so'zi

### 6.1 mutable nima?

`mutable` — `const` metod ichida ham o'zgarishiga ruxsat beriladigan maxsus kalit so'z. U `const` kafolatini butunlay buzmasdan, **kesh va statistika** kabi ichki tafsilotlar uchun istisno yaratadi.

**Misol holat:** murakkab hisob natijasini har safar qayta hisoblash o'rniga, birinchi marta hisoblash va keyingi murojaat uchun saqlash (lazy evaluation) kerak bo'lsa — `mutable` ishlatiladi.

### 6.2 Amaliy misol: kesh bilan hisoblash
    
    
    class Doira {
        double radius;
        mutable bool   hisoblangan = false;
        mutable double kesh = 0.0;
    public:
        Doira(double r) : radius(r) {}
    
        double yuza() const {
            if (!hisoblangan) {
                kesh = M_PI * radius * radius;
                hisoblangan = true;
            }
            return kesh;
        }
    
        void setRadius(double r) {
            radius = r;
            hisoblangan = false;    // eski kesh bekor
        }
    };

`yuza()` birinchi chaqiruvda hisob bajaradi va natijani keshga saqlaydi. Keyingi chaqiruvlarda tayyor natija qaytariladi.

### 6.3 mutable ni qachon ishlatish to'g'ri?

**Holat**| **Maqbulmi?**  
---|---  
  
Kesh (lazy evaluation)| ✅ To'g'ri foydalanish  
  
Hisoblash statistikasi / logging| ✅ To'g'ri foydalanish  
  
Mutex (thread xavfsizligi)| ✅ To'g'ri foydalanish  
  
Asosiy mantiqni o'zgartirish| ❌ Noto'g'ri foydalanish  
  
const kafolatini chetlab o'tish| ❌ Noto'g'ri foydalanish  
  
* * *

## static const va constexpr

### 7.1 Sinf darajasidagi konstantalar

`static const` yoki `static constexpr` — sinfga tegishli doimiy qiymatlarni e'lon qilishning eng samarali usuli:
    
    
    class Matematik {
    public:
        static const int MAKSIMUM = 1000;
        static constexpr double PI = 3.14159265358979;
    
        static double aylanaUzunligi(double r) { return 2.0 * PI * r; }
        static bool chegaradaMi(int x) { return x >= -1000 && x <= MAKSIMUM; }
    };

### 7.2 static const va constexpr farqi

**Xususiyat**| **static const**| **static constexpr**  
---|---|---  
  
Hisoblash vaqti| Runtime yoki compile-time| Faqat compile-time  
  
Tezlik| Biroz sekinroq| Eng tez (nol overhead)  
  
Array o'lchami sifatida| Cheklangan| ✅ Doim mumkin  
  
Tavsiya (C++11+)| Eski kod uchun| ✅ Zamonaviy uslub  
  
* * *

## Tez-tez uchraydigan xatolar

### 8.1 Static a'zoni sinf ichida ta'riflash
    
    
    // ❌ XATO
    class Sinf { static int x = 0; };       // int uchun sinf ichida ta'rif bermaydi
    
    // ✅ TO'G'RI
    class Sinf {
        static int x;                        // faqat e'lon
        static const int Y = 5;             // butun const — istisno
        static constexpr double PI = 3.14;  // constexpr — doim mumkin
    };
    int Sinf::x = 0;                        // ta'rif tashqarida

### 8.2 Static metoddan this ishlatishga urinish
    
    
    class Sinf {
        int a = 10;
        static int b;
    public:
        static void xato() {
            // cout << a;   // XATO: this kerak
            cout << b;      // OK: static a'zo
        }
    };

### 8.3 const metoddan non-const metod chaqirish
    
    
    class Sinf {
        int x;
    public:
        void yangilaX()          { x = 0; }
        void const_metod() const {
            // yangilaX();  // XATO: x ni o'zgartirishi mumkin
        }
    };

### 8.4 Non-const metodni const obyektdan chaqirish
    
    
    const Tortburchak t(4.0, 6.0);
    t.yuza();            // ✅ const metod
    // t.kattalashtir(2); // ❌ non-const metod

* * *

# Mashqlar

  * 📝 Mashq 1 (Oson): Hisoblagich sinfi

`jami_nusxalar` static o'zgaruvchisini yarating. Konstruktorda oshiring, destruktorda kamaytiring:
        
        class Hisoblagich {
            static int jami_nusxalar;
            int qiymat;
        public:
            Hisoblagich();
            ~Hisoblagich();
            void oshir();
            int get()     const;
            static int getJami();
        };




  * 📝 Mashq 2 (O'rta): Matritsa sinfi

`const` metodlar bilan 2D matritsa sinfi yozing:
        
        class Matritsa {
            vector<vector<double>> data;
            int q, u;
        public:
            Matritsa(int q, int u);
            double get(int i, int j)  const;
            void   set(int i, int j, double v);
            Matritsa qoshish(const Matritsa& b) const;
            double izKoz()  const;
            void   chiqar() const;
        };




  * 📝 Mashq 3 (Qiyin): Kesh bilan veb-sahifa yuklovchi

`static` va `mutable` ni birgalikda qo'llab, kesh mexanizmini amalga oshiring:
        
        class SahifaYuklovchi {
            static int jami_yuklamalar;
            mutable unordered_map<string,string> kesh;
            mutable int kesh_yutuqlari = 0;
        public:
            string yukla(const string& url) const;
            static int getJami();
            double getSamaradorlik() const;
        };





\newpage

![](https://www.notion.so/icons/categories_green.svg)

# Ketma-ket konteynerlar: std::vector, std::list, std::deque

C++ standart kutubxonasining eng muhim qismlaridan biri — **STL (Standard Template Library)** konteynerlaridir. Konteynerlar ma'lumotlarni xotirada saqlash va boshqarish uchun mo'ljallangan shablon sinflaridir. Ushbu qo'llanmada biz uchta asosiy **ketma-ket konteyner** — `std::vector`, `std::list` va `std::deque` ning ichki tuzilishini, xotiradagi joylashuvini va ishlash tezligi farqlarini batafsil ko'rib chiqamiz.

* * *

# 1-bob. Ketma-ket konteynerlarga kirish

## 1.1. Konteyner nima?

Dasturlashda **konteyner** — bu bir nechta ma'lumotlarni bitta ob'yekt ichida tartibli saqlash imkonini beradigan ma'lumotlar tuzilmasidir. C++ standart kutubxonasida konteynerlar uchta asosiy guruhga bo'linadi:

  * **Ketma-ket konteynerlar (Sequence containers):** Elementlar qo'shilgan tartibda saqlanadi. Har bir elementning aniq o'rni (pozitsiyasi) bor. Bunga `vector`, `list`, `deque`, `array`, `forward_list` kiradi.



  * **Assotsiativ konteynerlar (Associative containers):** Elementlar kalit bo'yicha tartiblangan holda saqlanadi. Bunga `set`, `map`, `multiset`, `multimap` kiradi.



  * **Konteyner adaptorlar (Container adapters):** Mavjud konteynerlar ustiga qurilgan maxsus interfeyslar. Bunga `stack`, `queue`, `priority_queue` kiradi.



Bu qo'llanmada biz faqat birinchi guruh — **ketma-ket konteynerlar** bilan ishlaymiz.

## 1.2. Ketma-ket konteynerlar nima uchun kerak?

Dastur yozish jarayonida ma'lumotlarni tartibli saqlash zarurati doimo paydo bo'ladi: talabalar ro'yxati, buyurtmalar ketma-ketligi, musiqa playlisti, brauzer tab'lari va boshqalar. Bu kabi holatlarda elementlarning **qo 'shilish tartibi saqlanishi** muhim bo'ladi.

Ketma-ket konteynerlar aynan shu ehtiyojni qondiradi — ular elementlarni dasturchi belgilagan tartibda saqlaydi va bu tartibni o'zgartirmaydi (agar dasturchi o'zi maxsus tartiblashtirmasa).

## 1.3. Uchta asosiy ketma-ket konteyner

C++ standart kutubxonasi bir nechta ketma-ket konteynerlarni taqdim etsa-da, amaliyotda eng ko'p ishlatiladigan uchtasi quyidagilar:

**Konteyner**| **Ichki tuzilishi**| **Asosiy xususiyati**  
---|---|---  
  
`std::vector`| Dinamik massiv| Tez murojaat, oxirga tez qo'shish  
  
`std::list`| Ikki tomonlama bog'langan ro'yxat| Istalgan joyga tez qo'shish/o'chirish  
  
`std::deque`| Blokli dinamik massiv| Ikkala uchdan tez qo'shish  
  
## 1.4. Qaysi konteyner qachon ishlatiladi?

Umumiy ko'rsatma sifatida quyidagi oddiy qoidaga amal qilish mumkin:

  * **Odatdagi holatlarda** → `vector` (90% hollarda eng to'g'ri tanlov).



  * **Elementlarni o 'rtaga tez-tez qo'shish/o'chirish kerak bo'lsa** → `list`.



  * **Ikkala uchdan (boshi va oxiridan) tez qo 'shish kerak bo'lsa** → `deque`.



Bu qoidaning ortidagi sabablarni keyingi boblarda batafsil ko'rib chiqamiz.

* * *

# 2-bob. `std::vector` — Dinamik massiv

## 2.1. `vector` nima?

`std::vector` — bu C++ standart kutubxonasidagi eng ko'p ishlatiladigan konteynerdir. U aslida **dinamik massiv** bo'lib, oddiy C-massivdan farqli o'laroq, hajmini dastur ishlash vaqtida avtomatik o'zgartira oladi. Yangi element qo'shilsa — o'zi kengayadi, element o'chirilsa — hajmi kamayadi.

Ishlatish uchun `<vector>` header faylini qo'shish kerak:
    
    
    #include <vector>
    using namespace std;
    
    vector<int> sonlar;           // Bo'sh vektor
    vector<string> ismlar = {"Ali", "Vali", "Sami"};  // Boshlang'ich qiymatlar
    vector<double> baholar(5, 0.0);  // 5 ta element, hammasi 0.0

## 2.2. Xotirada joylashuvi: uzluksiz xotira bloki

`vector` ning eng muhim xususiyati shundaki, uning barcha elementlari xotirada **uzluksiz (contiguous)** joylashadi — ya'ni bir-birining yonida, ketma-ket tartibda. Bu xuddi oddiy C-massivdek ishlaydi.

Tasavvur qiling, xotira — bu uzun javon. `vector` elementlari shu javonda yonma-yon qo'yilgan kitoblarga o'xshaydi. Ularni topish uchun faqat birinchisining joyini va tartib raqamini bilish kifoya.

Bu xususiyat ikki muhim afzallik beradi:

  * **Tez murojaat:** Istalgan elementga bir zumda (O(1)) murojaat qilish mumkin — chunki manzilni hisoblash juda oddiy: `boshlanish_manzili + index * element_hajmi`.



  * **Kesh samadorligi (cache-friendliness):** Protsessor keshi ketma-ket joylashgan ma'lumotlarni bir yo'la yuklay oladi, bu esa `vector` ni eng tez konteynerga aylantiradi.



## 2.3. `size()` va `capacity()` farqi

`vector` da ikkita muhim tushuncha bor — **hajm** va **sig 'im**:

  * `**size()**` — vektor ichida **hozirda mavjud** elementlar soni.



  * `**capacity()**` — vektorga **qo 'shimcha xotira ajratmasdan** sig'adigan elementlar soni.


    
    
    vector<int> v;
    cout << "Hajm: " << v.size() << endl;      // 0
    cout << "Sig'im: " << v.capacity() << endl;  // 0
    
    v.push_back(10);
    v.push_back(20);
    v.push_back(30);
    
    cout << "Hajm: " << v.size() << endl;      // 3
    cout << "Sig'im: " << v.capacity() << endl;  // 4 (yoki undan ko'p)

`capacity()` har doim `size()` ga teng yoki undan katta bo'ladi. Kompilyator kelajakda element qo'shilishi mumkinligini hisobga olib, qo'shimcha joy ajratib qo'yadi.

## 2.4. Elementlarni qo'shish va o'chirish
    
    
    vector<int> v = {10, 20, 30};
    
    // Oxirga qo'shish — O(1) amortizatsiyalangan
    v.push_back(40);          // {10, 20, 30, 40}
    
    // Oxirgisini o'chirish — O(1)
    v.pop_back();             // {10, 20, 30}
    
    // O'rtaga qo'shish — O(n) chunki elementlar suriladi
    v.insert(v.begin() + 1, 15);  // {10, 15, 20, 30}
    
    // O'rtadan o'chirish — O(n) chunki elementlar suriladi
    v.erase(v.begin() + 2);       // {10, 15, 30}
    
    // Oxirga yangi element yaratib qo'shish (C++11)
    v.emplace_back(50);           // {10, 15, 30, 50}

Oxirga qo'shish (`push_back`) va oxirgini o'chirish (`pop_back`) juda tez (O(1)) bo'ladi. Lekin o'rtaga yoki boshiga qo'shish/o'chirish **sekin** (O(n)), chunki qolgan barcha elementlarni surish kerak bo'ladi.

## 2.5. Sig'im kengayishi mexanizmi (Reallocation)

Qachonki `size()` miqdori `capacity()` ga teng bo'lib qolsa va yangi element qo'shilsa, vektor quyidagi ishlarni bajaradi:

  1. Yangi, kattaroq xotira bloki ajratiladi (odatda hozirgi sig'imning **2 baravar** i).



  2. Barcha mavjud elementlar eski blokdan **yangi blokga ko 'chiriladi**.



  3. Eski xotira bloki **bo 'shatiladi**.



Bu jarayon **reallocation** (qayta ajratish) deb ataladi. U qimmatbaho operatsiya bo'lgani uchun, `vector` sig'imni har safar kattaroq oshiradi — shunda qayta ajratish kamroq sodir bo'ladi.

Shuning uchun `push_back` ning vaqt murakkabligi **amortizatsiyalangan O(1)** deb ataladi — ko'p hollarda O(1), lekin vaqti-vaqti bilan reallocation sodir bo'lganda O(n).

## 2.6. `reserve()` va `shrink_to_fit()`

Agar oldindan qancha element bo'lishini bilsangiz, `reserve()` yordamida sig'imni oldindan belgilash mumkin. Bu reallocation sonini kamaytiradi va dasturni tezlashtiradi:
    
    
    vector<int> v;
    v.reserve(1000);  // 1000 ta element uchun joy ajratildi
    // Endi 1000 ta push_back qilguncha reallocation bo'lmaydi
    
    cout << "Hajm: " << v.size() << endl;      // 0 (element hali yo'q)
    cout << "Sig'im: " << v.capacity() << endl;  // 1000

`shrink_to_fit()` esa ortiqcha ajratilgan xotirani bo'shatadi:
    
    
    v.shrink_to_fit();  // capacity() ni size() ga teng qilishga harakat qiladi

## 2.7. Elementlarga murojaat

`vector` da elementlarga bir nechta usulda murojaat qilish mumkin:
    
    
    vector<int> v = {10, 20, 30, 40, 50};
    
    // 1. operator[] — tez, lekin chegarani tekshirmaydi
    cout << v[2] << endl;        // 30
    
    // 2. at() — chegarani tekshiradi, xato bo'lsa out_of_range otadi
    cout << v.at(2) << endl;     // 30
    // v.at(100);                // out_of_range xatosi!
    
    // 3. front() va back() — birinchi va oxirgi element
    cout << v.front() << endl;   // 10
    cout << v.back() << endl;    // 50
    
    // 4. data() — ichki massivga ko'rsatkich (C-massiv kabi)
    int* ptr = v.data();
    cout << ptr[0] << endl;      // 10

`operator[]` tezroq ishlaydi, lekin xavfli — chegaradan chiqsa ham xato bermaydi (undefined behavior). `at()` esa xavfsizroq — chegaradan chiqsa `out_of_range` istisnosi otadi.

## 2.8. Iterator invalidation

`vector` bilan ishlashda eng ko'p xato qilinadigan jihat — **iteratorlarning yaroqsiz bo 'lishi (iterator invalidation)**. Quyidagi holatlarda vektor iteratorlari yaroqsiz bo'ladi:

  * **Reallocation sodir bo 'lganda** — barcha iteratorlar yaroqsiz bo'ladi (chunki elementlar yangi manzilga ko'chadi).



  * **Element qo 'shilganda (insert)** — qo'shilgan nuqtadan keyingi barcha iteratorlar yaroqsiz bo'ladi.



  * **Element o 'chirilganda (erase)** — o'chirilgan nuqtadan keyingi barcha iteratorlar yaroqsiz bo'ladi.


    
    
    vector<int> v = {10, 20, 30};
    auto it = v.begin() + 1;  // 20 ga ishora qiladi
    
    v.push_back(40);  // Reallocation bo'lishi mumkin!
    // Endi 'it' YAROQSIZ — uni ishlatish xavfli!

## 2.9. Ishlash tezligi (Big-O)

**Operatsiya**| **Murakkablik**| **Izoh**  
---|---|---  
  
Elementga murojaat (`v[i]`)| **O(1)**|  Indeks orqali tez murojaat  
  
Oxirga qo'shish (`push_back`)| **O(1)** amortizatsiyalangan| Reallocation paytida O(n)  
  
Oxirgini o'chirish (`pop_back`)| **O(1)**|  Doim tez  
  
Boshiga qo'shish| **O(n)**|  Barcha elementlar suriladi  
  
O'rtaga qo'shish/o'chirish| **O(n)**|  Keyingi elementlar suriladi  
  
Qidirish| **O(n)**|  Ketma-ket ko'rib chiqish  
  
## 2.10. Amaliy kod misoli
    
    
    #include <iostream>
    #include <vector>
    #include <algorithm>
    using namespace std;
    
    int main() {
        vector<int> baholar;
    
        // Elementlarni qo'shish
        baholar.push_back(85);
        baholar.push_back(92);
        baholar.push_back(78);
        baholar.push_back(96);
        baholar.push_back(88);
    
        // Saralash
        sort(baholar.begin(), baholar.end());
    
        // Chiqarish
        cout << "Saralangan baholar: ";
        for (int b : baholar) {
            cout << b << " ";
        }
        cout << endl;
    
        // O'rtacha hisoblash
        double yigindi = 0;
        for (int b : baholar) yigindi += b;
        cout << "O'rtacha: " << yigindi / baholar.size() << endl;
    
        // Eng katta va eng kichik
        cout << "Eng past: " << baholar.front() << endl;
        cout << "Eng yuqori: " << baholar.back() << endl;
    
        // Ma'lumot
        cout << "Soni: " << baholar.size() << endl;
        cout << "Sig'im: " << baholar.capacity() << endl;
    
        return 0;
    }

**Natija:**
    
    
    Saralangan baholar: 78 85 88 92 96
    O'rtacha: 87.8
    Eng past: 78
    Eng yuqori: 96
    Soni: 5
    Sig'im: 8

* * *

# 3-bob. `std::list` — Ikki tomonlama bog'langan ro'yxat

## 3.1. `list` nima?

`std::list` — bu **ikki tomonlama bog 'langan ro'yxat (doubly linked list)** asosida qurilgan konteynerdir. `vector` dan butunlay boshqacha tuzilishga ega — elementlar xotirada bir-biridan alohida joylarda saqlanadi va ular **ko 'rsatkichlar** orqali bir-biriga bog'langan.

Ishlatish uchun `<list>` header faylini qo'shish kerak:
    
    
    #include <list>
    using namespace std;
    
    list<int> sonlar;                           // Bo'sh ro'yxat
    list<string> ismlar = {"Ali", "Vali", "Sami"}; // Boshlang'ich qiymatlar

## 3.2. Xotirada joylashuvi: tarqoq tugunlar

`vector` dan farqli o'laroq, `list` elementlari xotirada **tarqoq (non-contiguous)** holda joylashadi. Har bir element alohida xotira blokida (tugun — node) saqlanadi va tugunlar bir-biriga ko'rsatkichlar orqali bog'langan.

Buni hayotiy misolga o'xshatish mumkin: `vector` — bu bitta uzun javondagi kitoblar (yonma-yon turadi). `list` esa turli xonalarga tarqalib ketgan kitoblar bo'lib, har bir kitobda "keyingi kitob falonchi xonada" degan yozuv bor.

## 3.3. Tugun (Node) tuzilishi

Har bir tugun uchta qismdan iborat:
    
    
    +------+------+------+
    | prev | data | next |
    +------+------+------+

  * `**prev**` — oldingi tugunga ko'rsatkich.



  * `**data**` — elementning o'zi (qiymati).



  * `**next**` — keyingi tugunga ko'rsatkich.



Birinchi tugunning `prev` ko'rsatkichi va oxirgi tugunning `next` ko'rsatkichi `nullptr` ga ishora qiladi (yoki sentinel node ga, kompilyatorga qarab).

## 3.4. Elementlarni qo'shish va o'chirish

`list` ning eng kuchli tomoni — istalgan joyga element qo'shish yoki o'chirish **O(1)** vaqtda bajariladi (agar iteratoringiz shu joyda turgan bo'lsa):
    
    
    list<int> l = {10, 20, 30};
    
    // Oxirga qo'shish — O(1)
    l.push_back(40);            // {10, 20, 30, 40}
    
    // Boshiga qo'shish — O(1)
    l.push_front(5);            // {5, 10, 20, 30, 40}
    
    // Oxirgini o'chirish — O(1)
    l.pop_back();               // {5, 10, 20, 30}
    
    // Birinchini o'chirish — O(1)
    l.pop_front();              // {10, 20, 30}
    
    // O'rtaga qo'shish — O(1) (iterator bo'lsa)
    auto it = l.begin();
    advance(it, 1);             // 20 ga ishora qiladi
    l.insert(it, 15);           // {10, 15, 20, 30}
    
    // O'rtadan o'chirish — O(1) (iterator bo'lsa)
    it = l.begin();
    advance(it, 2);             // 20 ga ishora qiladi
    l.erase(it);                // {10, 15, 30}

`list` da qo'shish/o'chirish paytida boshqa elementlar **surilmaydi** — faqat ko'rsatkichlar o'zgartiriladi. Bu juda muhim afzallik.

## 3.5. `splice()` — elementlarni bir ro'yxatdan boshqasiga ko'chirish

`list` ning o'ziga xos va juda kuchli metodi — `splice()`. U elementlarni bir ro'yxatdan boshqasiga **nusxa ko 'chirmasdan, shunchaki ko'rsatkichlarni qayta bog'lash** orqali ko'chiradi. Bu O(1) vaqtda bajariladi:
    
    
    list<int> l1 = {1, 2, 3};
    list<int> l2 = {10, 20, 30};
    
    // l2 ning barcha elementlarini l1 ning boshiga ko'chirish
    l1.splice(l1.begin(), l2);
    // l1: {10, 20, 30, 1, 2, 3}
    // l2: {} (bo'sh qoladi)

## 3.6. `list` ga xos maxsus metodlar

`list` boshqa konteynerlardan farqli o'laroq, o'zining **ichki** `sort()`, `merge()`, `unique()`, `reverse()` va `remove()` metodlariga ega:
    
    
    list<int> l = {30, 10, 50, 20, 10, 40, 10};
    
    // Tartiblash (list ning o'z sort metodi — merge sort ishlatadi)
    l.sort();                  // {10, 10, 10, 20, 30, 40, 50}
    
    // Ketma-ket takroriy elementlarni o'chirish
    l.unique();                // {10, 20, 30, 40, 50}
    
    // Muayyan qiymatni o'chirish
    l.remove(30);              // {10, 20, 40, 50}
    
    // Teskari tartib
    l.reverse();               // {50, 40, 20, 10}

💡

Nima uchun `list` da o'zining `sort()` metodi bor? Chunki STL ning `std::sort()` algoritmi **Random Access Iterator** talab qiladi. `list` iteratorlari esa faqat **Bidirectional** — ya'ni faqat oldinga va orqaga yura oladi, tasodifiy sakrash mumkin emas. Shu sababli `list` o'z ichki saralash algoritmi (merge sort) ni ishlatadi.

## 3.7. Elementlarga murojaat

`list` da **tasodifiy murojaat (random access) yo 'q!** Ya'ni `l[3]` yoki `l.at(3)` deb yozib bo'lmaydi. Faqat birinchi va oxirgi elementga tez murojaat qilish mumkin:
    
    
    list<int> l = {10, 20, 30, 40, 50};
    
    cout << l.front() << endl;   // 10 — O(1)
    cout << l.back() << endl;    // 50 — O(1)
    
    // 3-elementga kirish uchun — iterator bilan yurish kerak
    auto it = l.begin();
    advance(it, 2);  // 2 ta qadam — O(n)
    cout << *it << endl;  // 30

Bu `list` ning eng katta kamchiligidir — istalgan elementga kirishda ro'yxatni boshidan (yoki oxiridan) bosqichma-bosqich yurish kerak.

## 3.8. Iterator invalidation

`list` da iterator invalidation xavfi **juda kam**. Faqat o'chirilgan element iteratori yaroqsiz bo'ladi. Qolgan barcha iteratorlar amal qilishda davom etadi — chunki boshqa elementlarning xotiradagi manzili o'zgarmaydi:
    
    
    list<int> l = {10, 20, 30};
    auto it = l.begin();  // 10 ga ishora qiladi
    
    l.push_back(40);      // ✅ it hali ham yaroqli
    l.push_front(5);      // ✅ it hali ham yaroqli

Bu `vector` dan muhim afzallik — `vector` da har qanday qo'shish/o'chirish iteratorlarni buzishi mumkin.

## 3.9. Ishlash tezligi (Big-O)

**Operatsiya**| **Murakkablik**| **Izoh**  
---|---|---  
  
Elementga murojaat| **O(n)**|  Boshidan yurish kerak  
  
Boshiga qo'shish/o'chirish| **O(1)**|  Faqat ko'rsatkichlar o'zgaradi  
  
Oxirga qo'shish/o'chirish| **O(1)**|  Faqat ko'rsatkichlar o'zgaradi  
  
O'rtaga qo'shish/o'chirish| **O(1)**|  Iterator bo'lsa — faqat ko'rsatkichlar  
  
Qidirish| **O(n)**|  Ketma-ket ko'rib chiqish  
  
## 3.10. `std::forward_list` haqida qisqacha

C++11 da `std::forward_list` — **bir tomonlama bog 'langan ro'yxat (singly linked list)** ham kiritilgan. U `list` ga o'xshash, lekin har bir tugunda faqat `next` ko'rsatkich bor (`prev` yo'q). Bu kamroq xotira sarflaydi, lekin faqat oldinga yurish mumkin.

## 3.11. Amaliy kod misoli
    
    
    #include <iostream>
    #include <list>
    using namespace std;
    
    int main() {
        list<string> playlist;
    
        // Qo'shiqlar qo'shish
        playlist.push_back("Bahor keldi");
        playlist.push_back("Onam");
        playlist.push_front("Vatan");
        playlist.push_back("Salom");
    
        // Ro'yxatni chiqarish
        cout << "Playlist:" << endl;
        int tartib = 1;
        for (const string &qoshiq : playlist) {
            cout << tartib++ << ". " << qoshiq << endl;
        }
    
        // Birinchi va oxirgi
        cout << "\nBirinchi: " << playlist.front() << endl;
        cout << "Oxirgi: " << playlist.back() << endl;
    
        // Teskari tartib
        playlist.reverse();
        cout << "\nTeskari playlist:" << endl;
        for (const string &qoshiq : playlist) {
            cout << "- " << qoshiq << endl;
        }
    
        cout << "\nUmumiy: " << playlist.size() << " ta qo'shiq" << endl;
    
        return 0;
    }

**Natija:**
    
    
    Playlist:
    1. Vatan
    2. Bahor keldi
    3. Onam
    4. Salom
    
    Birinchi: Vatan
    Oxirgi: Salom
    
    Teskari playlist:
    - Salom
    - Onam
    - Bahor keldi
    - Vatan
    
    Umumiy: 4 ta qo'shiq

* * *

# 4-bob. `std::deque` — Ikki tomonlama navbat

## 4.1. `deque` nima?

`std::deque` ("deck" deb o'qiladi, Double-Ended Queue) — bu **ikkala uchidan tez qo 'shish va o'chirish** imkonini beradigan konteynerdir. U `vector` va `list` ning eng yaxshi xususiyatlarini birlashtirgan o'ziga xos tuzilmaga ega.

Ishlatish uchun `<deque>` header faylini qo'shish kerak:
    
    
    #include <deque>
    using namespace std;
    
    deque<int> d;                           // Bo'sh deque
    deque<string> buyruqlar = {"ochish", "yopish"};  // Boshlang'ich qiymatlar

## 4.2. Xotirada joylashuvi: blokli tuzilma

`deque` xotirada **bir nechta alohida bloklar (chunks)** shaklida saqlanadi. Bu bloklar o'z navbatida **markaziy xarita (map)** deb ataladigan ko'rsatkichlar massivi orqali boshqariladi.

Tasavvur qiling, `vector` — bu bitta uzun javon, `list` — turli xonalardagi kitoblar. `deque` esa **bir nechta kichik javonlar** bo'lib, ular markaziy katalog orqali boshqariladi.

Bu tuzilmaning afzalliklari:

  * Boshiga element qo'shish uchun butun massivni surish shart emas — yangi blok qo'shiladi.



  * Oxiriga element qo'shish ham yangi blok qo'shish bilan hal bo'ladi.



  * Tasodifiy murojaat ham mumkin — chunki markaziy xarita orqali kerakli blok va undagi indeks hisoblanadi.



## 4.3. Ikki tomondan tez qo'shish

`deque` ning boshqa konteynerlardan asosiy farqi — **ikkala uchdan** O(1) vaqtda qo'shish/o'chirish:
    
    
    deque<int> d = {20, 30};
    
    // Oxirga qo'shish — O(1)
    d.push_back(40);          // {20, 30, 40}
    
    // Boshiga qo'shish — O(1)  (vector da bu O(n)!)
    d.push_front(10);         // {10, 20, 30, 40}
    
    // Oxirgini o'chirish — O(1)
    d.pop_back();             // {10, 20, 30}
    
    // Birinchini o'chirish — O(1)  (vector da bu O(n)!)
    d.pop_front();            // {20, 30}

Bu `vector` dan muhim afzallik — `vector` da boshiga qo'shish/o'chirish O(n) bo'ladi, chunki barcha elementlarni surish kerak. `deque` da esa bu O(1).

## 4.4. O'rtaga qo'shish va o'chirish
    
    
    deque<int> d = {10, 20, 30, 40};
    
    // O'rtaga qo'shish — O(n)
    d.insert(d.begin() + 2, 25);   // {10, 20, 25, 30, 40}
    
    // O'rtadan o'chirish — O(n)
    d.erase(d.begin() + 1);        // {10, 25, 30, 40}

O'rtaga qo'shish/o'chirish `vector` kabi O(n) bo'ladi — chunki elementlarni surish kerak.

## 4.5. Elementlarga murojaat

`deque` da `vector` kabi **tasodifiy murojaat (random access)** mavjud:
    
    
    deque<int> d = {10, 20, 30, 40, 50};
    
    cout << d[2] << endl;        // 30 — O(1)
    cout << d.at(3) << endl;     // 40 — O(1), chegarani tekshiradi
    cout << d.front() << endl;   // 10 — O(1)
    cout << d.back() << endl;    // 50 — O(1)

Lekin `deque` da `data()` metodi yo'q — chunki elementlar xotirada uzluksiz emas.

## 4.6. Iterator invalidation

`deque` da iterator invalidation `vector` ga o'xshash, lekin ba'zi farqlari bor:

  * **Boshiga yoki oxirga qo 'shishda** — barcha iteratorlar yaroqsiz bo'lishi mumkin, lekin **referenslar yaroqli qoladi**.



  * **O 'rtaga qo'shish/o'chirishda** — barcha iteratorlar va referenslar yaroqsiz bo'ladi.



## 4.7. Ishlash tezligi (Big-O)

**Operatsiya**| **Murakkablik**| **Izoh**  
---|---|---  
  
Elementga murojaat (`d[i]`)| **O(1)**|  Indeks orqali murojaat  
  
Oxirga qo'shish/o'chirish| **O(1)**|  Yangi blok qo'shiladi  
  
Boshiga qo'shish/o'chirish| **O(1)**|  Yangi blok qo'shiladi  
  
O'rtaga qo'shish/o'chirish| **O(n)**|  Elementlar suriladi  
  
Qidirish| **O(n)**|  Ketma-ket ko'rib chiqish  
  
## 4.8. Amaliy kod misoli
    
    
    #include <iostream>
    #include <deque>
    using namespace std;
    
    int main() {
        deque<string> brauzerTablar;
    
        // Tab'larni qo'shish
        brauzerTablar.push_back("Google");
        brauzerTablar.push_back("YouTube");
        brauzerTablar.push_back("GitHub");
        brauzerTablar.push_front("Gmail");  // Boshiga qo'shish — tez!
    
        // Tab'larni chiqarish
        cout << "Brauzer tab'lari:" << endl;
        for (int i = 0; i < brauzerTablar.size(); i++) {
            cout << "  Tab " << i + 1 << ": " << brauzerTablar[i] << endl;
        }
    
        // Birinchi tabni yopish
        cout << "\nYopildi: " << brauzerTablar.front() << endl;
        brauzerTablar.pop_front();
    
        // Oxirgi tabni yopish
        cout << "Yopildi: " << brauzerTablar.back() << endl;
        brauzerTablar.pop_back();
    
        cout << "\nQolgan tab'lar: ";
        for (const string &tab : brauzerTablar) {
            cout << tab << " ";
        }
        cout << endl;
    
        return 0;
    }

**Natija:**
    
    
    Brauzer tab'lari:
      Tab 1: Gmail
      Tab 2: Google
      Tab 3: YouTube
      Tab 4: GitHub
    
    Yopildi: Gmail
    Yopildi: GitHub
    
    Qolgan tab'lar: Google YouTube

* * *

# 5-bob. Xotirada joylashuv farqlari

## 5.1. `vector` xotira modeli
    
    
      Uzluksiz xotira bloki
      ┌────┬────┬────┬────┬────┬────┬────┐
      │ 10 │ 20 │ 30 │ 40 │ 50 │    │    │
      └────┴────┴────┴────┴────┴────┴────┘
      ↑                        ↑         ↑
    begin()                  size=5   capacity=7

Barcha elementlar **bitta uzluksiz xotira bloki** da joylashadi. `size` — hozirgi elementlar soni, `capacity` — ajratilgan umumiy joy.

## 5.2. `list` xotira modeli
    
    
    ┌─────────┐    ┌─────────┐    ┌─────────┐
    │ prev: ∅ │    │ prev: ──┼───→│ prev: ──┼───→
    │ data: 10│←───┼─next    │←───┼─next    │
    │ next: ──┼───→│ data: 20│    │ data: 30│
    └─────────┘    └─────────┘    └─────────┘
     (0x1A00)       (0x2F40)       (0x8B20)
      Tarqoq manzillar!

Har bir element **alohida tugun** da, xotiraning turli joylarida saqlanadi. Tugunlar `prev` va `next` ko'rsatkichlar orqali bog'langan.

## 5.3. `deque` xotira modeli
    
    
    Markaziy xarita (Map)
    ┌─────┬─────┬─────┐
    │ ptr │ ptr │ ptr │
    └──┼──┴──┼──┴──┼──┘
       ↓     ↓     ↓
    ┌────┐ ┌────┐ ┌────┐
    │ 10 │ │ 30 │ │ 50 │
    │ 20 │ │ 40 │ │    │
    └────┘ └────┘ └────┘
    Blok1   Blok2   Blok3

Elementlar **bir nechta kichik bloklarda** saqlanadi. Bloklar o'z ichida uzluksiz, lekin bloklar bir-biridan alohida joylashgan. Markaziy xarita bloklarning manzillarini saqlaydi.

## 5.4. Cache-friendliness (Kesh samadorligi)

Zamonaviy protsessorlar xotiradan ma'lumot o'qiganda, faqat so'ralgan baytni emas, balki uning atrofidagi butun bir blokni (cache line — odatda 64 bayt) kesh xotirasiga yuklaydi. Shuning uchun **ketma-ket joylashgan** ma'lumotlar bilan ishlash **tarqoq** joylashgan ma'lumotlarga qaraganda ancha tezroq.

  * `**vector**` — eng yaxshi kesh samadorligi. Barcha elementlar ketma-ket joylashgan, shuning uchun protsessor keshi ularni bir yo'la yuklaydi.



  * `**deque**` — o'rtacha kesh samadorligi. Blok ichidagi elementlar ketma-ket, lekin bloklar o'rtasida sakrash bo'ladi.



  * `**list**` — eng yomon kesh samadorligi. Har bir element xotiraning boshqa joyida, shuning uchun har bir murojaat kesh xatosiga (cache miss) olib kelishi mumkin.



## 5.5. Element boshiga qo'shimcha xotira sarfi

**Konteyner**| **Element boshiga qo 'shimcha xotira**| **Izoh**  
---|---|---  
  
`vector`| 0 bayt (+ ortiqcha sig'im)| Faqat element o'zi saqlanadi  
  
`list`| 16 bayt (2 ta ko'rsatkich)| Har bir tugunga prev + next  
  
`deque`| ~0 bayt (+ xarita va blok sarfi)| Blok ichida qo'shimcha sarf kam  
  
`list` eng ko'p xotira sarflaydi — har bir element uchun 16 bayt qo'shimcha (64-bitli tizimda). Agar element o'zi 4 bayt (`int`) bo'lsa, `list` har bir element uchun **jami 20+ bayt** sarflaydi — ya'ni foydali ma'lumotdan 4 baravar ko'p!

* * *

# 6-bob. Ishlash tezligi farqlari — Amaliy taqqoslash

## 6.1. Umumiy Big-O murakkablik jadvali

**Operatsiya**| **vector**| **list**| **deque**  
---|---|---|---  
  
Tasodifiy murojaat `[i]`| **O(1)** ✅| **O(n)** ❌| **O(1)** ✅  
  
Oxirga qo'shish| **O(1)** • ✅| **O(1)** ✅| **O(1)** ✅  
  
Boshiga qo'shish| **O(n)** ❌| **O(1)** ✅| **O(1)** ✅  
  
O'rtaga qo'shish| **O(n)**| **O(1)** † ✅| **O(n)**  
  
O'rtadan o'chirish| **O(n)**| **O(1)** † ✅| **O(n)**  
  
Qidirish| **O(n)**| **O(n)**| **O(n)**  
  
Kesh samadorligi| **Eng yaxshi** ✅| **Eng yomon** ❌| **Yaxshi**  
  
 _\_ amortizatsiyalangan — reallocation paytida O(n)*

_† iterator allaqachon shu pozitsiyada turgan bo 'lsa_

## 6.2. Oxiriga element qo'shish tezligi

Uchala konteyner ham oxiriga element qo'shishni O(1) da bajaradi. Lekin amaliyotda `vector` biroz tezroq ishlaydi — chunki kesh samadorligi yuqori va elementlar ketma-ket joylashgan.

## 6.3. Boshiga element qo'shish tezligi

Bu operatsiyada `vector` aniq yutqazadi:

  * `**vector**` — barcha elementlarni bitta o'ringa surish kerak → O(n).



  * `**list**` — faqat bitta tugun yaratib, ko'rsatkichlarni o'zgartirish → O(1).



  * `**deque**` — blok boshida joy bo'lsa, shunchaki element yoziladi → O(1).



## 6.4. O'rtaga element qo'shish/o'chirish tezligi

  * `**list**` — bu operatsiyada eng tez. Faqat ko'rsatkichlarni qayta bog'lash → O(1). Lekin qo'shish joyigacha yetib borish O(n) vaqt oladi.



  * `**vector**` va `**deque**` — elementlarni surish kerak → O(n).



⚠️

Muhim nuance: `list` da o'rtaga qo'shish O(1) deyiladi, lekin bu — **agar iterator allaqachon shu pozitsiyada turgan bo 'lsa**. Kerakli pozitsiyaga yetib borish uchun O(n) vaqt ketadi. Shuning uchun umumiy holda `list` da o'rtaga qo'shish **O(n) qidirish + O(1) qo 'shish** = O(n) bo'ladi.

## 6.5. Elementga tasodifiy murojaat tezligi

  * `**vector**` — eng tez. Manzil = boshlanish + index × hajm → O(1).



  * `**deque**` — tez. Markaziy xarita orqali blok topiladi → O(1), lekin `vector` dan biroz sekinroq.



  * `**list**` — eng sekin. Boshidan ketma-ket yurish kerak → O(n).



## 6.6. Iteratsiya tezligi — Cache ta'siri

Barcha elementlarni ko'rib chiqish (iteratsiya) nazariy jihatdan har uchala konteynerda O(n). Lekin amaliyotda kesh samadorligi tufayli tezlik **sezilarli darajada** farq qiladi:

  * `**vector**` — eng tez iteratsiya. Elementlar ketma-ket joylashgan, protsessor keshi ularni samarali yuklaydi.



  * `**deque**` — `vector` dan biroz sekinroq. Bloklar orasida sakrash bo'ladi.



  * `**list**` — eng sekin iteratsiya. Har bir tugun xotiraning boshqa joyida, kesh xatolari ko'p.



Real testlarda `list` bo'ylab iteratsiya `vector` ga nisbatan **5-10 marta sekinroq** bo'lishi mumkin — faqat kesh samaradorligi tufayli.

* * *

# 7-bob. Umumiy metodlar va iteratorlar

## 7.1. Barcha konteynerlarga umumiy metodlar

Uchala konteyner ham STL standartiga muvofiq bir xil interfeysdagi metodlarga ega:
    
    
    // Umumiy metodlar
    v.size();       // Elementlar soni
    v.empty();      // Bo'sh yoki yo'qligini tekshirish
    v.clear();      // Barcha elementlarni o'chirish
    v.begin();      // Birinchi elementga iterator
    v.end();        // Oxirgi elementdan keyingi pozitsiyaga iterator
    v.rbegin();     // Teskari iterator (oxiridan boshlab)
    v.rend();       // Teskari iteratorning oxiri
    v.front();      // Birinchi element
    v.back();       // Oxirgi element
    v.swap(v2);     // Ikki konteynerni almashtirish

## 7.2. Iterator turlari
    
    
    vector<int> v = {10, 20, 30};
    
    // Oddiy iterator
    vector<int>::iterator it = v.begin();
    
    // Const iterator — elementni o'zgartirish taqiqlangan
    vector<int>::const_iterator cit = v.cbegin();
    
    // Reverse iterator — teskari tartibda yurish
    vector<int>::reverse_iterator rit = v.rbegin();
    
    // C++11 — auto bilan soddalashtirish
    auto it2 = v.begin();  // Kompilyator turni o'zi aniqlaydi

## 7.3. Range-based for loop

C++11 dan boshlab barcha konteynerlar bilan `range-based for` ishlatish mumkin:
    
    
    vector<int> v = {10, 20, 30};
    list<string> l = {"Ali", "Vali"};
    deque<double> d = {1.1, 2.2, 3.3};
    
    for (int x : v)            cout << x << " ";       // 10 20 30
    for (const string &s : l)  cout << s << " ";       // Ali Vali
    for (double x : d)         cout << x << " ";       // 1.1 2.2 3.3

## 7.4. STL algoritmlari bilan ishlash
    
    
    #include <algorithm>
    
    vector<int> v = {30, 10, 50, 20, 40};
    
    // sort — faqat vector va deque uchun ishlaydi
    sort(v.begin(), v.end());    // {10, 20, 30, 40, 50}
    
    // find — barcha konteynerlar uchun
    auto it = find(v.begin(), v.end(), 30);
    if (it != v.end()) cout << "Topildi: " << *it << endl;
    
    // count — elementni sanash
    int soni = count(v.begin(), v.end(), 10);  // 1
    
    // list uchun o'z sort metodi
    list<int> l = {30, 10, 20};
    l.sort();  // {10, 20, 30} — list ning ichki metodi

## 7.5. Nima uchun `list` da `std::sort()` ishlamaydi?

`std::sort()` algoritmi **Random Access Iterator** talab qiladi — ya'ni iterator istalgan pozitsiyaga O(1) da sakray olishi kerak (`it + 5`, `it - 3` kabi). `vector` va `deque` iteratorlari buni qo'llab-quvvatlaydi.

`list` iteratorlari esa faqat **Bidirectional Iterator** — faqat `++it` (oldinga) va `--it` (orqaga) amallari ishlaydi. Shu sababli `list` o'zining ichki `sort()` metodiga ega — u **merge sort** algoritmini ishlatadi va bog'langan ro'yxat tuzilmasiga optimallashtirilgan.

* * *

# 8-bob. Qaysi konteyner qachon ishlatiladi?

## 8.1. Qaror qabul qilish algoritmi

Quyidagi savollarga javob berib, to'g'ri konteynerni tanlash mumkin:

  1. **Elementlarga indeks orqali tez murojaat kerakmi?**

     * Ha → `vector` yoki `deque`

     * Yo'q → keyingi savolga o'ting




  2. **Elementlar ro 'yxatning o'rtasiga tez-tez qo'shiladimi yoki o'chiriladimi?**

     * Ha → `list`

     * Yo'q → keyingi savolga o'ting




  3. **Ro 'yxatning boshiga tez-tez element qo'shiladimi?**

     * Ha → `deque`

     * Yo'q → `vector`




## 8.2. `vector` tanlash kerak bo'lgan holatlar

`vector` — **standart tanlov**. Agar qaysi konteynerni ishlatishni bilmasangiz, `vector` dan boshlang. U quyidagi holatlarda eng yaxshi ishlaydi:

  * Ma'lumotlar ko'pincha oxirga qo'shiladi va kamdan-kam o'chiriladi.



  * Elementlarga indeks orqali tez-tez murojaat qilinadi.



  * Ma'lumotlar ustida saralash, qidirish kabi algoritmlar ishlatiladi.



  * Xotira tejamkorligi muhim.



**Real misol:** Talabalar baholar jadvali, harid ro'yxati, sensor ma'lumotlari.

## 8.3. `list` tanlash kerak bo'lgan holatlar

`list` quyidagi holatlarda `vector` dan ustun turadi:

  * Elementlar ro'yxatning **o 'rtasiga tez-tez** qo'shiladi yoki o'chiriladi.



  * Elementlarni bir ro'yxatdan boshqasiga **ko 'chirish** (`splice`) kerak.



  * **Iterator barqarorligi** muhim — ya'ni element qo'shilganda/o'chirilganda boshqa iteratorlar buzilmasligi kerak.



**Real misol:** Musiqa playlisti (qo'shiqlarni o'rtaga qo'yish/olib tashlash), matn muharriri (satrlarni qo'shish/o'chirish).

## 8.4. `deque` tanlash kerak bo'lgan holatlar

`deque` quyidagi holatlarda eng mos tanlov:

  * Elementlar **ikkala uchdan** — ham boshidan, ham oxiridan — tez-tez qo'shiladi/o'chiriladi.



  * `vector` kabi tasodifiy murojaat kerak, lekin boshiga ham tez qo'shish kerak.



**Real misol:** Brauzer tab'lari (birinchi va oxirgi tabni tez yopish), Undo/Redo tarixchasi, sliding window algoritmlari.

## 8.5. Xulosa: real loyihalardagi tanlov

**Loyiha**| **Eng mos konteyner**| **Sababi**  
---|---|---  
  
Talabalar jadvali| `vector`| Indeks murojaat, saralash, kamdan-kam o'zgartirish  
  
Musiqa playlisti| `list`| O'rtaga tez qo'shish/o'chirish, splice  
  
Brauzer tab'lari| `deque`| Ikkala uchdan tez ochish/yopish  
  
Sensor ma'lumotlari| `vector`| Oxirga qo'shish, kesh samadorligi  
  
Matn muharriri satrlari| `list`| O'rtaga tez qo'shish, iterator barqarorligi  
  
Undo/Redo tarixchasi| `deque`| Ikkala uchdan boshqarish  
  
* * *

# 9-bob. Amaliy loyiha — Talabalar ro'yxatini boshqarish

Keling, uchala konteynerni bitta vazifada solishtiramiz. Har birining afzalliklari va kamchiliklarini amalda ko'ramiz:
    
    
    #include <iostream>
    #include <vector>
    #include <list>
    #include <deque>
    #include <string>
    #include <algorithm>
    #include <chrono>
    using namespace std;
    using namespace std::chrono;
    
    struct Talaba {
        string ism;
        double gpa;
    };
    
    // Chiqarish funksiyasi (shablon — har uchala konteyner uchun ishlaydi)
    template <typename Container>
    void chiqar(const Container &c, const string &nomi) {
        cout << "\n=== " << nomi << " (" << c.size() << " ta) ===" << endl;
        for (const Talaba &t : c) {
            cout << "  " << t.ism << " — GPA: " << t.gpa << endl;
        }
    }
    
    int main() {
        // ============ VECTOR ============
        vector<Talaba> vTalabalar;
        vTalabalar.push_back({"Ali", 3.8});
        vTalabalar.push_back({"Vali", 3.5});
        vTalabalar.push_back({"Sami", 4.0});
        vTalabalar.push_back({"Nodira", 3.9});
    
        // Saralash (vector da oson!)
        sort(vTalabalar.begin(), vTalabalar.end(),
             [](const Talaba &a, const Talaba &b) {
                 return a.gpa > b.gpa;  // GPA bo'yicha kamayish tartibida
             });
    
        chiqar(vTalabalar, "VECTOR — GPA bo'yicha saralangan");
    
        // Indeks orqali murojaat
        cout << "\nBirinchi: " << vTalabalar[0].ism << endl;
        cout << "Uchinchi: " << vTalabalar[2].ism << endl;
    
        // ============ LIST ============
        list<Talaba> lTalabalar;
        lTalabalar.push_back({"Ali", 3.8});
        lTalabalar.push_back({"Vali", 3.5});
        lTalabalar.push_back({"Sami", 4.0});
    
        // O'rtaga qo'shish (list da tez!)
        auto it = lTalabalar.begin();
        advance(it, 1);  // 2-pozitsiyaga
        lTalabalar.insert(it, {"Nodira", 3.9});  // O(1)
    
        // Saralash (list ning o'z metodi)
        lTalabalar.sort([](const Talaba &a, const Talaba &b) {
            return a.ism < b.ism;  // Ism bo'yicha alifbo tartibida
        });
    
        chiqar(lTalabalar, "LIST — Ism bo'yicha saralangan");
    
        // ============ DEQUE ============
        deque<Talaba> dTalabalar;
        dTalabalar.push_back({"Ali", 3.8});
        dTalabalar.push_back({"Vali", 3.5});
        dTalabalar.push_front({"Sardor", 3.7});   // Boshiga — tez!
        dTalabalar.push_back({"Sami", 4.0});
        dTalabalar.push_front({"Nodira", 3.9});   // Boshiga — tez!
    
        chiqar(dTalabalar, "DEQUE — Qo'shilish tartibi");
    
        // Indeks orqali murojaat
        cout << "\nBirinchi: " << dTalabalar[0].ism << endl;
        cout << "Oxirgi: " << dTalabalar.back().ism << endl;
    
        return 0;
    }

**Natija:**
    
    
    === VECTOR — GPA bo'yicha saralangan (4 ta) ===
      Sami — GPA: 4
      Nodira — GPA: 3.9
      Ali — GPA: 3.8
      Vali — GPA: 3.5
    
    Birinchi: Sami
    Uchinchi: Ali
    
    === LIST — Ism bo'yicha saralangan (4 ta) ===
      Ali — GPA: 3.8
      Nodira — GPA: 3.9
      Sami — GPA: 4
      Vali — GPA: 3.5
    
    === DEQUE — Qo'shilish tartibi (5 ta) ===
      Nodira — GPA: 3.9
      Sardor — GPA: 3.7
      Ali — GPA: 3.8
      Vali — GPA: 3.5
      Sami — GPA: 4
    
    Birinchi: Nodira
    Oxirgi: Sami

* * *

# 10-bob. Xulosa va tavsiyalar

## 10.1. Uchta konteyner — umumiy qiyosiy jadval

**Xususiyat**| `**vector**`| `**list**`| `**deque**`  
---|---|---|---  
  
**Ichki tuzilishi**|  Dinamik massiv| Ikki tomonlama bog'langan ro'yxat| Blokli massiv  
  
**Xotira joylashuvi**|  Uzluksiz| Tarqoq| Bloklar ichida uzluksiz  
  
**Tasodifiy murojaat**|  ✅ O(1)| ❌ O(n)| ✅ O(1)  
  
**Oxirga qo 'shish**| ✅ O(1)*| ✅ O(1)| ✅ O(1)  
  
**Boshiga qo 'shish**| ❌ O(n)| ✅ O(1)| ✅ O(1)  
  
**O 'rtaga qo'shish**| ❌ O(n)| ✅ O(1)†| ❌ O(n)  
  
**Kesh samadorligi**|  Eng yaxshi| Eng yomon| Yaxshi  
  
**Xotira sarfi**|  Kam| Yuqori (+16 bayt/element)| O'rtacha  
  
**Qachon tanlash**|  90% hollarda standart tanlov| O'rtaga tez-tez qo'shish/o'chirish| Ikkala uchdan tez qo'shish  
  
## 10.2. Eng ko'p yo'l qo'yiladigan xatolar

  1. `**list**`**da**`**operator[]**`**ishlatishga urinish** — `list` da tasodifiy murojaat yo'q. `at()` yoki `[]` ishlamaydi. Faqat iterator bilan yurish mumkin.



  2. `**vector**`**da boshiga tez-tez element qo 'shish** — bu O(n) operatsiya. Agar boshiga tez-tez qo'shish kerak bo'lsa, `deque` yoki `list` ishlating.



  3. **Iterator invalidation ni e 'tiborsiz qoldirish** — `vector` da element qo'shilgandan keyin eski iteratorlarni ishlatish **undefined behavior** ga olib keladi.



  4. `**list**`**ni har doim**`**vector**`**dan tez deb o 'ylash** — nazariy Big-O tahlili `list` ni afzal ko'rsatsa ham, amaliyotda kesh samadorligi tufayli `vector` ko'p hollarda tezroq ishlaydi.



  5. `**reserve()**`**ni unutish** — agar oldindan qancha element bo'lishini bilsangiz, `vector` da `reserve()` ishlatish dasturni sezilarli darajada tezlashtiradi.



## 10.3. Mustaqil mashqlar

**1-mashq (oson):** `vector<int>` yarating, 10 ta son qo'shing, saralang va teskari tartibda chiqaring.

**2-mashq (o 'rta):** `list<string>` yordamida oddiy "matn muharriri" yarating. Funksiyalar: satr qo'shish (boshiga, oxiriga, o'rtaga), satr o'chirish, barcha satrlarni chiqarish.

**3-mashq (murakkab):** `deque<int>` yordamida **Sliding Window Maximum** masalasini yeching: berilgan massiv va k o'lchamdagi oyna uchun har bir oyna pozitsiyasidagi maksimal qiymatni toping.

**4-mashq (qo 'shimcha):** Uchala konteynerga 100 000 ta element qo'shib, boshiga qo'shish, oxiriga qo'shish va iteratsiya tezligini o'lchang. Natijalarni jadvalda solishtiring.


\newpage

![](https://www.notion.so/icons/hexagon-dashed_green.svg)

# Assotsiativ konteynerlar: std::map, std::set, std::pair. Qidiruv va saralash algoritmlari.

C++ standart kutubxonasida **assotsiativ konteynerlar** — bu ma'lumotlarni **kalit (key)** asosida tartiblab saqlaydigan va juda tez qidirish imkonini beradigan ma'lumotlar tuzilmalaridir. Ketma-ket konteynerlardan (`vector`, `list`) farqli o'laroq, assotsiativ konteynerlarda elementlar qo'shilish tartibida emas, balki **kalit bo 'yicha avtomatik tartiblangan** holda saqlanadi. Ushbu qo'llanmada biz `std::pair`, `std::set`, `std::map` konteynerlarini hamda `std::sort`, `std::find` kabi qidiruv va saralash algoritmlarini batafsil ko'rib chiqamiz.

* * *

# 1-bob. Assotsiativ konteynerlarga kirish

## 1.1. Ketma-ket va assotsiativ konteynerlar farqi

Avvalgi qo'llanmada biz ketma-ket konteynerlar (`vector`, `list`, `deque`) bilan tanishdik. Ularda elementlar **dasturchi qo 'shgan tartibda** saqlanadi. Agar siz avval 30, keyin 10, keyin 20 qo'shsangiz, ular xuddi shu tartibda turadi: `{30, 10, 20}`.

Assotsiativ konteynerlarda esa holatlar butunlay boshqacha. Elementlar **kalit qiymati bo 'yicha avtomatik tartiblanadi**. Xuddi shu sonlarni `set` ga qo'shsangiz, ular `{10, 20, 30}` tartibda saqlanadi — qo'shish ketma-ketligidan qat'i nazar.

Buni hayotiy misolga o'xshatish mumkin: ketma-ket konteyner — bu siz kitoblarni javonga qo'ygan tartibda saqlaydigan javon. Assotsiativ konteyner esa — kutubxona katalogi: kitoblar muallif ismi yoki mavzu bo'yicha avtomatik tartiblanadi va kerakli kitobni topish juda tez.

## 1.2. Assotsiativ konteynerlar tasnifi

C++ da assotsiativ konteynerlar ikki guruhga bo'linadi:

**Tartiblangan (Ordered) konteynerlar** — ichki tuzilishi **Red-Black Tree** (o'z-o'zini muvozanatlashtiruvchi ikkilik daraxt):

  * `std::set` — takrorlanmas elementlar to'plami



  * `std::map` — kalit-qiymat juftliklari lug'ati



  * `std::multiset` — takroriy elementlarga ruxsat beruvchi to'plam



  * `std::multimap` — bir kalit — ko'p qiymat



**Tartiblanmagan (Unordered) konteynerlar** — ichki tuzilishi **Hash Table** (xesh-jadval):

  * `std::unordered_set`, `std::unordered_map`



  * `std::unordered_multiset`, `std::unordered_multimap`



## 1.3. Ichki tuzilishi: Red-Black Tree

Tartiblangan assotsiativ konteynerlar (`set`, `map`) ichki tuzilishi sifatida **Red-Black Tree** (Qizil-Qora daraxt) ma'lumotlar tuzilmasidan foydalanadi. Bu — o'z-o'zini muvozanatlashtiruvchi ikkilik qidiruv daraxtidir.

Bu daraxtning eng muhim xususiyati shundaki, u doim **muvozanatlangan** holatda qoladi — ya'ni eng uzun shox eng qisqa shoxdan ikki baravardan ko'p farq qilmaydi. Shu sababli barcha asosiy operatsiyalar (qo'shish, o'chirish, qidirish) **O(log n)** vaqt murakkabligiga ega bo'ladi.

Boshlovchi dasturchi sifatida Red-Black Tree ning ichki ishlashini tushunish shart emas. Muhimi — uning **natijasini** bilish: barcha operatsiyalar O(log n) va elementlar har doim tartiblangan holda saqlanadi.

## 1.4. Qachon qaysi konteyner ishlatiladi?

Umumiy ko'rsatma:

  * **Takrorlanmas elementlar to 'plami kerak bo'lsa** → `set`



  * **Kalit bo 'yicha qiymat saqlash kerak bo'lsa** → `map`



  * **Tartib muhim emas, faqat tezlik kerak bo 'lsa** → `unordered_set` yoki `unordered_map`



  * **Bir kalitga bir nechta qiymat bog 'lash kerak bo'lsa** → `multimap`



* * *

# 2-bob. `std::pair` — Juftlik tuzilmasi

## 2.1. `pair` nima?

`std::pair` — bu ikki xil turdagi qiymatni bitta ob'yektda saqlash uchun mo'ljallangan oddiy shablon tuzilmadir. U `<utility>` header faylida joylashgan (lekin `<map>` yoki `<algorithm>` qo'shilsa ham avtomatik keladi).

`pair` o'z-o'zicha konteyner emas, lekin u assotsiativ konteynerlarning **asosiy qurilish bloki** hisoblanadi — `map` ning har bir elementi aslida `pair<const Key, Value>` dir.
    
    
    #include <utility>
    using namespace std;
    
    pair<string, int> talaba;         // (string, int) juftligi
    pair<int, double> koordinata;     // (int, double) juftligi

## 2.2. `pair` yaratish usullari
    
    
    // 1. To'g'ridan-to'g'ri
    pair<string, int> p1("Ali", 20);
    
    // 2. make_pair() funksiyasi bilan
    auto p2 = make_pair("Vali", 22);
    
    // 3. Ro'yxat bilan initsializatsiya (C++11)
    pair<string, int> p3 = {"Sami", 19};
    
    // 4. CTAD — Class Template Argument Deduction (C++17)
    pair p4("Nodira", 21);  // Turlar avtomatik aniqlanadi

Amaliyotda `make_pair()` yoki ro'yxat bilan initsializatsiya eng ko'p ishlatiladi.

## 2.3. `first` va `second` a'zolariga murojaat

`pair` ning ikki a'zosi bor: `first` (birinchi qiymat) va `second` (ikkinchi qiymat):
    
    
    pair<string, int> talaba("Ali", 20);
    
    cout << talaba.first << endl;    // Ali
    cout << talaba.second << endl;   // 20
    
    // Qiymatlarni o'zgartirish mumkin
    talaba.second = 21;
    cout << talaba.first << " yoshi: " << talaba.second << endl;  // Ali yoshi: 21

## 2.4. `pair` ni taqqoslash

`pair` ob'yektlari **leksikografik tartibda** taqqoslanadi — avval `first` solishtriladi, agar teng bo'lsa, `second` solishtriladi:
    
    
    pair<int, int> a(1, 5);
    pair<int, int> b(1, 3);
    pair<int, int> c(2, 1);
    
    // a vs b: first teng (1 == 1), second bo'yicha: 5 > 3, demak a > b
    // a vs c: first bo'yicha: 1 < 2, demak a < c
    
    cout << (a > b) << endl;   // 1 (true)
    cout << (a < c) << endl;   // 1 (true)

Bu xususiyat `pair` larni `set` yoki `vector` ichida saralashda juda foydali.

## 2.5. `pair` va `map` bog'liqligi

`map` konteynerining har bir elementi aslida `pair<const Key, Value>` sifatida saqlanadi. Shuning uchun `map` dan elementni olib, `first` (kalit) va `second` (qiymat) orqali murojaat qilinadi. Bu haqda 4-bobda batafsil to'xtalamiz.

## 2.6. Strukturali bog'lash (Structured Bindings, C++17)

C++17 dan boshlab `pair` qiymatlarini alohida o'zgaruvchilarga qulay tarzda "yoyib" olish mumkin:
    
    
    pair<string, int> talaba("Ali", 20);
    
    // C++17: Structured Bindings
    auto [ism, yosh] = talaba;
    cout << ism << " — " << yosh << endl;  // Ali — 20

Bu sintaksis ayniqsa `map` bo'ylab iteratsiya qilishda juda qulay bo'ladi.

## 2.7. Amaliy misol
    
    
    #include <iostream>
    #include <vector>
    #include <algorithm>
    using namespace std;
    
    int main() {
        vector<pair<string, int>> talabalar = {
            {"Ali", 85},
            {"Vali", 92},
            {"Sami", 78},
            {"Nodira", 96}
        };
    
        // Baho bo'yicha saralash (second bo'yicha)
        sort(talabalar.begin(), talabalar.end(),
             [](const pair<string,int> &a, const pair<string,int> &b) {
                 return a.second > b.second;  // Kamayish tartibida
             });
    
        cout << "Reyting:" << endl;
        int tartib = 1;
        for (const auto &[ism, baho] : talabalar) {
            cout << tartib++ << ". " << ism << " — " << baho << endl;
        }
    
        return 0;
    }

**Natija:**
    
    
    Reyting:
    1. Nodira — 96
    2. Vali — 92
    3. Ali — 85
    4. Sami — 78

* * *

# 3-bob. `std::set` — Takrorlanmas elementlar to'plami

## 3.1. `set` nima?

`std::set` — bu elementlarni **tartiblangan va takrorlanmas** holda saqlaydigan assotsiativ konteynerdir. Uning ikki asosiy xususiyati bor:

  1. **Avtomatik tartiblash:** Elementlar qo'shilgan zahoti o'z joyiga joylashadi (standart holatda o'sish tartibida).



  2. **Takrorlanmaslik:** Bir xil element ikki marta qo'shilmaydi. Agar mavjud element qayta qo'shilsa, u shunchaki e'tiborga olinmaydi.



Ishlatish uchun `<set>` header faylini qo'shish kerak:
    
    
    #include <set>
    using namespace std;
    
    set<int> sonlar;                         // Bo'sh set
    set<string> mevalar = {"olma", "banan", "olma", "anor"};  
    // Natija: {"anor", "banan", "olma"} — tartiblangan, takrorlarsiz

## 3.2. Ichki tuzilishi: Red-Black Tree

`set` ichki tuzilishi Red-Black Tree bo'lgani uchun, elementlar har doim tartiblangan holda saqlanadi. Yangi element qo'shilganda, daraxt o'zini qayta muvozanatlaydi. Bu barcha asosiy operatsiyalarning O(log n) bo'lishini kafolatlaydi.

## 3.3. Elementlarni qo'shish
    
    
    set<int> s;
    
    // insert() — element qo'shish
    s.insert(30);  // {30}
    s.insert(10);  // {10, 30} — avtomatik tartiblangan!
    s.insert(20);  // {10, 20, 30}
    s.insert(10);  // {10, 20, 30} — takroriy element e'tiborga olinmadi
    
    // insert() natijasi — pair<iterator, bool>
    auto natija = s.insert(25);
    if (natija.second) {
        cout << *natija.first << " qo'shildi" << endl;  // 25 qo'shildi
    } else {
        cout << "Element allaqachon mavjud" << endl;
    }
    
    // emplace() — joyida yaratish (C++11)
    s.emplace(15);  // {10, 15, 20, 25, 30}

`insert()` metodi `pair<iterator, bool>` qaytaradi: `bool` qiymati element muvaffaqiyatli qo'shilganmi yoki takroriy ekanligini bildiradi. Bu juda foydali xususiyat.

## 3.4. Elementlarni o'chirish
    
    
    set<int> s = {10, 20, 30, 40, 50};
    
    // Qiymat bo'yicha o'chirish
    s.erase(30);  // {10, 20, 40, 50} — 30 o'chirildi
    
    // Iterator bo'yicha o'chirish
    auto it = s.find(20);
    if (it != s.end()) {
        s.erase(it);  // {10, 40, 50}
    }
    
    // Diapazon bo'yicha o'chirish
    s.erase(s.begin(), s.find(50));  // {50}

## 3.5. Elementni qidirish

`set` da qidirish — uning eng kuchli tomoni. Barcha qidiruv operatsiyalari **O(log n)** vaqtda bajariladi:
    
    
    set<int> s = {10, 20, 30, 40, 50};
    
    // find() — element topilsa iterator, topilmasa end() qaytaradi
    auto it = s.find(30);
    if (it != s.end()) {
        cout << "Topildi: " << *it << endl;  // Topildi: 30
    }
    
    // count() — element mavjudligini tekshirish (0 yoki 1)
    if (s.count(25) == 0) {
        cout << "25 topilmadi" << endl;  // 25 topilmadi
    }
    
    // contains() — C++20 da qo'shilgan, eng qulay usul
    // if (s.contains(30)) { cout << "Bor!"; }

## 3.6. Chegaraviy qidirish

`set` da ma'lum bir qiymatdan katta yoki kichik elementlarni topish uchun maxsus metodlar mavjud:
    
    
    set<int> s = {10, 20, 30, 40, 50};
    
    // lower_bound() — berilgan qiymatdan katta yoki TENG bo'lgan birinchi element
    auto lb = s.lower_bound(25);  // 30 ga ishora qiladi
    cout << *lb << endl;          // 30
    
    // upper_bound() — berilgan qiymatdan QATIY KATTA bo'lgan birinchi element
    auto ub = s.upper_bound(30);  // 40 ga ishora qiladi
    cout << *ub << endl;          // 40
    
    // Diapazon: [20, 40) orasidagi elementlar
    for (auto it = s.lower_bound(20); it != s.upper_bound(40); ++it) {
        cout << *it << " ";  // 20 30 40
    }

Bu metodlar ayniqsa **diapazon bo 'yicha qidirish** kerak bo'lganda juda foydali.

## 3.7. Elementlarga murojaat

`set` da elementlarga **faqat iterator** orqali murojaat qilish mumkin. `operator[]` yoki `at()` yo'q. Bundan tashqari, `set` elementlarini **o 'zgartirish mumkin emas** — chunki elementning qiymati uning kaliti ham hisoblanadi. Qiymat o'zgartirilsa, tartib buziladi.
    
    
    set<int> s = {10, 20, 30};
    
    // To'g'ri: iterator bilan o'qish
    for (auto it = s.begin(); it != s.end(); ++it) {
        cout << *it << " ";  // 10 20 30
    }
    
    // NOTO'G'RI: elementni o'zgartirish
    // *it = 100;  // Kompilyatsiya xatosi!

Elementni "o'zgartirish" uchun eski qiymatni o'chirib, yangisini qo'shish kerak.

## 3.8. `std::multiset`

`multiset` — bu `set` ning takroriy elementlarga ruxsat beradigan versiyasi:
    
    
    #include <set>
    
    multiset<int> ms = {30, 10, 20, 10, 30, 10};
    // Natija: {10, 10, 10, 20, 30, 30} — tartiblangan, takrorlar saqlangan
    
    cout << ms.count(10) << endl;  // 3 (10 uch marta bor)

## 3.9. Ishlash tezligi (Big-O)

**Operatsiya**| **Murakkablik**| **Izoh**  
---|---|---  
  
Qo'shish (`insert`)| **O(log n)**|  Daraxtga joylash + muvozanatlash  
  
O'chirish (`erase`)| **O(log n)**|  Topish + o'chirish + muvozanatlash  
  
Qidirish (`find`)| **O(log n)**|  Ikkilik qidiruv daraxti bo'ylab  
  
`lower_bound` / `upper_bound`| **O(log n)**|  Chegaraviy qidirish  
  
Iteratsiya| **O(n)**|  Barcha elementlarni ko'rib chiqish  
  
## 3.10. Maxsus taqqoslash funksiyasi (Custom Comparator)

Standart holatda `set` elementlarni **o 'sish tartibida** saqlaydi. Buni o'zgartirish uchun maxsus taqqoslash funksiyasi berish mumkin:
    
    
    // Kamayish tartibida
    set<int, greater<int>> kamayuvchi = {30, 10, 50, 20};
    // Natija: {50, 30, 20, 10}
    
    // Lambda bilan (struct kerak)
    struct IsmBoʻyicha {
        bool operator()(const string &a, const string &b) const {
            return a.length() < b.length();  // Uzunlik bo'yicha
        }
    };
    
    set<string, IsmBoʻyicha> ismlar = {"Ali", "Sardorbek", "Vali", "No"};
    // Natija: {"No", "Ali", "Vali", "Sardorbek"}

## 3.11. Amaliy kod misoli
    
    
    #include <iostream>
    #include <set>
    #include <string>
    using namespace std;
    
    int main() {
        set<string> kurslar;
    
        // Kurslarni qo'shish
        kurslar.insert("Matematika");
        kurslar.insert("Fizika");
        kurslar.insert("Dasturlash");
        kurslar.insert("Matematika");  // Takroriy — e'tiborga olinmaydi
        kurslar.insert("Kimyo");
    
        // Chiqarish — avtomatik tartiblangan!
        cout << "Noyob kurslar (" << kurslar.size() << " ta):" << endl;
        for (const string &kurs : kurslar) {
            cout << "  - " << kurs << endl;
        }
    
        // Qidirish
        string qidirilgan = "Fizika";
        if (kurslar.count(qidirilgan)) {
            cout << "\n" << qidirilgan << " mavjud!" << endl;
        }
    
        // O'chirish
        kurslar.erase("Kimyo");
        cout << "\nKimyo o'chirilgandan keyin: " << kurslar.size() << " ta kurs" << endl;
    
        return 0;
    }

**Natija:**
    
    
    Noyob kurslar (4 ta):
      - Dasturlash
      - Fizika
      - Kimyo
      - Matematika
    
    Fizika mavjud!
    
    Kimyo o'chirilgandan keyin: 3 ta kurs

* * *

# 4-bob. `std::map` — Kalit-qiymat juftliklari lug'ati

## 4.1. `map` nima?

`std::map` — bu ma'lumotlarni **kalit-qiymat juftliklari** sifatida saqlaydigan assotsiativ konteynerdir. U real hayotdagi lug'atga o'xshaydi: har bir so'z (kalit) o'ziga tegishli ta'rif (qiymat) bilan bog'langan.

`map` ning asosiy xususiyatlari:

  1. **Kalit bo 'yicha tartiblangan:** Elementlar kalit bo'yicha avtomatik o'sish tartibida saqlanadi.



  2. **Kalit takrorlanmas:** Har bir kalit faqat bir marta bo'lishi mumkin.



  3. **Tez qidirish:** Kalit bo'yicha O(log n) da qidirish.


    
    
    #include <map>
    using namespace std;
    
    map<string, int> yoshlar;  // kalit: string, qiymat: int
    map<int, string> kodlar = {{404, "Topilmadi"}, {200, "OK"}, {500, "Server xatosi"}};

## 4.2. Ichki tuzilishi

`map` ham `set` kabi **Red-Black Tree** asosida qurilgan. Lekin `set` da faqat qiymat (u ham kalit) saqlanadi, `map` da esa har bir tugun **kalit-qiymat juftligini** (`pair<const Key, Value>`) saqlaydi. Daraxt **kalit** bo'yicha tartiblangan.

## 4.3. Element qo'shish

`map` ga element qo'shishning bir nechta usuli bor:
    
    
    map<string, int> yoshlar;
    
    // 1. insert() — pair yordamida
    yoshlar.insert(pair<string,int>("Ali", 20));
    yoshlar.insert(make_pair("Vali", 22));
    yoshlar.insert({"Sami", 19});  // C++11 initializer list
    
    // 2. operator[] — eng qulay usul
    yoshlar["Nodira"] = 21;
    yoshlar["Sardor"] = 23;
    
    // 3. emplace() — joyida yaratish (C++11)
    yoshlar.emplace("Aziza", 20);
    
    // 4. insert_or_assign() — mavjud bo'lsa yangilaydi (C++17)
    yoshlar.insert_or_assign("Ali", 25);  // Ali ning yoshi 25 ga o'zgardi

## 4.4. `operator[]` va `at()` farqi

Bu ikki murojaat usuli o'rtasida juda muhim farq bor:
    
    
    map<string, int> yoshlar = {{"Ali", 20}, {"Vali", 22}};
    
    // operator[] — kalit mavjud bo'lmasa YANGI ELEMENT YARATADI!
    cout << yoshlar["Ali"] << endl;     // 20 — mavjud element
    cout << yoshlar["Sami"] << endl;    // 0 — DIQQAT: "Sami" yangi element yaratildi!
    cout << yoshlar.size() << endl;     // 3 (2 emas!)
    
    // at() — kalit mavjud bo'lmasa OUT_OF_RANGE xatosi otadi
    try {
        cout << yoshlar.at("Vali") << endl;    // 22 — to'g'ri
        cout << yoshlar.at("Nodira") << endl;  // XATO! out_of_range
    }
    catch (const out_of_range &e) {
        cout << "Topilmadi!" << endl;
    }

⚠️

Muhim: `operator[]` kalit mavjud bo'lmasa **yangi element yaratadi** va unga default qiymat beradi (int uchun 0, string uchun ""). Bu ko'p boshlovchilarni chalkashtiradigan xususiyatdir. Agar faqat tekshirish kerak bo'lsa, `find()` yoki `count()` ishlating.

## 4.5. Element o'chirish
    
    
    map<string, int> yoshlar = {{"Ali", 20}, {"Vali", 22}, {"Sami", 19}};
    
    // Kalit bo'yicha o'chirish
    yoshlar.erase("Vali");  // Vali o'chirildi
    
    // Iterator bo'yicha o'chirish
    auto it = yoshlar.find("Ali");
    if (it != yoshlar.end()) {
        yoshlar.erase(it);  // Ali o'chirildi
    }
    
    // Barcha elementlarni o'chirish
    yoshlar.clear();

## 4.6. Element qidirish
    
    
    map<string, int> yoshlar = {{"Ali", 20}, {"Vali", 22}, {"Sami", 19}};
    
    // find() — kalit bo'yicha qidirish, O(log n)
    auto it = yoshlar.find("Vali");
    if (it != yoshlar.end()) {
        cout << it->first << ": " << it->second << endl;  // Vali: 22
    }
    
    // count() — kalit mavjudligini tekshirish (0 yoki 1)
    if (yoshlar.count("Ali") > 0) {
        cout << "Ali topildi!" << endl;
    }

## 4.7. Chegaraviy qidirish

`set` kabi `map` da ham `lower_bound()` va `upper_bound()` metodlari mavjud:
    
    
    map<int, string> talabalar = {
        {101, "Ali"}, {105, "Vali"}, {110, "Sami"}, {115, "Nodira"}
    };
    
    // 105 dan katta yoki teng bo'lgan birinchi element
    auto lb = talabalar.lower_bound(105);
    cout << lb->first << ": " << lb->second << endl;  // 105: Vali
    
    // 110 dan qat'iy katta bo'lgan birinchi element
    auto ub = talabalar.upper_bound(110);
    cout << ub->first << ": " << ub->second << endl;  // 115: Nodira

## 4.8. Iteratsiya: Structured Bindings bilan

`map` bo'ylab iteratsiya qilishning eng qulay usuli C++17 dagi Structured Bindings:
    
    
    map<string, int> yoshlar = {{"Ali", 20}, {"Vali", 22}, {"Sami", 19}};
    
    // C++17: Structured Bindings — eng qulay
    for (const auto &[ism, yosh] : yoshlar) {
        cout << ism << " — " << yosh << " yosh" << endl;
    }
    
    // C++11: auto bilan
    for (const auto &juftlik : yoshlar) {
        cout << juftlik.first << " — " << juftlik.second << endl;
    }
    
    // Klassik usul
    for (map<string,int>::iterator it = yoshlar.begin(); it != yoshlar.end(); ++it) {
        cout << it->first << " — " << it->second << endl;
    }

**Natija (barchasi bir xil):**
    
    
    Ali — 20 yosh
    Sami — 19 yosh
    Vali — 22 yosh

E'tibor bering: `map` elementlarni **kalit bo 'yicha tartiblangan** holda chiqardi (Ali, Sami, Vali — alifbo tartibida).

## 4.9. `std::multimap`

`multimap` — bitta kalitga **bir nechta qiymat** bog'lash imkonini beradi:
    
    
    #include <map>
    
    multimap<string, string> fanlar;
    fanlar.insert({"Ali", "Matematika"});
    fanlar.insert({"Ali", "Fizika"});      // Bir xil kalit — ruxsat etilgan!
    fanlar.insert({"Ali", "Dasturlash"});
    fanlar.insert({"Vali", "Kimyo"});
    
    // Ali ning barcha fanlari
    auto diapazon = fanlar.equal_range("Ali");
    for (auto it = diapazon.first; it != diapazon.second; ++it) {
        cout << it->first << ": " << it->second << endl;
    }

💡

Muhim: `multimap` da `operator[]` yo'q, chunki bitta kalitga bir nechta qiymat to'g'ri kelishi mumkin — qaysi birini qaytarish kerakligi noaniq.

## 4.10. Ishlash tezligi (Big-O)

**Operatsiya**| **Murakkablik**| **Izoh**  
---|---|---  
  
Qo'shish (`insert`, `[]`)| **O(log n)**|  Daraxtga joylash  
  
O'chirish (`erase`)| **O(log n)**|  Topish + o'chirish  
  
Qidirish (`find`, `at`)| **O(log n)**|  Kalit bo'yicha  
  
`operator[]`| **O(log n)**|  Mavjud bo'lmasa yangi yaratadi!  
  
Iteratsiya| **O(n)**|  Barcha juftliklarni ko'rish  
  
## 4.11. Amaliy kod misoli
    
    
    #include <iostream>
    #include <map>
    #include <string>
    using namespace std;
    
    int main() {
        map<string, string> telefonlar;
    
        // Kontaktlar qo'shish
        telefonlar["Ali"] = "+998901234567";
        telefonlar["Vali"] = "+998907654321";
        telefonlar["Sami"] = "+998901112233";
        telefonlar["Nodira"] = "+998909998877";
    
        // Barcha kontaktlar (kalit bo'yicha tartiblangan)
        cout << "Telefon daftarchasi:" << endl;
        for (const auto &[ism, raqam] : telefonlar) {
            cout << "  " << ism << ": " << raqam << endl;
        }
    
        // Qidirish
        string qidiruv = "Vali";
        auto it = telefonlar.find(qidiruv);
        if (it != telefonlar.end()) {
            cout << "\n" << qidiruv << " ning raqami: " << it->second << endl;
        } else {
            cout << "\n" << qidiruv << " topilmadi!" << endl;
        }
    
        // Yangilash
        telefonlar["Ali"] = "+998901111111";
        cout << "\nAli ning yangi raqami: " << telefonlar["Ali"] << endl;
    
        // O'chirish
        telefonlar.erase("Sami");
        cout << "\nSami o'chirildi. Qoldi: " << telefonlar.size() << " ta kontakt" << endl;
    
        return 0;
    }

**Natija:**
    
    
    Telefon daftarchasi:
      Ali: +998901234567
      Nodira: +998909998877
      Sami: +998901112233
      Vali: +998907654321
    
    Vali ning raqami: +998907654321
    
    Ali ning yangi raqami: +998901111111
    
    Sami o'chirildi. Qoldi: 3 ta kontakt

* * *

# 5-bob. Tartiblanmagan konteynerlar

## 5.1. Xesh-jadval asosidagi tuzilma

`unordered_set` va `unordered_map` ichki tuzilishi **xesh-jadval (hash table)** dir. Har bir element qo'shilayotganda, uning kalitidan maxsus **xesh funksiyasi** orqali raqamli indeks hisoblanadi va element shu indeksga mos "chelak"ga (bucket) joylashtiriladi.

Bu yondashuvning afzalligi — **o 'rtacha holda O(1)** vaqt murakkabligi. Lekin eng yomon holatda (ko'p xesh to'qnashuvlar bo'lganda) O(n) ga tushishi mumkin.

## 5.2. `unordered_set`
    
    
    #include <unordered_set>
    
    unordered_set<int> s = {30, 10, 50, 20, 40};
    
    s.insert(25);           // O(1) o'rtacha
    s.erase(10);            // O(1) o'rtacha
    bool bor = s.count(30); // O(1) o'rtacha
    
    // DIQQAT: elementlar tartiblangan EMAS!
    for (int x : s) cout << x << " ";  // Tartib kafolatlanmaydi

## 5.3. `unordered_map`
    
    
    #include <unordered_map>
    
    unordered_map<string, int> yoshlar;
    yoshlar["Ali"] = 20;    // O(1) o'rtacha
    yoshlar["Vali"] = 22;   // O(1) o'rtacha
    
    auto it = yoshlar.find("Ali");  // O(1) o'rtacha

## 5.4. Ishlash tezligi

**Operatsiya**| `**map**`**/**`**set**`| `**unordered_map**`**/**`**unordered_set**`  
---|---|---  
  
Qo'shish| O(log n)| **O(1)** o'rtacha, O(n) eng yomon  
  
Qidirish| O(log n)| **O(1)** o'rtacha, O(n) eng yomon  
  
O'chirish| O(log n)| **O(1)** o'rtacha, O(n) eng yomon  
  
Tartib| ✅ Kalit bo'yicha tartiblangan| ❌ Tartiblanmagan  
  
## 5.5. Qachon `unordered` konteyner tanlash kerak?

  * **Tartib kerak emas va faqat tezlik muhim bo 'lsa** → `unordered_map` / `unordered_set`



  * **Tartib kerak bo 'lsa yoki **`**lower_bound**`**/**`**upper_bound**`**ishlatish kerak bo 'lsa** → `map` / `set`



* * *

# 6-bob. Qidiruv algoritmlari

## 6.1. `std::find()` — Ketma-ket qidirish

`std::find()` — konteynerda elementni **boshidan oxirigacha ketma-ket** qidiradigan algoritm. U har qanday konteyner bilan ishlaydi, lekin **O(n)** vaqt murakkabligiga ega:
    
    
    #include <algorithm>
    #include <vector>
    
    vector<int> v = {10, 20, 30, 40, 50};
    
    auto it = find(v.begin(), v.end(), 30);
    if (it != v.end()) {
        cout << "Topildi: " << *it << endl;          // Topildi: 30
        cout << "Indeks: " << (it - v.begin()) << endl; // Indeks: 2
    } else {
        cout << "Topilmadi" << endl;
    }

## 6.2. `std::find_if()` — Shart bo'yicha qidirish

`find_if()` — berilgan shartga mos keladigan **birinchi** elementni topadi:
    
    
    vector<int> v = {3, 7, 12, 5, 18, 9};
    
    // Birinchi juft sonni topish
    auto it = find_if(v.begin(), v.end(), [](int x) {
        return x % 2 == 0;
    });
    
    if (it != v.end()) {
        cout << "Birinchi juft son: " << *it << endl;  // 12
    }
    
    // Birinchi 10 dan katta sonni topish
    auto it2 = find_if(v.begin(), v.end(), [](int x) {
        return x > 10;
    });
    cout << "10 dan katta birinchi: " << *it2 << endl;  // 12

## 6.3. `std::binary_search()` — Ikkilik qidirish

`binary_search()` — **tartiblangan** konteynerlarda ishlaydi va element mavjud yoki yo'qligini **O(log n)** da aniqlaydi:
    
    
    vector<int> v = {10, 20, 30, 40, 50};  // Tartiblangan bo'lishi SHART!
    
    bool bor = binary_search(v.begin(), v.end(), 30);
    cout << (bor ? "Topildi" : "Topilmadi") << endl;  // Topildi
    
    bool bor2 = binary_search(v.begin(), v.end(), 25);
    cout << (bor2 ? "Topildi" : "Topilmadi") << endl;  // Topilmadi

⚠️

Muhim: `binary_search()` faqat `true` yoki `false` qaytaradi — elementning o'zini yoki pozitsiyasini bermaydi. Pozitsiya kerak bo'lsa, `lower_bound()` ishlating.

## 6.4. `std::lower_bound()` va `std::upper_bound()`

Bu algoritmlar **tartiblangan** konteynerlarda ishlaydi va element pozitsiyasini O(log n) da topadi:
    
    
    vector<int> v = {10, 20, 30, 30, 40, 50};
    
    // lower_bound — berilgan qiymatdan >= bo'lgan birinchi element
    auto lb = lower_bound(v.begin(), v.end(), 30);
    cout << "lower_bound(30): indeks " << (lb - v.begin()) << endl;  // indeks 2
    
    // upper_bound — berilgan qiymatdan > bo'lgan birinchi element
    auto ub = upper_bound(v.begin(), v.end(), 30);
    cout << "upper_bound(30): indeks " << (ub - v.begin()) << endl;  // indeks 4
    
    // 30 necha marta bor?
    cout << "30 soni: " << (ub - lb) << " marta" << endl;  // 2 marta

## 6.5. `std::count()` va `std::count_if()`
    
    
    vector<int> v = {1, 2, 3, 2, 5, 2, 7};
    
    // count — aniq qiymatni sanash
    int soni = count(v.begin(), v.end(), 2);
    cout << "2 soni: " << soni << endl;  // 3
    
    // count_if — shart bo'yicha sanash
    int juftlar = count_if(v.begin(), v.end(), [](int x) {
        return x % 2 == 0;
    });
    cout << "Juft sonlar: " << juftlar << endl;  // 3

## 6.6. Konteynerning `find()` metodi vs STL `std::find()`

`set` va `map` ning **o 'z **`**find()**`**metodi** bor va u STL ning `std::find()` algoritmidan **ancha tezroq** :

  * `**set::find()**` — O(log n) — Red-Black Tree bo'ylab qidiradi.



  * `**std::find()**` — O(n) — elementlarni boshidan oxirigacha ketma-ket ko'rib chiqadi.



Shuning uchun `set` va `map` bilan ishlashda **har doim konteynerning o 'z **`**find()**`**metodini** ishlating:
    
    
    set<int> s = {10, 20, 30, 40, 50};
    
    // TO'G'RI — O(log n)
    auto it1 = s.find(30);
    
    // NOTO'G'RI — O(n), sekinroq!
    auto it2 = find(s.begin(), s.end(), 30);

## 6.7. Amaliy misol: talabalarni turli usullarda qidirish
    
    
    #include <iostream>
    #include <vector>
    #include <set>
    #include <map>
    #include <algorithm>
    using namespace std;
    
    int main() {
        // 1. vector da find bilan qidirish — O(n)
        vector<string> vTalabalar = {"Ali", "Vali", "Sami", "Nodira"};
        auto it = find(vTalabalar.begin(), vTalabalar.end(), "Sami");
        if (it != vTalabalar.end())
            cout << "vector: " << *it << " topildi" << endl;
    
        // 2. set da find bilan qidirish — O(log n)
        set<string> sTalabalar(vTalabalar.begin(), vTalabalar.end());
        auto it2 = sTalabalar.find("Sami");
        if (it2 != sTalabalar.end())
            cout << "set: " << *it2 << " topildi" << endl;
    
        // 3. map da find bilan qidirish — O(log n)
        map<string, int> mTalabalar = {{"Ali", 85}, {"Sami", 92}};
        auto it3 = mTalabalar.find("Sami");
        if (it3 != mTalabalar.end())
            cout << "map: " << it3->first << " = " << it3->second << endl;
    
        return 0;
    }

* * *

# 7-bob. Saralash algoritmlari

## 7.1. `std::sort()` — Asosiy saralash

`std::sort()` — C++ standart kutubxonasidagi eng ko'p ishlatiladigan saralash algoritmidir. U **IntroSort** (Quicksort + Heapsort + Insertion sort aralashmasi) algoritmini ishlatadi va **O(n log n)** vaqt murakkabligiga ega.
    
    
    #include <algorithm>
    #include <vector>
    
    vector<int> v = {50, 30, 10, 40, 20};
    
    // O'sish tartibida saralash (standart)
    sort(v.begin(), v.end());
    // Natija: {10, 20, 30, 40, 50}
    
    // Kamayish tartibida saralash
    sort(v.begin(), v.end(), greater<int>());
    // Natija: {50, 40, 30, 20, 10}

⚠️

Muhim: `std::sort()` faqat **Random Access Iterator** ni qo'llab-quvvatlaydigan konteynerlar bilan ishlaydi: `vector`, `deque`, `array` va oddiy massivlar. `list` va `set`/`map` bilan ishlamaydi!

## 7.2. Maxsus taqqoslash funksiyasi (Custom Comparator)

Murakkab ob'yektlarni saralash uchun maxsus taqqoslash funksiyasi (lambda yoki funksiya) berish mumkin:
    
    
    struct Talaba {
        string ism;
        int baho;
        double gpa;
    };
    
    vector<Talaba> talabalar = {
        {"Ali", 85, 3.8},
        {"Vali", 92, 3.5},
        {"Sami", 78, 4.0},
        {"Nodira", 92, 3.9}
    };
    
    // Baho bo'yicha kamayish tartibida
    sort(talabalar.begin(), talabalar.end(),
         [](const Talaba &a, const Talaba &b) {
             return a.baho > b.baho;
         });
    
    // Ism bo'yicha alifbo tartibida
    sort(talabalar.begin(), talabalar.end(),
         [](const Talaba &a, const Talaba &b) {
             return a.ism < b.ism;
         });
    
    // Murakkab saralash: avval baho (kamayish), teng bo'lsa GPA (kamayish)
    sort(talabalar.begin(), talabalar.end(),
         [](const Talaba &a, const Talaba &b) {
             if (a.baho != b.baho) return a.baho > b.baho;
             return a.gpa > b.gpa;
         });

## 7.3. `std::stable_sort()` — Barqaror saralash

`stable_sort()` — teng qiymatli elementlarning **asl tartibini saqlab qoladigan** saralash algoritmi:
    
    
    vector<Talaba> talabalar = {
        {"Ali", 85, 3.8},
        {"Vali", 92, 3.5},
        {"Sami", 92, 4.0},   // Vali va Sami bahosi teng
        {"Nodira", 78, 3.9}
    };
    
    // stable_sort: teng baholi talabalar asl tartibda qoladi
    stable_sort(talabalar.begin(), talabalar.end(),
                [](const Talaba &a, const Talaba &b) {
                    return a.baho > b.baho;
                });
    // Natija: Vali(92), Sami(92), Ali(85), Nodira(78)
    // Vali Sami dan oldin — asl tartib saqlandi!

`std::sort()` da esa Vali va Sami o'rinlari almashib qolishi mumkin — bu kafolatlanmaydi.

## 7.4. `std::partial_sort()` — Qisman saralash

Agar sizga faqat **eng katta (yoki eng kichik) k ta element** kerak bo'lsa, butun massivni saralash shart emas:
    
    
    vector<int> v = {50, 30, 10, 40, 20, 80, 60, 70};
    
    // Faqat eng kichik 3 ta elementni saralash
    partial_sort(v.begin(), v.begin() + 3, v.end());
    // Natija: {10, 20, 30, ...qolganlari tartibsiz...}
    
    cout << "Top 3 kichik: ";
    for (int i = 0; i < 3; i++) cout << v[i] << " ";  // 10 20 30

Bu `sort()` dan tezroq ishlaydi — O(n log k) vs O(n log n).

## 7.5. `std::nth_element()` — N-chi elementni topish

Butun massivni saralamay, **n-chi eng kichik (yoki katta) elementni** topish uchun ishlatiladi. Masalan, medianni topish:
    
    
    vector<int> v = {50, 30, 10, 40, 20};
    
    // 2-indeksdagi element (median) to'g'ri joyga qo'yiladi
    nth_element(v.begin(), v.begin() + 2, v.end());
    cout << "Median: " << v[2] << endl;  // 30
    // v[2] dan oldingilar kichikroq, keyingilar kattaroq (lekin tartibsiz)

Vaqt murakkabligi **O(n)** — bu `sort()` ning O(n log n) dan ancha tez.

## 7.6. `std::is_sorted()` — Tartiblangan yoki yo'q?
    
    
    vector<int> v1 = {10, 20, 30, 40, 50};
    vector<int> v2 = {50, 30, 10, 40, 20};
    
    cout << is_sorted(v1.begin(), v1.end()) << endl;  // 1 (true)
    cout << is_sorted(v2.begin(), v2.end()) << endl;  // 0 (false)

## 7.7. Qaysi konteynerlarni `std::sort()` bilan saralash mumkin?

`std::sort()` faqat **Random Access Iterator** ni qo'llab-quvvatlaydigan konteynerlar bilan ishlaydi:

  * `vector` ✅



  * `deque` ✅



  * `array` ✅



  * Oddiy C-massiv ✅



  * `list` ❌ (o'zining `list::sort()` metodi bor)



  * `set` / `map` ❌ (allaqachon tartiblangan, saralash kerak emas va mumkin emas)



## 7.8. Amaliy misol: talabalarni turli mezonlar bo'yicha saralash
    
    
    #include <iostream>
    #include <vector>
    #include <algorithm>
    using namespace std;
    
    struct Talaba {
        string ism;
        int baho;
    };
    
    void chiqar(const vector<Talaba> &t, const string &sarlavha) {
        cout << "\n" << sarlavha << ":" << endl;
        for (const auto &tal : t) {
            cout << "  " << tal.ism << " — " << tal.baho << endl;
        }
    }
    
    int main() {
        vector<Talaba> talabalar = {
            {"Ali", 85}, {"Vali", 92}, {"Sami", 78},
            {"Nodira", 96}, {"Sardor", 88}
        };
    
        // 1. Baho bo'yicha (o'sish)
        sort(talabalar.begin(), talabalar.end(),
             [](const Talaba &a, const Talaba &b) { return a.baho < b.baho; });
        chiqar(talabalar, "Baho bo'yicha (o'sish)");
    
        // 2. Baho bo'yicha (kamayish) — reyting
        sort(talabalar.begin(), talabalar.end(),
             [](const Talaba &a, const Talaba &b) { return a.baho > b.baho; });
        chiqar(talabalar, "Reyting (kamayish)");
    
        // 3. Ism bo'yicha (alifbo)
        sort(talabalar.begin(), talabalar.end(),
             [](const Talaba &a, const Talaba &b) { return a.ism < b.ism; });
        chiqar(talabalar, "Ism bo'yicha (alifbo)");
    
        // 4. Top 3 ni topish (partial_sort)
        sort(talabalar.begin(), talabalar.end(),
             [](const Talaba &a, const Talaba &b) { return a.baho > b.baho; });
        cout << "\nTop 3:" << endl;
        for (int i = 0; i < 3 && i < talabalar.size(); i++) {
            cout << "  " << (i+1) << ". " << talabalar[i].ism
                 << " — " << talabalar[i].baho << endl;
        }
    
        return 0;
    }

**Natija:**
    
    
    Baho bo'yicha (o'sish):
      Sami — 78
      Ali — 85
      Sardor — 88
      Vali — 92
      Nodira — 96
    
    Reyting (kamayish):
      Nodira — 96
      Vali — 92
      Sardor — 88
      Ali — 85
      Sami — 78
    
    Ism bo'yicha (alifbo):
      Ali — 85
      Nodira — 96
      Sami — 78
      Sardor — 88
      Vali — 92
    
    Top 3:
      1. Nodira — 96
      2. Vali — 92
      3. Sardor — 88

* * *

# 8-bob. Amaliy loyiha — Telefon daftarchasi va talabalar reytingi
    
    
    #include <iostream>
    #include <map>
    #include <set>
    #include <vector>
    #include <algorithm>
    #include <string>
    using namespace std;
    
    // ========== 1. TELEFON DAFTARCHASI (map) ==========
    class TelefonDaftarchasi {
        map<string, string> kontaktlar;
    public:
        void qoshish(const string &ism, const string &raqam) {
            kontaktlar[ism] = raqam;
            cout << "\u2705 " << ism << " qo'shildi" << endl;
        }
    
        void qidirish(const string &ism) const {
            auto it = kontaktlar.find(ism);
            if (it != kontaktlar.end()) {
                cout << "\ud83d\udcde " << it->first << ": " << it->second << endl;
            } else {
                cout << "\u274c " << ism << " topilmadi" << endl;
            }
        }
    
        void ochirish(const string &ism) {
            if (kontaktlar.erase(ism)) {
                cout << "\ud83d\uddd1\ufe0f " << ism << " o'chirildi" << endl;
            } else {
                cout << "\u274c " << ism << " topilmadi" << endl;
            }
        }
    
        void hammasiniKorsat() const {
            cout << "\n\ud83d\udcd6 Telefon daftarchasi (" << kontaktlar.size() << " ta):" << endl;
            for (const auto &[ism, raqam] : kontaktlar) {
                cout << "  " << ism << ": " << raqam << endl;
            }
        }
    };
    
    // ========== 2. NOYOB KURSLAR (set) ==========
    class KurslarRoyxati {
        set<string> kurslar;
    public:
        void qoshish(const string &kurs) {
            auto [it, kiritildi] = kurslar.insert(kurs);
            if (kiritildi)
                cout << "\u2705 " << kurs << " qo'shildi" << endl;
            else
                cout << "\u26a0\ufe0f " << kurs << " allaqachon mavjud" << endl;
        }
    
        void hammasiniKorsat() const {
            cout << "\n\ud83d\udcda Noyob kurslar (" << kurslar.size() << " ta):" << endl;
            for (const string &k : kurslar) {
                cout << "  - " << k << endl;
            }
        }
    };
    
    // ========== 3. TALABALAR REYTINGI (vector + sort + find) ==========
    struct Talaba {
        string ism;
        int baho;
    };
    
    int main() {
        // --- Telefon daftarchasi ---
        cout << "=== TELEFON DAFTARCHASI ===" << endl;
        TelefonDaftarchasi daftar;
        daftar.qoshish("Ali", "+998901234567");
        daftar.qoshish("Vali", "+998907654321");
        daftar.qoshish("Sami", "+998901112233");
        daftar.qoshish("Nodira", "+998909998877");
        daftar.hammasiniKorsat();
        daftar.qidirish("Vali");
        daftar.ochirish("Sami");
        daftar.hammasiniKorsat();
    
        // --- Noyob kurslar ---
        cout << "\n=== NOYOB KURSLAR ===" << endl;
        KurslarRoyxati kurslar;
        kurslar.qoshish("Dasturlash");
        kurslar.qoshish("Matematika");
        kurslar.qoshish("Fizika");
        kurslar.qoshish("Dasturlash");  // Takroriy!
        kurslar.qoshish("Kimyo");
        kurslar.hammasiniKorsat();
    
        // --- Talabalar reytingi ---
        cout << "\n=== TALABALAR REYTINGI ===" << endl;
        vector<Talaba> talabalar = {
            {"Ali", 85}, {"Vali", 92}, {"Sami", 78},
            {"Nodira", 96}, {"Sardor", 88}
        };
    
        // Reyting bo'yicha saralash
        sort(talabalar.begin(), talabalar.end(),
             [](const Talaba &a, const Talaba &b) {
                 return a.baho > b.baho;
             });
    
        cout << "\n\ud83c\udfc6 Reyting:" << endl;
        int tartib = 1;
        for (const auto &t : talabalar) {
            cout << "  " << tartib++ << ". " << t.ism << " — " << t.baho << endl;
        }
    
        // Talabani qidirish
        string qidiruv = "Sardor";
        auto it = find_if(talabalar.begin(), talabalar.end(),
                          [&qidiruv](const Talaba &t) { return t.ism == qidiruv; });
        if (it != talabalar.end()) {
            int pozitsiya = (it - talabalar.begin()) + 1;
            cout << "\n\ud83d\udd0d " << it->ism << " reytingda "
                 << pozitsiya << "-o'rinda (" << it->baho << " ball)" << endl;
        }
    
        return 0;
    }

**Natija:**
    
    
    === TELEFON DAFTARCHASI ===
    \u2705 Ali qo'shildi
    \u2705 Vali qo'shildi
    \u2705 Sami qo'shildi
    \u2705 Nodira qo'shildi
    
    \ud83d\udcd6 Telefon daftarchasi (4 ta):
      Ali: +998901234567
      Nodira: +998909998877
      Sami: +998901112233
      Vali: +998907654321
    
    \ud83d\udcde Vali: +998907654321
    \ud83d\uddd1\ufe0f Sami o'chirildi
    
    \ud83d\udcd6 Telefon daftarchasi (3 ta):
      Ali: +998901234567
      Nodira: +998909998877
      Vali: +998907654321
    
    === NOYOB KURSLAR ===
    \u2705 Dasturlash qo'shildi
    \u2705 Matematika qo'shildi
    \u2705 Fizika qo'shildi
    \u26a0\ufe0f Dasturlash allaqachon mavjud
    \u2705 Kimyo qo'shildi
    
    \ud83d\udcda Noyob kurslar (4 ta):
      - Dasturlash
      - Fizika
      - Kimyo
      - Matematika
    
    === TALABALAR REYTINGI ===
    
    \ud83c\udfc6 Reyting:
      1. Nodira — 96
      2. Vali — 92
      3. Sardor — 88
      4. Ali — 85
      5. Sami — 78
    
    \ud83d\udd0d Sardor reytingda 3-o'rinda (88 ball)

* * *

# 9-bob. Xulosa va tavsiyalar

## 9.1. Assotsiativ konteynerlar qiyosiy jadvali

**Xususiyat**| `**set**`| `**map**`| `**unordered_set**`| `**unordered_map**`  
---|---|---|---|---  
  
**Ichki tuzilishi**|  Red-Black Tree| Red-Black Tree| Hash Table| Hash Table  
  
**Tartib**|  u2705 Tartiblangan| u2705 Tartiblangan| u274c Tartibsiz| u274c Tartibsiz  
  
**Qidirish**|  O(log n)| O(log n)| O(1) o'rtacha| O(1) o'rtacha  
  
**Qo 'shish**| O(log n)| O(log n)| O(1) o'rtacha| O(1) o'rtacha  
  
**Takroriy kalit**|  u274c| u274c| u274c| u274c  
  
**Qachon ishlatish**|  Noyob to'plam, tartib kerak| Lug'at, tartib kerak| Noyob to'plam, tezlik| Lug'at, tezlik  
  
## 9.2. Qidiruv va saralash algoritmlari qiyosiy jadvali

**Algoritm**| **Murakkablik**| **Talab**| **Qaytaradi**  
---|---|---|---  
  
`std::find()`| O(n)| Har qanday konteyner| Iterator  
  
`std::find_if()`| O(n)| Har qanday konteyner| Iterator  
  
`std::binary_search()`| O(log n)| Tartiblangan konteyner| bool  
  
`std::lower_bound()`| O(log n)| Tartiblangan konteyner| Iterator  
  
`std::sort()`| O(n log n)| Random Access Iterator| void  
  
`std::stable_sort()`| O(n log n)| Random Access Iterator| void  
  
`std::partial_sort()`| O(n log k)| Random Access Iterator| void  
  
`std::nth_element()`| O(n)| Random Access Iterator| void  
  
## 9.3. Eng ko'p yo'l qo'yiladigan xatolar

  1. `**map**`**da**`**operator[]**`**bilan tekshirish** — `yoshlar["Sami"]` yozsangiz va Sami mavjud bo'lmasa, yangi element yaratiladi. Tekshirish uchun `find()` yoki `count()` ishlating.



  2. `**set**`**elementini o 'zgartirishga urinish** — `set` elementlari `const` hisoblanadi. O'zgartirish uchun eski qiymatni `erase` qilib, yangisini `insert` qiling.



  3. `**set**`**/**`**map**`**da**`**std::find()**`**ishlatish** — bu O(n). O'rniga konteynerning o'z `find()` metodini ishlating — u O(log n).



  4. **Tartiblanmagan konteynerlarda**`**binary_search()**`**ishlatish** — `binary_search()` faqat tartiblangan konteynerda to'g'ri ishlaydi. Tartiblanmagan konteynerlarda noto'g'ri natija beradi.



  5. `**list**`**da**`**std::sort()**`**ishlatish** — `std::sort()` faqat Random Access Iterator bilan ishlaydi. `list` uchun o'zining `list::sort()` metodini ishlating.



## 9.4. Mustaqil mashqlar

**1-mashq (oson):** `set<int>` yarating, 10 ta son qo'shing (ba'zilari takroriy bo'lsin). Noyob elementlar sonini, eng kichik va eng katta elementni chiqaring.

**2-mashq (o 'rta):** `map<string, vector<int>>` yordamida talabalar va ularning baholarini saqlang. Har bir talabaning o'rtacha bahosini hisoblang va GPA bo'yicha saralang.

**3-mashq (murakkab):** Matn faylidan so'zlarni o'qib, har bir so'z necha marta takrorlanganini `map<string, int>` yordamida hisoblang. Natijani takrorlanish soni bo'yicha kamayish tartibida chiqaring.

**4-mashq (qo 'shimcha):** `set` va `unordered_set` ga 100 000 ta element qo'shib, qidirish tezligini solishtiring. `chrono` kutubxonasi yordamida vaqtni o'lchang va natijalarni jadvalda solishtiring.


\newpage

![](https://www.notion.so/icons/dna_green.svg)

# Funksiya va Class shablonlari (Templates)

C++ dasturlash tilida **shablonlar (templates)** — bu bir xil mantiqiy algoritmni turli ma'lumot turlari bilan ishlatish imkonini beradigan kuchli mexanizmdir. Shablonlar yordamida dasturchi bir marta umumiy kod yozadi va kompilyator kerakli tiplarga moslashtirilgan nusxalarni avtomatik ravishda yaratib beradi. Shablonlar zamonaviy C++ ning eng muhim xususiyatlaridan biri bo'lib, STL (Standard Template Library) to'liq shablonlar asosida qurilgan.

* * *

## Shablonlarga kirish

### 1.1. Muammo: nima uchun shablonlar kerak?

Dasturlash jarayonida ko'pincha bir xil mantiqiy amalni turli ma'lumot turlari uchun bajarish zaruriyati tug'iladi. Masalan, ikkita sonning kattasini topish funksiyasi `int`, `double`, `float` turlari uchun bir xil ishlaydi - faqat tur nomi farq qiladi.

Shablonlar bo'lmagan holatda dasturchi har bir tur uchun alohida funksiya yozishga majbur bo'ladi:
    
    
    // int uchun
    int maksimal(int a, int b) {
        return (a > b) ? a : b;
    }
    
    // double uchun
    double maksimal(double a, double b) {
        return (a > b) ? a : b;
    }
    
    // float uchun
    float maksimal(float a, float b) {
        return (a > b) ? a : b;
    }

Ko'rib turganingizdek, uchta funksiyaning tanasi (body) mutlaqo bir xil - faqat qaytarish turi va parametr turlari farq qiladi. Bu yondashuv bir nechta jiddiy muammolarni keltirib chiqaradi:

  * **Kodni takrorlash:** Bir xil mantiq qayta-qayta yoziladi.



  * **Xatolik ehtimoli:** Bitta funksiyada xato topsangiz, qolgan barcha nusxalarni ham qo'lda tuzatishingiz kerak.



  * **Kengaytirish qiyinligi:** Yangi tur qo'shmoqchi bo'lsangiz (masalan, `long long`), yana bitta funksiya yozishingiz shart.



### 1.2. DRY tamoyili va shablonlarning paydo bo'lish sababi

Dasturlashda **DRY (Don 't Repeat Yourself — O'zingni takrorlama)** tamoyili mavjud. Bu tamoyilga ko'ra, dasturda har qanday ma'lumot yoki mantiq faqat bitta joyda ifodalanishi kerak. Agar bir xil kod ikki va undan ortiq joyda takrorlansa, demak arxitekturada muammo bor.

Aynan shu muammoni hal qilish uchun C++ tiliga **shablonlar (templates)** mexanizmi kiritilgan. Shablon yordamida dasturchi algoritmni **ma 'lumot turidan mustaqil (type-independent)** holda bir marta yozadi. Kompilyator esa dastur kodida qaysi turlar bilan foydalanilganini tahlil qilib, kerakli nusxalarni o'zi avtomatik yaratadi.

### 1.3. Shablon tushunchasi va `template <typename T>` sintaksisi

Shablon yaratish uchun funksiya yoki sinf deklaratsiyasi oldidan `template` kalit so'zi yoziladi va burchakli qavslar ichida **tip parametri** ko'rsatiladi:
    
    
    template <typename T>
    T maksimal(T a, T b) {
        return (a > b) ? a : b;
    }

Bu yerda:

  * `template` — kompilyatorga "bu shablon" ekanligini bildiruvchi kalit so'z.



  * `<typename T>` — `T` bu **tip parametri** (type parameter). U har qanday ma'lumot turini ifodalash uchun xizmat qiladigan "joy egallash belgisi" (placeholder) dir.



  * Funksiya tanasida `T` qaerda ishlatilsa, kompilyator uni haqiqiy tur bilan almashtiradi.



Endi yuqoridagi uchta funksiya o'rniga faqat bitta shablon yozish kifoya:
    
    
    int natija1 = maksimal(10, 20);       // T = int
    double natija2 = maksimal(3.14, 2.71); // T = double

### 1.4. `typename` va `class` kalit so'zlarining farqi

Shablon parametrini e'lon qilishda `typename` va `class` kalit so'zlarini ishlatish mumkin. Ular shablon kontekstida **mutlaqo bir xil** ma'noni anglatadi:
    
    
    template <typename T>  // Usul 1
    template <class T>     // Usul 2 — xuddi shu ma'no

Ikkala yozuv ham to'g'ri va bir xil natija beradi. Tarixiy sabablarga ko'ra `class` avvalroq kiritilgan, keyinchalik `typename` qo'shilgan. Zamonaviy amaliyotda `typename` ishlatish tavsiya etiladi, chunki `class` so'zi sinf (class) deklaratsiyasi bilan chalkashishi mumkin.

💡

Muhim: `typename` va `class` faqat shablon parametri e'lonida bir xil ma'noga ega. Boshqa kontekstlarda ularning vazifalari butunlay farq qiladi.

* * *

## Funksiya shablonlari (Function Templates)

### 2.1. Funksiya shablonining sintaksisi va ishlash mexanizmi

Funksiya shabloni — bu kompilyatorga berilgan "retsept" dir. U hali tayyor funksiya emas, balki kompilyator uchun ko'rsatmadir: "Agar mening kodimda shu shablon biror aniq tur bilan chaqirilsa, shu turga mos funksiyani yaratib ber."

Umumiy sintaksis:
    
    
    template <typename T>
    qaytarish_turi funksiya_nomi(parametrlar) {
        // funksiya tanasi
    }

Kompilyator shablon kodini o'zi bajarishga harakat qilmaydi. U faqat dastur kodida shu shablon qaysi turlar bilan chaqirilganini tekshiradi va har bir tur uchun alohida funksiya nusxasini generatsiya qiladi. Bu jarayonni **shablon instantsiyalash (template instantiation)** deb ataladi.

### 2.2. Birinchi misol: `swap`, `max`, `min` funksiyalari

Keling, shablonlarning eng klassik qo'llanilishini ko'rib chiqamiz — ikkita qiymatni almashtirish:
    
    
    #include <iostream>
    using namespace std;
    
    // Ikki qiymatni almashtirish shabloni
    template <typename T>
    void almashtiruv(T &a, T &b) {
        T vaqtinchalik = a;
        a = b;
        b = vaqtinchalik;
    }
    
    // Katta qiymatni topish
    template <typename T>
    T kattasi(T a, T b) {
        return (a > b) ? a : b;
    }
    
    // Kichik qiymatni topish
    template <typename T>
    T kichigi(T a, T b) {
        return (a < b) ? a : b;
    }
    
    int main() {
        int x = 5, y = 10;
        cout << "Oldin: x=" << x << ", y=" << y << endl;
        almashtiruv(x, y);  // T = int deb aniqlanadi
        cout << "Keyin: x=" << x << ", y=" << y << endl;
    
        cout << "Kattasi: " << kattasi(3.14, 2.71) << endl;   // T = double
        cout << "Kichigi: " << kichigi('A', 'Z') << endl;     // T = char
    
        return 0;
    }

**Natija:**
    
    
    Oldin: x=5, y=10
    Keyin: x=10, y=5
    Kattasi: 3.14
    Kichigi: A

### 2.3. Shablon instantsiyalash (Template Instantiation)

Qachonki dastur kodida `almashtiruv(x, y)` deb yozilsa (bu yerda `x` va `y` `int` turiga mansub), kompilyator quyidagi ishni bajaradi:

  1. Shablon ta'rifini topadi.



  2. `T` ni `int` ga almashtiradi.



  3. Quyidagi funksiyani **avtomatik generatsiya** qiladi:


    
    
    void almashtiruv(int &a, int &b) {
        int vaqtinchalik = a;
        a = b;
        b = vaqtinchalik;
    }

Agar dasturda `almashtiruv(d1, d2)` ham chaqirilsa (bu yerda `d1`, `d2` `double`), kompilyator yana alohida `double` versiyasini generatsiya qiladi.

Bu jarayon **kompilyatsiya vaqtida** sodir bo'ladi, shuning uchun dastur ishlash tezligiga hech qanday salbiy ta'sir ko'rsatmaydi.

### 2.4. Argument deduction — kompilyator T tipini qanday aniqlaydi?

Kompilyator funksiyaga berilgan argumentlar turidan `T` ning haqiqiy turini **avtomatik ravishda aniqlash** qobiliyatiga ega. Bu jarayon **Template Argument Deduction** (Shablon argumentini chiqarish) deb ataladi.
    
    
    template <typename T>
    T kvadrat(T x) {
        return x * x;
    }
    
    int main() {
        cout << kvadrat(5) << endl;     // T = int (5 butun son)
        cout << kvadrat(2.5) << endl;   // T = double (2.5 haqiqiy son)
        cout << kvadrat(3.0f) << endl;  // T = float (3.0f float literali)
        return 0;
    }

Kompilyator har bir chaqiruvda argumentning turini tahlil qilib, `T` ni shu turga moslashtiradi. Dasturchi turni aniq ko'rsatishi shart emas — kompilyator buni o'zi hal qiladi.

**Muhim holat:** Agar bir funksiyada ikki parametr bo'lsa va ularning turlari har xil bo'lsa, kompilyator xato beradi:
    
    
    template <typename T>
    T qoshish(T a, T b) { return a + b; }
    
    // qoshish(5, 2.5);  // XATO! T bir vaqtda int ham, double ham bo'la olmaydi

Bu muammoni hal qilish yo'llari keyingi bo'limlarda ko'rsatiladi.

### 2.5. Aniq tip ko'rsatish (Explicit Template Argument)

Ba'zida kompilyatorga turni avtomatik aniqlashiga ishonmasdan, dasturchi o'zi aniq ko'rsatishi mumkin yoki kerak bo'ladi. Buning uchun funksiya nomidan keyin burchakli qavslar ichida tur yoziladi:
    
    
    template <typename T>
    T qoshish(T a, T b) { return a + b; }
    
    int main() {
        // Aniq tip ko'rsatish
        cout << qoshish<double>(5, 2.5) << endl;  // T = double, 5 ham double ga aylanadi
        cout << qoshish<int>(3.7, 2.1) << endl;   // T = int, natija: 5 (kasr qismi kesiladi)
        return 0;
    }

Aniq tip ko'rsatish quyidagi hollarda foydali:

  * Kompilyator turni aniqlay olmagan paytda.



  * Boshqa turga majburiy o’tish paytida.



  * Qaytarish turi parametrlardan farq qilgan paytda.



### 2.6. Bir nechta shablon parametrlari

Shablon faqat bitta `T` bilan cheklanmaydi. Bir nechta mustaqil tip parametrlarini ko'rsatish mumkin:
    
    
    template <typename T, typename U>
    void chiqar(T birinchi, U ikkinchi) {
        cout << "Birinchi: " << birinchi << " (turi: " << typeid(birinchi).name() << ")" << endl;
        cout << "Ikkinchi: " << ikkinchi << " (turi: " << typeid(ikkinchi).name() << ")" << endl;
    }
    
    int main() {
        chiqar(42, "Salom");          // T = int, U = const char*
        chiqar(3.14, 'A');            // T = double, U = char
        chiqar(string("test"), 100);  // T = string, U = int
        return 0;
    }

Ikki xil turdan katta qiymatni qaytarish uchun esa `auto` (C++14) yoki `decltype` ishlatish mumkin:
    
    
    template <typename T, typename U>
    auto kattasi(T a, U b) -> decltype((a > b) ? a : b) {
        return (a > b) ? a : b;
    }
    
    int main() {
        cout << kattasi(10, 3.14) << endl;  // T=int, U=double, natija: 10
        return 0;
    }

### 2.7. Non-type (qiymat) shablon parametrlari

Shablon parametri faqat tip bo'lishi shart emas. U **aniq qiymat** ham bo'lishi mumkin. Bunday parametrlar **non-type template parameters** deb ataladi. Bu qiymat kompilyatsiya vaqtida ma'lum bo'lishi (konstanta bo'lishi) shart.
    
    
    template <typename T, int N>
    void massivniChiqar(T (&arr)[N]) {
        cout << "Massiv (" << N << " ta element): ";
        for (int i = 0; i < N; i++) {
            cout << arr[i] << " ";
        }
        cout << endl;
    }
    
    int main() {
        int sonlar[] = {10, 20, 30, 40, 50};
        double kasrlar[] = {1.1, 2.2, 3.3};
    
        massivniChiqar(sonlar);   // T=int, N=5
        massivniChiqar(kasrlar);  // T=double, N=3
        return 0;
    }

**Natija:**
    
    
    Massiv (5 ta element): 10 20 30 40 50
    Massiv (3 ta element): 1.1 2.2 3.3

Bu yerda `N` kompilyatsiya vaqtida aniqlanadi — kompilyator massivning uzunligini avtomatik ravishda hisoblab, `N` parametriga o'rnatadi. Bu `sizeof` dan ko'ra xavfsizroq va qulay usuldir.

### 2.8. Funksiya shabloni va oddiy funksiya overloading bilan birga ishlashi

Agar bitta nomli oddiy (non-template) funksiya va shablon funksiya bir vaqtda mavjud bo'lsa, kompilyator quyidagi ustuvorlik tartibiga amal qiladi:

  1. Avval **aniq mos keluvchi oddiy funksiya** qidiriladi.



  2. Agar topilmasa, **shablon** dan mos versiya generatsiya qilinadi.


    
    
    #include <iostream>
    using namespace std;
    
    // Shablon funksiya
    template <typename T>
    void chiqar(T qiymat) {
        cout << "Shablon: " << qiymat << endl;
    }
    
    // Oddiy funksiya — const char* uchun maxsus
    void chiqar(const char* qiymat) {
        cout << "Maxsus (const char*): " << qiymat << endl;
    }
    
    int main() {
        chiqar(42);         // Shablon: 42
        chiqar(3.14);       // Shablon: 3.14
        chiqar("Salom");    // Maxsus (const char*): Salom
        return 0;
    }

Uchinchi chaqiruvda `"Salom"` ning turi `const char*` bo'lgani uchun kompilyator shablonni emas, aniq mos keluvchi oddiy funksiyani tanlaydi.

* * *

## Class shablonlari (Class Templates)

### 3.1. Class shablonining sintaksisi va tuzilishi

Funksiya shablonlari faqat bitta funksiyani umumlashtiradi. Lekin ko'pincha butun bir sinf — uning barcha o'zgaruvchilari va metodlari — turli ma'lumot turlari bilan ishlashi kerak bo'ladi. Bunday holatlarda **class shabloni** ishlatiladi.

Class shabloni ham funksiya shabloni kabi `template` kalit so'zi bilan boshlanadi:
    
    
    template <typename T>
    class SinfNomi {
        T o'zgaruvchi;
    public:
        SinfNomi(T qiymat);
        T qiymatniOl();
        void qiymatniOzgartir(T yangi);
    };

Class shabloni kompilyatorga quyidagicha buyruq beradi: "Bu sinfni men qaysi tur bilan ishlatishimni ko'rsatganimda, shu turga moslashtirilgan alohida sinf versiyasini yarat."

### 3.2. Birinchi misol: `Quti<T>` — universal saqlash sinfi

Keling, har qanday turdagi bitta qiymatni saqlaydigan oddiy sinf yaratamiz:
    
    
    #include <iostream>
    using namespace std;
    
    template <typename T>
    class Quti {
        T qiymat;
    public:
        Quti(T q) : qiymat(q) {}
    
        T ochish() const {
            return qiymat;
        }
    
        void yangilash(T yangiQiymat) {
            qiymat = yangiQiymat;
        }
    
        void malumotniBerish() const {
            cout << "Qutidagi qiymat: " << qiymat << endl;
        }
    };
    
    int main() {
        Quti<int> butunSonQuti(42);
        butunSonQuti.malumotniBerish();   // Qutidagi qiymat: 42
    
        Quti<string> matnQuti("Salom Dunyo");
        matnQuti.malumotniBerish();        // Qutidagi qiymat: Salom Dunyo
    
        Quti<double> kasrQuti(3.14159);
        kasrQuti.malumotniBerish();        // Qutidagi qiymat: 3.14159
    
        // Qiymatni yangilash
        butunSonQuti.yangilash(100);
        butunSonQuti.malumotniBerish();   // Qutidagi qiymat: 100
    
        return 0;
    }

**Muhim:** Funksiya shablonidan farqli o'laroq, class shablonidan obyekt yaratishda turni **albatta aniq ko 'rsatish kerak**: `Quti<int>`, `Quti<string>`. Kompilyator bu yerda turni avtomatik aniqlay olmaydi (C++17 dagi CTAD bundan mustasno — bu haqda keyinroq).

### 3.3. A'zo funksiyalarni sinf ichida va tashqarisida aniqlash

Shablon sinf a'zo funksiyalarini ikki usulda yozish mumkin:

**1\. Sinf ichida (inline):**
    
    
    template <typename T>
    class Hisob {
        T qiymat;
    public:
        Hisob(T q) : qiymat(q) {}
        T olish() const { return qiymat; }  // Sinf ichida
    };

**2\. Sinf tashqarisida:**
    
    
    template <typename T>
    class Hisob {
        T qiymat;
    public:
        Hisob(T q);
        T olish() const;
        void qoshish(T mikdor);
    };
    
    // Har bir metod oldida template <typename T> va SinfNomi<T>:: yoziladi
    template <typename T>
    Hisob<T>::Hisob(T q) : qiymat(q) {}
    
    template <typename T>
    T Hisob<T>::olish() const {
        return qiymat;
    }
    
    template <typename T>
    void Hisob<T>::qoshish(T mikdor) {
        qiymat += mikdor;
    }

Sinf tashqarisida yozishda har bir metod oldiga `template <typename T>` qayta yozilishi va sinf nomi `Hisob<T>::` shaklida ko'rsatilishi shart. Bu sintaksis dastlab murakkab ko'rinishi mumkin, lekin amaliyotda tez o'rganiladi.

### 3.4. Shablon klass obyektini yaratish

Shablon sinfdan obyekt yaratishda tur burchakli qavslar ichida ko'rsatiladi:
    
    
    Hisob<int> butunHisob(1000);        // T = int
    Hisob<double> kasrHisob(1500.50);   // T = double
    Hisob<long long> kattaHisob(999999999999LL); // T = long long
    
    butunHisob.qoshish(500);
    cout << butunHisob.olish() << endl; // 1500

Har bir `Hisob<int>`, `Hisob<double>` va `Hisob<long long>` — bular kompilyator tomonidan yaratilgan **alohida mustaqil sinflardir**. Ular xotirada bir-biridan butunlay ajralgan holda mavjud bo'ladi.

### 3.5. Bir nechta shablon parametrlari: `Juftlik<K, V>`

Class shabloni ham bir nechta tip parametrlarini qabul qilishi mumkin. Klassik misol — kalit-qiymat juftligi:
    
    
    #include <iostream>
    #include <string>
    using namespace std;
    
    template <typename K, typename V>
    class Juftlik {
        K kalit;
        V qiymat;
    public:
        Juftlik(K k, V v) : kalit(k), qiymat(v) {}
    
        K kalitniOl() const { return kalit; }
        V qiymatniOl() const { return qiymat; }
    
        void chiqar() const {
            cout << kalit << " : " << qiymat << endl;
        }
    };
    
    int main() {
        Juftlik<string, int> yosh("Ali", 20);
        yosh.chiqar();  // Ali : 20
    
        Juftlik<int, double> natija(1, 95.5);
        natija.chiqar();  // 1 : 95.5
    
        Juftlik<string, string> tarjima("hello", "salom");
        tarjima.chiqar();  // hello : salom
    
        return 0;
    }

Bu tuzilma STL dagi `std::pair<T1, T2>` ning soddalashtirilgan versiyasidir.

### 3.6. Non-type parametrlar class shablonida

Class shablonlarida ham qiymat parametrlari (non-type parameters) ishlatish mumkin. Bu ayniqsa massiv o'lchamini kompilyatsiya vaqtida belgilashda juda qulay:
    
    
    #include <iostream>
    using namespace std;
    
    template <typename T, int Hajm>
    class StatikMassiv {
        T elementlar[Hajm];  // O'lcham kompilyatsiya vaqtida belgilanadi
        int joriyHajm = 0;
    
    public:
        void qoshish(T element) {
            if (joriyHajm < Hajm) {
                elementlar[joriyHajm++] = element;
            } else {
                cout << "Massiv to'lgan!" << endl;
            }
        }
    
        void chiqarish() const {
            cout << "[";
            for (int i = 0; i < joriyHajm; i++) {
                cout << elementlar[i];
                if (i < joriyHajm - 1) cout << ", ";
            }
            cout << "]" << " (sig'im: " << Hajm << ")" << endl;
        }
    
        int olcham() const { return joriyHajm; }
        int sigim() const { return Hajm; }
    };
    
    int main() {
        StatikMassiv<int, 5> sonlar;
        sonlar.qoshish(10);
        sonlar.qoshish(20);
        sonlar.qoshish(30);
        sonlar.chiqarish();  // [10, 20, 30] (sig'im: 5)
    
        StatikMassiv<string, 3> ismlar;
        ismlar.qoshish("Ali");
        ismlar.qoshish("Vali");
        ismlar.chiqarish();  // [Ali, Vali] (sig'im: 3)
    
        return 0;
    }

`Hajm` parametri kompilyatsiya vaqtida aniqlanadi, shuning uchun massiv stek xotirasida (stack) joylashadi va dinamik xotira ajratish (heap allocation) talab qilinmaydi. Bu esa dasturning ishlash tezligini oshiradi.

### 3.7. Default shablon argumentlari class shablonida

Class shablonlarida ham standart (default) tip argumentlarini berish mumkin:
    
    
    template <typename T = int, int Hajm = 10>
    class Bufer {
        T massiv[Hajm];
    public:
        void malumot() {
            cout << "Bufer: tip hajmi = " << sizeof(T)
                 << " bayt, sig'im = " << Hajm << endl;
        }
    };
    
    int main() {
        Bufer<> standart;              // T=int, Hajm=10
        Bufer<double> kasrBufer;       // T=double, Hajm=10
        Bufer<char, 256> charBufer;    // T=char, Hajm=256
    
        standart.malumot();   // Bufer: tip hajmi = 4 bayt, sig'im = 10
        kasrBufer.malumot();  // Bufer: tip hajmi = 8 bayt, sig'im = 10
        charBufer.malumot();  // Bufer: tip hajmi = 1 bayt, sig'im = 256
    
        return 0;
    }

**Diqqat:** Default argumentlar ishlatilganda ham burchakli qavslar (`<>`) yozilishi shart — bo'sh bo'lsa ham: `Bufer<>` ✅, `Bufer` ❌.

* * *

## Shablonlarni ixtisoslashtirish (Template Specialization)

### 4.1. Nima uchun ixtisoslashtirish kerak?

Shablon umumiy holat uchun yoziladi, lekin ba'zan ma'lum bir tur uchun **butunlay boshqacha mantiq** kerak bo'ladi. Masalan, umumiy shablon sonlarni taqqoslaydi, lekin `const char*` (C-string) uchun `strcmp` ishlatish kerak — chunki ko'rsatkichlarni `>` bilan taqqoslash manzillarni taqqoslaydi, satr mazmunini emas.

Bunday hollarda shu muayyan tur uchun shablonning **maxsus versiyasini** yozish mumkin. Bu jarayon **Template Specialization** (Shablonni ixtisoslashtirish) deb ataladi.

### 4.2. To'liq ixtisoslashtirish (Full/Explicit Specialization)

To'liq ixtisoslashtirishda shablon parametrining **aniq bir qiymati** uchun alohida versiya yoziladi:
    
    
    #include <iostream>
    #include <cstring>
    using namespace std;
    
    // Umumiy shablon
    template <typename T>
    T kattasi(T a, T b) {
        return (a > b) ? a : b;
    }
    
    // const char* uchun to'liq ixtisoslashtirish
    template <>
    const char* kattasi<const char*>(const char* a, const char* b) {
        return (strcmp(a, b) > 0) ? a : b;
    }
    
    int main() {
        cout << kattasi(10, 20) << endl;              // 20 (umumiy shablon)
        cout << kattasi(3.14, 2.71) << endl;          // 3.14 (umumiy shablon)
        cout << kattasi("olma", "banan") << endl;     // olma (maxsus versiya)
        return 0;
    }

Sintaksisga e'tibor bering: `template <>` bo'sh burchakli qavslar — bu kompilyatorga "bu shablonning ixtisoslashtirilgan versiyasi" ekanligini bildiradi. `kattasi<const char*>` esa qaysi tur uchun ixtisoslashtirish qilinganini ko'rsatadi.

### 4.3. Qisman ixtisoslashtirish (Partial Specialization)

Qisman ixtisoslashtirish **faqat class shablonlari** uchun ishlaydi (funksiya shablonlari uchun emas). Bunda shablon parametrlarining faqat bir qismi aniqlanadi.

Misol — umumiy `Juftlik<K,V>` sinfining `V = bool` bo'lgan holati uchun maxsus versiya:
    
    
    #include <iostream>
    using namespace std;
    
    // Umumiy versiya
    template <typename K, typename V>
    class Juftlik {
    public:
        K kalit;
        V qiymat;
        void chiqar() {
            cout << kalit << " = " << qiymat << endl;
        }
    };
    
    // Qisman ixtisoslashtirish: V = bool bo'lganda
    template <typename K>
    class Juftlik<K, bool> {
    public:
        K kalit;
        bool qiymat;
        void chiqar() {
            cout << kalit << " = " << (qiymat ? "HA" : "YO'Q") << endl;
        }
    };
    
    int main() {
        Juftlik<string, int> yosh;
        yosh.kalit = "Ali";
        yosh.qiymat = 20;
        yosh.chiqar();  // Ali = 20
    
        Juftlik<string, bool> faol;
        faol.kalit = "Ali";
        faol.qiymat = true;
        faol.chiqar();  // Ali = HA  (maxsus versiya ishladi)
    
        return 0;
    }

### 4.4. Amaliy misol: `Printer<T>` sinfi

Quyidagi misolda turli tiplar uchun chop etish uslubini ixtisoslashtirish ko'rsatilgan:
    
    
    #include <iostream>
    #include <vector>
    using namespace std;
    
    // Umumiy shablon
    template <typename T>
    class Printer {
    public:
        static void chop(const T& qiymat) {
            cout << "[Umumiy] " << qiymat << endl;
        }
    };
    
    // string uchun ixtisoslashtirish
    template <>
    class Printer<string> {
    public:
        static void chop(const string& qiymat) {
            cout << "[Satr] \"" << qiymat << "\" (uzunlik: " << qiymat.size() << ")" << endl;
        }
    };
    
    // bool uchun ixtisoslashtirish
    template <>
    class Printer<bool> {
    public:
        static void chop(const bool& qiymat) {
            cout << "[Bool] " << (qiymat ? "TRUE" : "FALSE") << endl;
        }
    };
    
    int main() {
        Printer<int>::chop(42);              // [Umumiy] 42
        Printer<double>::chop(3.14);         // [Umumiy] 3.14
        Printer<string>::chop("Salom");      // [Satr] "Salom" (uzunlik: 5)
        Printer<bool>::chop(true);           // [Bool] TRUE
        return 0;
    }

* * *

# Shablonlar bilan ishlashda muhim qoidalar

### 5.1. Shablonlar va header fayllar — nima uchun `.h` da yozish kerak?

Oddiy sinf va funksiyalarni yozishda ko'pincha deklaratsiyani `.h` faylga, realizatsiyani esa `.cpp` faylga joylaymiz. Lekin **shablonlar bilan bu yondashuv ishlamaydi.**

Sababi: kompilyator shablondan aniq funksiya yoki sinf yaratish uchun **shablon ta 'rifining to'liq matnini** ko'rishi kerak. Agar ta'rif `.cpp` faylda bo'lsa, boshqa `.cpp` fayllar uni ko'ra olmaydi.

**To 'g'ri yondashuv:**
    
    
    // shablon.h — ta'rif to'liq shu yerda
    #ifndef SHABLON_H
    #define SHABLON_H
    
    template <typename T>
    class Quti {
        T qiymat;
    public:
        Quti(T q) : qiymat(q) {}
        T ochish() const { return qiymat; }
    };
    
    #endif

**Noto 'g'ri yondashuv (kompilyatsiya xatosi beradi):**
    
    
    // shablon.h
    template <typename T>
    class Quti {
        T qiymat;
    public:
        Quti(T q);
        T ochish() const;
    };
    
    // shablon.cpp — Boshqa fayllar bu ta'rifni ko'rmaydi!
    template <typename T>
    Quti<T>::Quti(T q) : qiymat(q) {}
    
    template <typename T>
    T Quti<T>::ochish() const { return qiymat; }

Bu C++ shablonlarining eng ko'p xato qilinadigan joylaridan biri. Qoida oddiy: **shablon kodi to 'liq header (**`**.h**`**) faylda yozilishi kerak.**

### 5.2. Kompilyatsiya modeli: Inclusion Model

Yuqoridagi qoida C++ ning **Inclusion Model** (Qo'shish modeli) deb ataladigan kompilyatsiya yondashuviga asoslanadi:

  1. Har bir `.cpp` fayl mustaqil ravishda kompilyatsiya qilinadi.



  2. Kompilyator `.cpp` fayldagi `#include` lar orqali header fayllarni o'qiydi.



  3. Shablon instantsiyalash faqat kompilyator shablon ta'rifini to'liq ko'rgan paytda amalga oshiriladi.



Shuning uchun shablon ta'rifini `.cpp` faylda qoldirish — kompilyatorning "ko'r" qolishiga olib keladi.

### 5.3. Eng ko'p uchraydigan xatolar va ularning yechimlari

**Xato 1: Shablon ta 'rifini **`**.cpp**`**faylga qo 'yish**

Yuqorida tushuntirilgandek, bu linker xatosiga olib keladi: "undefined reference to..." xabarini ko'rasiz. Yechim: barcha shablon kodini `.h` faylga ko'chiring.

**Xato 2: Tip nomuvofiqligi (Type mismatch)**
    
    
    template <typename T>
    T qoshish(T a, T b) { return a + b; }
    
    qoshish(5, 2.5);  // XATO! T bir vaqtda int ham, double ham bo'la olmaydi

Yechim: `qoshish<double>(5, 2.5)` deb aniq tur ko'rsating yoki ikki parametrli shablon ishlating.

**Xato 3:**`**>**`**belgisining noto 'g'ri talqini**

Ichma-ich shablonlarda C++11 dan oldingi standardalarda `>>` belgisi siljitish operatori sifatida talqin qilinishi mumkin edi:
    
    
    vector<vector<int>> matritsa;   // C++11 da to'g'ri
    vector<vector<int> > matritsa;  // C++03 da bo'sh joy kerak edi

Zamonaviy kompilyatorlarda bu muammo hal qilingan, lekin eski kodlar bilan ishlashda bilish foydali.

### 5.4. `static` a'zolar shablon klasslarda

Shablon sinfda `static` a'zo e'lon qilinsa, **har bir instantsiya o 'zining alohida **`**static**`**nusxasiga** ega bo'ladi:
    
    
    template <typename T>
    class Hisoblagich {
    public:
        static int soni;
        Hisoblagich() { soni++; }
    };
    
    template <typename T>
    int Hisoblagich<T>::soni = 0;
    
    int main() {
        Hisoblagich<int> a, b, c;
        Hisoblagich<double> d, e;
    
        cout << "int soni: " << Hisoblagich<int>::soni << endl;     // 3
        cout << "double soni: " << Hisoblagich<double>::soni << endl; // 2
        return 0;
    }

`Hisoblagich<int>` va `Hisoblagich<double>` — bular alohida sinflar, shuning uchun ularning `soni` o'zgaruvchilari ham alohida.

### 5.5. `typedef` va `using` bilan shablon turlarini soddalashtirish

Shablon turlari ko'pincha uzun va o'qishga qiyin bo'ladi. `typedef` va `using` (C++11) yordamida ularni soddalashtirish mumkin:
    
    
    // C++03 usuli — typedef
    typedef vector<int> IntVektor;
    typedef pair<string, int> YoshJuftlik;
    
    // C++11 usuli — using (afzalroq, chunki shablonlar bilan ham ishlaydi)
    using IntVektor = vector<int>;
    using YoshJuftlik = pair<string, int>;
    
    // Shablon alias (faqat using bilan mumkin!)
    template <typename T>
    using Juftliklar = vector<pair<string, T>>;
    
    int main() {
        IntVektor sonlar = {1, 2, 3};
        Juftliklar<int> yoshlar = {{"Ali", 20}, {"Vali", 22}};
        return 0;
    }

`using` ning `typedef` dan afzalligi shundaki, `using` bilan **shablon aliaslar** ham yaratish mumkin, `typedef` bilan esa bu imkonsiz.

* * *

## STL bilan bog'liqlik

### 6.1. STL nima va u shablonlarga qanday asoslangan?

**STL (Standard Template Library)** — C++ standart kutubxonasining asosiy qismi bo'lib, u **to 'liq shablonlar asosida** qurilgan. STL dagi har bir konteyner, iterator va algoritm — bular aslida shablon sinf yoki shablon funksiyalardir.

STL ning uchta asosiy tarkibiy qismi:

  * **Konteynerlar (Containers):** `vector<T>`, `list<T>`, `map<K,V>`, `set<T>` — bular class shablonlari.



  * **Algoritmlar (Algorithms):** `sort()`, `find()`, `count()` — bular funksiya shablonlari.



  * **Iteratorlar (Iterators):** Konteyner elementlarini ko'rib chiqish uchun umumlashtirilgan ko'rsatkichlar.



### 6.2. STL konteynerlari — class shablonlariga misollar

Quyidagi STL konteynerlari aslida bizning o'rgangan class shablonlarimizning professional versiyalaridir:
    
    
    #include <iostream>
    #include <vector>
    #include <map>
    #include <utility> // pair uchun
    using namespace std;
    
    int main() {
        // vector<T> — dinamik massiv shabloni
        vector<int> sonlar = {5, 3, 8, 1, 9};
        vector<string> ismlar = {"Ali", "Vali", "Sami"};
    
        // map<K, V> — kalit-qiymat juftligi shabloni
        map<string, int> yoshlar;
        yoshlar["Ali"] = 20;
        yoshlar["Vali"] = 22;
    
        // pair<T1, T2> — ikki qiymatli juftlik shabloni
        pair<string, double> talaba = make_pair("Aziz", 4.5);
        cout << talaba.first << ": " << talaba.second << endl;
    
        return 0;
    }

### 6.3. STL algoritmlari — funksiya shablonlariga misollar

STL algoritmlari ham shablonlar asosida ishlaydi. Ular har qanday konteyner va har qanday tur bilan ishlash qobiliyatiga ega:
    
    
    #include <iostream>
    #include <vector>
    #include <algorithm>
    using namespace std;
    
    int main() {
        vector<int> sonlar = {5, 3, 8, 1, 9, 2};
    
        // sort — funksiya shabloni
        sort(sonlar.begin(), sonlar.end());
        // Natija: 1 2 3 5 8 9
    
        // find — funksiya shabloni
        auto natija = find(sonlar.begin(), sonlar.end(), 8);
        if (natija != sonlar.end()) {
            cout << "8 topildi!" << endl;
        }
    
        // count — funksiya shabloni
        vector<string> mevalar = {"olma", "banan", "olma", "anor"};
        int soni = count(mevalar.begin(), mevalar.end(), "olma");
        cout << "Olma soni: " << soni << endl; // 2
    
        return 0;
    }

### 6.4. O'z shablon klassimizni STL uslubida yozish

Endi biz STL dagi `vector` ga o'xshash soddalashtirilgan dinamik massivni o'zimiz yozamiz:
    
    
    #include <iostream>
    using namespace std;
    
    template <typename T>
    class MiniVector {
        T* data;
        int hajm;     // joriy elementlar soni
        int sigim;    // ajratilgan xotira sig'imi
    
        void kengaytirish() {
            sigim *= 2;
            T* yangi = new T[sigim];
            for (int i = 0; i < hajm; i++) {
                yangi[i] = data[i];
            }
            delete[] data;
            data = yangi;
        }
    
    public:
        MiniVector() : hajm(0), sigim(4) {
            data = new T[sigim];
        }
    
        ~MiniVector() {
            delete[] data;
        }
    
        void push_back(const T& element) {
            if (hajm >= sigim) kengaytirish();
            data[hajm++] = element;
        }
    
        T& operator[](int index) {
            return data[index];
        }
    
        int size() const { return hajm; }
    
        void chiqar() const {
            cout << "[";
            for (int i = 0; i < hajm; i++) {
                cout << data[i];
                if (i < hajm - 1) cout << ", ";
            }
            cout << "]" << endl;
        }
    };
    
    int main() {
        MiniVector<int> sonlar;
        sonlar.push_back(10);
        sonlar.push_back(20);
        sonlar.push_back(30);
        sonlar.push_back(40);
        sonlar.push_back(50);  // sig'im avtomatik kengayadi
        sonlar.chiqar();       // [10, 20, 30, 40, 50]
    
        MiniVector<string> ismlar;
        ismlar.push_back("Ali");
        ismlar.push_back("Vali");
        ismlar.chiqar();       // [Ali, Vali]
    
        return 0;
    }

* * *

## Amaliy loyiha

### 7.1. `Stack<T>` — universal stek klassi

Stek — bu LIFO (Last In, First Out — Oxirgi kirgan birinchi chiqadi) tamoyili asosida ishlaydigan ma'lumotlar tuzilmasi. Keling, uni shablon sinf sifatida yozamiz:
    
    
    #include <iostream>
    #include <string>
    using namespace std;
    
    template <typename T, int MaxHajm = 100>
    class Stack {
        T elementlar[MaxHajm];
        int tepa;  // stekning eng ustki elementi indeksi
    
    public:
        Stack() : tepa(-1) {}
    
        bool boshmi() const {
            return tepa == -1;
        }
    
        bool tolganmi() const {
            return tepa == MaxHajm - 1;
        }
    
        void push(const T& element) {
            if (tolganmi()) {
                cout << "Xato: Stek to'lgan!" << endl;
                return;
            }
            elementlar[++tepa] = element;
        }
    
        void pop() {
            if (boshmi()) {
                cout << "Xato: Stek bo'sh!" << endl;
                return;
            }
            tepa--;
        }
    
        T top() const {
            if (boshmi()) {
                cout << "Xato: Stek bo'sh!" << endl;
                return T(); // default qiymat
            }
            return elementlar[tepa];
        }
    
        int hajm() const {
            return tepa + 1;
        }
    
        void chiqar() const {
            cout << "Stek (" << hajm() << " ta): ";
            for (int i = tepa; i >= 0; i--) {
                cout << elementlar[i];
                if (i > 0) cout << " | ";
            }
            cout << endl;
        }
    };
    
    int main() {
        cout << "=== int Stek ===" << endl;
        Stack<int, 5> sonStek;
        sonStek.push(10);
        sonStek.push(20);
        sonStek.push(30);
        sonStek.chiqar();      // Stek (3 ta): 30 | 20 | 10
        cout << "Tepa: " << sonStek.top() << endl;  // 30
        sonStek.pop();
        sonStek.chiqar();      // Stek (2 ta): 20 | 10
    
        cout << "\n=== string Stek ===" << endl;
        Stack<string> satrStek;
        satrStek.push("Salom");
        satrStek.push("Dunyo");
        satrStek.push("C++");
        satrStek.chiqar();     // Stek (3 ta): C++ | Dunyo | Salom
    
        return 0;
    }

### 7.2. `Calculator<T>` — universal kalkulyator

Turli sonli turlar bilan ishlaydigan kalkulyator sinfi:
    
    
    #include <iostream>
    #include <cmath>
    using namespace std;
    
    template <typename T>
    class Calculator {
        T natija;
    
    public:
        Calculator() : natija(T()) {}
        Calculator(T boshlangich) : natija(boshlangich) {}
    
        Calculator& qoshish(T qiymat) {
            natija += qiymat;
            return *this;  // zanjirli chaqiruv uchun
        }
    
        Calculator& ayirish(T qiymat) {
            natija -= qiymat;
            return *this;
        }
    
        Calculator& kopaytirish(T qiymat) {
            natija *= qiymat;
            return *this;
        }
    
        Calculator& bolish(T qiymat) {
            if (qiymat == T()) {
                cout << "Xato: Nolga bo'lish mumkin emas!" << endl;
                return *this;
            }
            natija /= qiymat;
            return *this;
        }
    
        T olish() const {
            return natija;
        }
    
        void tozalash() {
            natija = T();
        }
    
        void chiqar() const {
            cout << "Natija: " << natija << endl;
        }
    };
    
    int main() {
        // int kalkulyator
        Calculator<int> intCalc(100);
        intCalc.qoshish(50).ayirish(30).kopaytirish(2);
        intCalc.chiqar();  // Natija: 240
    
        // double kalkulyator
        Calculator<double> dblCalc(0);
        dblCalc.qoshish(10.5).kopaytirish(3).ayirish(1.5);
        dblCalc.chiqar();  // Natija: 30
    
        // Nolga bo'lishni tekshirish
        dblCalc.bolish(0);  // Xato: Nolga bo'lish mumkin emas!
    
        return 0;
    }

Bu loyihada **zanjirli chaqiruv** (method chaining) usuli qo'llangan: `qoshish(50).ayirish(30).kopaytirish(2)` — bu har bir metod `*this` ga reference qaytargani uchun ishlaydi.

* * *

## Xulosa va tavsiyalar

### 8.1. Shablonlar qachon ishlatilishi kerak, qachon kerak emas

**Ishlating:**

  * Bir xil algoritmni turli ma'lumot turlari uchun yozishingiz kerak bo'lganda.



  * Ma'lumotlar tuzilmalari (stek, navbat, bog'langan ro'yxat) yaratayotganda.



  * Kutubxona yoki qayta ishlatiladigan komponentlar yozayotganda.



**Ishlatmang:**

  * Faqat bitta tur bilan ishlash kerak bo'lganda (ortiqcha murakkablik).



  * Xato xabarlarini tushunish qiyin bo'lib qolganda (shablon xatolari juda uzun bo'lishi mumkin).



  * Kompilyatsiya vaqti muhim bo'lganda (ko'p shablonlar kompilyatsiyani sekinlashtiradi).



### 8.2. Funksiya vs Class shablonlari — qiyosiy jadval

**Xususiyat**| **Funksiya shabloni**| **Class shabloni**  
---|---|---  
  
**Nima uchun?**|  Bitta funksiyani umumlashtirish| Butun sinfni umumlashtirish  
  
**Tip aniqlash**|  Avtomatik (argument deduction)| Aniq ko'rsatish kerak (C++17 dan oldin)  
  
**Qisman ixtisoslashtirish**|  Mumkin emas| Mumkin  
  
**Default argumentlar**|  C++11 dan boshlab| Doim mavjud  
  
**Misol (STL)**| `sort()`, `find()`, `swap()`| `vector<T>`, `map<K,V>`, `stack<T>`  
  
### 8.3. Eng ko'p yo'l qo'yiladigan xatolar

  1. **Shablon kodini**`**.cpp**`**faylga qo 'yish** — linker xatosi kelib chiqadi.



  2. **Tip nomuvofiqligini e 'tiborsiz qoldirish** — `shablon(int, double)` kabi chaqiruvlar xato beradi.



  3. **Default argument bo 'lsa ham **`**< >**`**qavslarni unutish** — `Bufer standart;` emas, `Bufer<> standart;` to'g'ri.



  4. **Shablon xato xabarlaridan cho 'chish** — ularni oxiridan o'qish va "required from here" qatorini topish foydali.



  5. `**static**`**a 'zolarning har bir instantsiyada alohida ekanini unutish** — `Sinf<int>::soni` va `Sinf<double>::soni` bular ikki xil o'zgaruvchi.



### 8.4. Mustaqil mashqlar

**1-mashq (oson):** `minimum` va `maximum` shablonlarini yozing. Ularni `int`, `double`, `char` va `string` turlari bilan sinab ko'ring.

**2-mashq (o 'rta):** `Massiv<T, N>` shablon sinfini yarating. Unda `qoshish()`, `olish(index)`, `hajm()` va `chiqar()` metodlari bo'lsin. Non-type parametr `N` massiv sig'imini belgilasin.

**3-mashq (murakkab):** `Dictionary<K, V>` shablon sinfini yarating — bu kalit-qiymat juftliklari to'plamidir. Unda `qoshish(kalit, qiymat)`, `qidirish(kalit)`, `ochirish(kalit)` va `chiqar()` metodlarini amalga oshiring.

**4-mashq (qo 'shimcha):** `Printer<T>` sinfini `vector<T>` uchun qisman ixtisoslashtirib, vektor elementlarini chiroyli formatda chop etadigan versiyasini yozing.


\newpage

![](https://www.notion.so/icons/shield_green.svg)

# Xatoliklar bilan ishlash. try, catch, throw. Standart va Custom xatolik turlari.

C++ dasturlash tilida **xatoliklar bilan ishlash (exception handling)** — bu dastur ijrosi davomida kutilmagan holatlar yuzaga kelganida dasturning to'xtab qolishi yoki noto'g'ri natija berishining oldini olish uchun mo'ljallangan mexanizmdir. Bu mexanizm `try`, `catch` va `throw` kalit so'zlari orqali amalga oshiriladi. Xatoliklarni to'g'ri boshqarish zamonaviy dasturlashning ajralmas qismi bo'lib, ishonchli va barqaror dasturlar yaratishning asosiy shartidir.

* * *

# 1-bob. Xatoliklar bilan ishlashga kirish

## 1.1. Muammo: dasturda xatoliklar nima uchun yuzaga keladi?

Dastur yozish jarayonida dasturchi barcha vaziyatlarni oldindan ko'ra olmasligi tabiiy holdir. Dastur foydalanuvchi bilan, fayl tizimi bilan, tarmoq bilan va boshqa tashqi resurslar bilan ishlaydi — bu resurslarning har biri kutilmagan holatlarga olib kelishi mumkin.

Xatoliklarning eng ko'p uchraydigan turlari:

  * **Foydalanuvchi xatoligi:** Noto'g'ri ma'lumot kiritish (masalan, son o'rniga harf kiritish, manfiy yosh qiymati berish).



  * **Mantiqiy xatolik:** Nolga bo'lish, massiv chegarasidan chiqish, manfiy sondan ildiz olish.



  * **Resurs xatoligi:** Fayl topilmasligi, xotira yetishmasligi, tarmoq uzilishi.



  * **Tizim xatoligi:** Operatsion tizim tomonidan qaytariladigan xatolar.



## 1.2. An'anaviy yondashuv va uning kamchiliklari

C++ da xatoliklarni boshqarishning exception mexanizmidan oldingi an'anaviy usuli — **qaytarish kodlari (return codes)** orqali ishlash edi. Har bir funksiya muvaffaqiyatli bo'lsa `0`, xato bo'lsa boshqa qiymat qaytarardi:
    
    
    #include <iostream>
    using namespace std;
    
    int bolish(int a, int b, double &natija) {
        if (b == 0) {
            return -1;  // Xato kodi: nolga bo'lish
        }
        natija = (double)a / b;
        return 0;  // Muvaffaqiyat
    }
    
    int main() {
        double natija;
        int kod = bolish(10, 0, natija);
    
        if (kod == -1) {
            cout << "Xato: nolga bo'lib bo'lmaydi!" << endl;
        } else {
            cout << "Natija: " << natija << endl;
        }
    
        return 0;
    }

Bu yondashuv ishlaydi, lekin bir qator jiddiy kamchiliklarga ega:

  * **Kodni o 'qish qiyinlashadi:** Har bir funksiya chaqiruvidan keyin xato kodni tekshirish zarur — bu asosiy mantiqni "ifloslashtiradi".



  * **Xatoni e 'tiborsiz qoldirish oson:** Dasturchi `if` tekshiruvini yozishni unutishi mumkin va xato hech qanday ogohlantirushsiz e'tibordan chetda qoladi.



  * **Konstruktorlarda ishlamaydi:** Konstruktor hech narsa qaytarmaydi, shuning uchun qaytarish kodi usuli konstruktorlarda qo'llab bo'lmaydi.



  * **Chuqur chaqiruv zanjirlarida noqulay:** Agar funksiya A funksiya B ni, B esa C ni chaqirsa va xato C da yuzaga kelsa, xato kodi A gacha bosqichma-bosqich uzatilishi kerak.



## 1.3. Exception mexanizmi — zamonaviy yechim

C++ ning exception (istisno) mexanizmi yuqoridagi barcha muammolarni hal qiladi. U uchta kalit so'zga asoslanadi:

  * `**throw**` — xatolik sodir bo'lganda istisno "otish" (tashlash).



  * `**try**` — xatolik yuzaga kelishi mumkin bo'lgan kodni "kuzatish".



  * `**catch**` — otilgan istisnoni "ushlash" va qayta ishlash.



Bu mexanizmning eng muhim xususiyati shundaki, u **asosiy dastur mantiqini xatolarni qayta ishlash mantiqidan ajratib qo 'yadi**. Dasturchi asosiy kodda faqat "nima qilish kerak" haqida fikrlaydi, xatolarni esa alohida blokda boshqaradi.

## 1.4. Exception mexanizmining ishlash tamoyili

Exception mexanizmi quyidagi ketma-ketlikda ishlaydi:

  1. Dastur `try` bloki ichidagi kodni bajarishni boshlaydi.



  2. Agar xato yuzaga kelmasa — `catch` bloki o'tkazib yuboriladi va dastur odatdagidek davom etadi.



  3. Agar xato yuzaga kelsa — `throw` operatori istisno obyektini "otadi".



  4. Dastur ijrosi darhol to'xtatiladi va mos `catch` bloki qidiriladi.



  5. Mos `catch` topilsa — undagi kod bajariladi.



  6. Mos `catch` topilmasa — dastur `std::terminate()` funksiyasi orqali to'xtatiladi.



Bu jarayonni hayotiy misolga o'xshatish mumkin: siz restoranda ovqat buyurtma qilasiz (`try`). Agar oshpaz ovqatni kuydirsa, u buni ofitsiantga bildiradi (`throw`). Ofitsiant esa sizga kechirim so'rab, boshqa taom taklif qiladi (`catch`). Agar hech kim muammoni hal qila olmasa — restoran yopiladi (`terminate`).

* * *

# 2-bob. `try`, `catch`, `throw` operatorlari

## 2.1. Asosiy sintaksis

Exception mexanizmining umumiy sintaksisi quyidagicha:
    
    
    try {
        // Xato yuzaga kelishi mumkin bo'lgan kod
        // Agar xatolik bo'lsa — throw bilan istisno otiladi
        throw qiymat;  // istisno otish
    }
    catch (tur1 o'zgaruvchi1) {
        // tur1 tipidagi istisnoni qayta ishlash
    }
    catch (tur2 o'zgaruvchi2) {
        // tur2 tipidagi istisnoni qayta ishlash
    }
    catch (...) {
        // Har qanday turdagi istisnoni ushlash (universal catch)
    }

Bu yerda:

  * `try` bloki — xato yuzaga kelishi mumkin bo'lgan kodni o'rab turadi.



  * `throw` — istisnoni "otadi" (istisno har qanday turdagi qiymat bo'lishi mumkin).



  * `catch` bloki — otilgan istisnoni turga qarab ushlaydi va qayta ishlaydi.



## 2.2. `throw` operatori — istisnoni otish

`throw` operatori istalgan turdagi qiymatni istisno sifatida otishi mumkin: `int`, `double`, `string`, `const char*`, yoki maxsus sinf obyektini.
    
    
    throw 404;                     // int tipidagi istisno
    throw 3.14;                    // double tipidagi istisno
    throw "Fayl topilmadi";        // const char* tipidagi istisno
    throw string("Xato yuz berdi"); // string tipidagi istisno

`throw` bajarilib, istisno otilgandan keyin dastur ijrosi darhol to'xtatiladi — `throw` dan keyingi qatorlar bajarilmaydi. Boshqaruv eng yaqin mos `catch` blokiga o'tadi.
    
    
    void funksiya() {
        cout << "1-qadam" << endl;
        throw "Xatolik!";          // Istisno otildi
        cout << "2-qadam" << endl;  // Bu HECH QACHON bajarilmaydi!
    }

## 2.3. `try` bloki — kuzatish hududi

`try` bloki ichiga xato yuzaga kelishi ehtimoli bo'lgan kodni yozamiz. Bu blok kompilyatorga shunday deydi: "Shu kod ichida istisno otilishi mumkin, tayyor tur."
    
    
    try {
        int son;
        cout << "Son kiriting: ";
        cin >> son;
    
        if (son < 0) {
            throw string("Manfiy son kiritildi!");
        }
        if (son == 0) {
            throw 0;  // int tipidagi istisno
        }
    
        cout << "Siz kiritgan son: " << son << endl;
    }

**Muhim qoidalar:**

  * `try` bloki yolg'iz bo'la olmaydi — undan keyin kamida bitta `catch` bloki bo'lishi shart.



  * `try` bloklari ichma-ich joylashtirilishi mumkin (nested try).



  * `try` bloki ichida chaqirilgan har qanday funksiya ham istisno otishi mumkin — u `try` bloki tomonidan kuzatiladi.



## 2.4. `catch` bloki — istisnoni ushlash

`catch` bloki `try` blokidan otilgan istisnoni ushlaydi. Har bir `catch` bloki faqat **bitta muayyan turdagi** istisnoni ushlash uchun mo'ljallangan:
    
    
    try {
        // ...
    }
    catch (int xatoKodi) {
        cout << "Butun sonli xato: " << xatoKodi << endl;
    }
    catch (const string &xabar) {
        cout << "Satrli xato: " << xabar << endl;
    }
    catch (double qiymat) {
        cout << "Kasr sonli xato: " << qiymat << endl;
    }

Kompilyator otilgan istisnoning turini tekshiradi va **birinchi mos keluvchi** `catch` blokini ishga tushiradi. Qolgan `catch` bloklar o'tkazib yuboriladi.

## 2.5. Universal `catch(...)` — barcha istisnolarni ushlash

Ba'zan istisnoning aniq turini bilmasligingiz yoki barcha turdagi istisnolarni bitta joyda ushlashni xohlashingiz mumkin. Bunday holda **uch nuqta (ellipsis)** `...` ishlatiladi:
    
    
    try {
        // Har qanday xato bo'lishi mumkin
    }
    catch (...) {
        cout << "Noma'lum xatolik yuz berdi!" << endl;
    }

`catch(...)` har qanday turdagi istisnoni ushlaydi. U odatda `catch` bloklari ketma-ketligining **eng oxirida** qo'yiladi — agar oldingi `catch` bloklar istisnoni ushlay olmasa, bu blok "xavfsizlik to'ri" vazifasini bajaradi.

⚠️

Muhim: `catch(...)` blokida istisnoning qiymati yoki xabariga kirish imkoni yo'q — faqat "biror xatolik bo'ldi" degan umumiy ma'lumot olish mumkin.

## 2.6. Birinchi to'liq amaliy misol

Keling, barcha elementlarni birlashtirib, to'liq dastur yozamiz:
    
    
    #include <iostream>
    #include <string>
    using namespace std;
    
    double xavfsizBolish(int a, int b) {
        if (b == 0) {
            throw string("Xato: Nolga bo'lib bo'lmaydi!");
        }
        return (double)a / b;
    }
    
    int main() {
        int x, y;
    
        try {
            cout << "Birinchi sonni kiriting: ";
            cin >> x;
            cout << "Ikkinchi sonni kiriting: ";
            cin >> y;
    
            double natija = xavfsizBolish(x, y);
            cout << "Natija: " << natija << endl;
    
            // Manfiy natijani ham tekshiramiz
            if (natija < 0) {
                throw -1;  // int tipidagi istisno
            }
    
            cout << "Hisoblash muvaffaqiyatli!" << endl;
        }
        catch (const string &xabar) {
            cout << "[STRING XATO] " << xabar << endl;
        }
        catch (int kod) {
            cout << "[INT XATO] Xato kodi: " << kod << endl;
        }
        catch (...) {
            cout << "[NOMA'LUM XATO] Kutilmagan xatolik!" << endl;
        }
    
        cout << "Dastur davom etmoqda..." << endl;
        return 0;
    }

**Test 1:** `x = 10`, `y = 0` → `[STRING XATO] Xato: Nolga bo'lib bo'lmaydi!`

**Test 2:** `x = 10`, `y = -2` → `Natija: -5` → `[INT XATO] Xato kodi: -1`

**Test 3:** `x = 10`, `y = 3` → `Natija: 3.33333` → `Hisoblash muvaffaqiyatli!`

E'tibor bering: istisno yuzaga kelgan holatda ham dastur to'xtab qolmaydi — `catch` blokidan keyin "Dastur davom etmoqda..." xabari chiqadi. Bu exception mexanizmining eng muhim afzalligidir.

* * *

# Exception mexanizmining chuqurroq jihatlari

## 3.1. Istisnoning tarqalishi (Exception Propagation)

Agar funksiya ichida otilgan istisno shu funksiyada ushlanmasa, u **chaqiruvchi funksiyaga** qaytariladi. Bu jarayon mos `catch` bloki topilguncha yoki `main()` funksiyasigacha davom etadi.
    
    
    #include <iostream>
    #include <string>
    using namespace std;
    
    void uchinchiFunksiya() {
        cout << "3-funksiya ishlayapti..." << endl;
        throw string("Uchinchi funksiyada xatolik!");  // Istisno otildi
        cout << "Bu qator bajarilmaydi" << endl;
    }
    
    void ikkinchiFunksiya() {
        cout << "2-funksiya ishlayapti..." << endl;
        uchinchiFunksiya();  // Istisnoni ushlamaydi — yuqoriga uzatiladi
        cout << "Bu qator ham bajarilmaydi" << endl;
    }
    
    void birinchiFunksiya() {
        cout << "1-funksiya ishlayapti..." << endl;
        ikkinchiFunksiya();  // Istisnoni ushlamaydi — yana yuqoriga
        cout << "Bu qator ham bajarilmaydi" << endl;
    }
    
    int main() {
        try {
            birinchiFunksiya();  // Shu yerda ushlanadi
        }
        catch (const string &xato) {
            cout << "[USHLANDI] " << xato << endl;
        }
    
        return 0;
    }

**Natija:**
    
    
    1-funksiya ishlayapti...
    2-funksiya ishlayapti...
    3-funksiya ishlayapti...
    [USHLANDI] Uchinchi funksiyada xatolik!

Istisno uchinchi funksiyadan `main()` dagi `catch` blokigacha "ko'tarilib" keldi — oradagi ikkinchi va birinchi funksiyalardagi qolgan kodlar bajarilmadi.

## 3.2. Istisnoni qayta otish (Re-throwing)

Ba'zida `catch` blokida istisnoni qisman qayta ishlab, keyin uni **yuqoridagi chaqiruvchiga qayta otish** kerak bo'ladi. Buning uchun `throw;` (parametrsiz) operatori ishlatiladi:
    
    
    #include <iostream>
    using namespace std;
    
    void funksiya() {
        try {
            throw "Xatolik yuz berdi";
        }
        catch (const char* xato) {
            cout << "[funksiya ichida] Xato qayd etildi: " << xato << endl;
            // Log yozildi, endi istisnoni yuqoriga qayta otamiz
            throw;  // Xuddi shu istisnoni qayta otish
        }
    }
    
    int main() {
        try {
            funksiya();
        }
        catch (const char* xato) {
            cout << "[main da] Xato ushlandi: " << xato << endl;
        }
    
        return 0;
    }

**Natija:**
    
    
    [funksiya ichida] Xato qayd etildi: Xatolik yuz berdi
    [main da] Xato ushlandi: Xatolik yuz berdi

Bu yondashuv ayniqsa **logging** (xatolarni qayd qilish) da juda foydali: har bir daraja xatoni qayd etadi va yuqoriga uzatadi.

## 3.3. Ichma-ich `try-catch` bloklari (Nested try-catch)

`try-catch` bloklarini bir-birining ichiga joylashtirish mumkin. Bu murakkab dasturlarda turli darajadagi xatolarni turli joylarda boshqarish imkonini beradi:
    
    
    #include <iostream>
    using namespace std;
    
    int main() {
        try {
            cout << "Tashqi try bloki" << endl;
    
            try {
                cout << "Ichki try bloki" << endl;
                throw 42;  // int istisno
            }
            catch (int x) {
                cout << "Ichki catch: " << x << " ushlandi" << endl;
                throw "Yangi xatolik";  // Yangi istisno otish
            }
    
            cout << "Bu bajarilmaydi" << endl;
        }
        catch (const char* xato) {
            cout << "Tashqi catch: " << xato << endl;
        }
    
        return 0;
    }

**Natija:**
    
    
    Tashqi try bloki
    Ichki try bloki
    Ichki catch: 42 ushlandi
    Tashqi catch: Yangi xatolik

## 3.4. Stack Unwinding (Stek bo'shatilishi)

Istisno otilganda, dastur `throw` nuqtasidan `catch` blokigacha bo'lgan barcha lokal o'zgaruvchilarning **destruktorlarini avtomatik chaqiradi**. Bu jarayon **Stack Unwinding** (Stek bo'shatilishi) deb ataladi.
    
    
    #include <iostream>
    using namespace std;
    
    class Resurs {
        string nomi;
    public:
        Resurs(string n) : nomi(n) {
            cout << "Resurs yaratildi: " << nomi << endl;
        }
        ~Resurs() {
            cout << "Resurs yo'q qilindi: " << nomi << endl;
        }
    };
    
    void xatoliFunksiya() {
        Resurs r1("Birinchi");
        Resurs r2("Ikkinchi");
        throw "Xatolik!";          // Shu yerda istisno otiladi
        Resurs r3("Uchinchi");     // Bu yaratilmaydi
    }
    
    int main() {
        try {
            xatoliFunksiya();
        }
        catch (const char* xato) {
            cout << "Xato ushlandi: " << xato << endl;
        }
    
        return 0;
    }

**Natija:**
    
    
    Resurs yaratildi: Birinchi
    Resurs yaratildi: Ikkinchi
    Resurs yo'q qilindi: Ikkinchi
    Resurs yo'q qilindi: Birinchi
    Xato ushlandi: Xatolik!

E'tibor bering: istisno otilganida `r2` va `r1` destruktorlari teskari tartibda (LIFO) chaqirildi. Bu C++ ning muhim kafolatidir — Stack Unwinding resurslarning to'g'ri bo'shatilishini ta'minlaydi.

💡

Muhim: Stack Unwinding faqat destruktorlari bor obyektlar uchun ishlaydi. `new` bilan ajratilgan xotira avtomatik bo'shatilmaydi — shuning uchun smart pointerlardan foydalanish tavsiya etiladi.

* * *

# Standart xatolik turlari (`<stdexcept>`)

## 4.1. C++ standart xatolik ierarxiyasi

C++ standart kutubxonasi tayyor xatolik sinflarining butun bir ierarxiyasini taqdim etadi. Ularning hammasi `<stdexcept>` va `<exception>` header fayllarida joylashgan. Ierarxiyaning ildizi — `std::exception` sinfidir:
    
    
    std::exception
    ├── std::logic_error
    │   ├── std::invalid_argument
    │   ├── std::domain_error
    │   ├── std::length_error
    │   └── std::out_of_range
    ├── std::runtime_error
    │   ├── std::range_error
    │   ├── std::overflow_error
    │   └── std::underflow_error
    └── std::bad_alloc  (xotira yetishmasligi)

Bu ierarxiya ikki asosiy guruhga bo'linadi:

  * `**logic_error**` — dasturchi xatolari, ya'ni kod mantiqidagi kamchiliklar tufayli yuzaga keladigan xatolar. Nazariy jihatdan ularni oldini olish mumkin.



  * `**runtime_error**` — dastur ishlash jarayonida yuzaga keladigan, oldindan bashorat qilib bo'lmaydigan xatolar.



## 4.2. `std::exception` — ildiz sinf

Barcha standart istisno sinflarining otasi `std::exception` sinfidir. Uning eng muhim metodi `what()` bo'lib, u xatolik haqidagi matnli xabarni qaytaradi:
    
    
    #include <iostream>
    #include <exception>
    using namespace std;
    
    int main() {
        try {
            throw exception();  // Eng oddiy istisno
        }
        catch (const exception &e) {
            cout << "Xato: " << e.what() << endl;
        }
    
        return 0;
    }

`what()` metodi `virtual` bo'lgani uchun, hosila sinflar uni qayta aniqlab, o'ziga xos xabar berishi mumkin. Bu polimorfizmning amaliy qo'llanilishidir.

## 4.3. `std::logic_error` guruhi

Bu guruh dastur mantiqidagi xatolarni ifodalaydi:
    
    
    #include <iostream>
    #include <stdexcept>
    #include <vector>
    using namespace std;
    
    // 1. invalid_argument — noto'g'ri argument berilganda
    void yoshniTekshir(int yosh) {
        if (yosh < 0 || yosh > 150) {
            throw invalid_argument("Yosh 0 dan 150 gacha bo'lishi kerak!");
        }
        cout << "Yosh qabul qilindi: " << yosh << endl;
    }
    
    // 2. out_of_range — indeks chegaradan chiqqanda
    void elementniOl(const vector<int> &v, int index) {
        if (index < 0 || index >= (int)v.size()) {
            throw out_of_range("Indeks chegaradan chiqdi: " + to_string(index));
        }
        cout << "Element: " << v[index] << endl;
    }
    
    // 3. domain_error — matematik domain xatosi
    double ildizHisoblash(double son) {
        if (son < 0) {
            throw domain_error("Manfiy sondan ildiz olish mumkin emas!");
        }
        return sqrt(son);
    }
    
    int main() {
        // Test 1: invalid_argument
        try {
            yoshniTekshir(-5);
        }
        catch (const invalid_argument &e) {
            cout << "[invalid_argument] " << e.what() << endl;
        }
    
        // Test 2: out_of_range
        try {
            vector<int> sonlar = {10, 20, 30};
            elementniOl(sonlar, 10);
        }
        catch (const out_of_range &e) {
            cout << "[out_of_range] " << e.what() << endl;
        }
    
        // Test 3: domain_error
        try {
            cout << ildizHisoblash(-25) << endl;
        }
        catch (const domain_error &e) {
            cout << "[domain_error] " << e.what() << endl;
        }
    
        return 0;
    }

**Natija:**
    
    
    [invalid_argument] Yosh 0 dan 150 gacha bo'lishi kerak!
    [out_of_range] Indeks chegaradan chiqdi: 10
    [domain_error] Manfiy sondan ildiz olish mumkin emas!

## 4.4. `std::runtime_error` guruhi

Bu guruh dastur ishlash vaqtidagi kutilmagan holatlarni ifodalaydi:
    
    
    #include <iostream>
    #include <stdexcept>
    #include <climits>
    using namespace std;
    
    // overflow_error — qiymat sig'imdan oshganda
    int xavfsizKopaytirish(int a, int b) {
        if (a != 0 && b != 0) {
            if (a > INT_MAX / b) {
                throw overflow_error(
                    "Overflow: " + to_string(a) + " * " + to_string(b) +
                    " natijasi int sig'imidan oshadi!"
                );
            }
        }
        return a * b;
    }
    
    // runtime_error — umumiy runtime xatosi
    string faylOqish(const string &faylNomi) {
        // Simulyatsiya: fayl topilmasa
        if (faylNomi == "mavjud_emas.txt") {
            throw runtime_error("Fayl topilmadi: " + faylNomi);
        }
        return "Fayl mazmuni...";
    }
    
    int main() {
        // Test 1: overflow_error
        try {
            int natija = xavfsizKopaytirish(100000, 100000);
            cout << "Natija: " << natija << endl;
        }
        catch (const overflow_error &e) {
            cout << "[overflow_error] " << e.what() << endl;
        }
    
        // Test 2: runtime_error
        try {
            string mazmun = faylOqish("mavjud_emas.txt");
            cout << mazmun << endl;
        }
        catch (const runtime_error &e) {
            cout << "[runtime_error] " << e.what() << endl;
        }
    
        return 0;
    }

## 4.5. Polimorf ushlash — `catch(const exception &e)`

Barcha standart istisnolar `std::exception` dan meros olgani uchun, ularning hammasini **bitta**`**catch**`**bloki** bilan ushlash mumkin:
    
    
    try {
        // Har qanday standart istisno otilishi mumkin
    }
    catch (const exception &e) {
        cout << "Xato: " << e.what() << endl;
    }

Lekin aniqroq xatolarni oldin, umumiyroqlarini keyin ushlash tavsiya etiladi:
    
    
    try {
        // ...
    }
    catch (const out_of_range &e) {
        // Eng aniq — birinchi
        cout << "Indeks xatosi: " << e.what() << endl;
    }
    catch (const logic_error &e) {
        // O'rtacha umumiy
        cout << "Mantiq xatosi: " << e.what() << endl;
    }
    catch (const exception &e) {
        // Eng umumiy — oxirgi
        cout << "Umumiy xato: " << e.what() << endl;
    }

**Muhim qoida:** `catch` bloklari yuqoridan pastga qarab tekshiriladi. Agar umumiy `catch(const exception &e)` birinchi qo'yilsa, u barcha istisnolarni ushlab oladi va pastdagi aniqroq `catch` bloklari **hech qachon ishlamaydi**. Shuning uchun har doim aniqdan umumiyga qarab joylashtiriladi.

* * *

# Custom (maxsus) xatolik sinflari

## 5.1. Nima uchun maxsus xatolik sinfi kerak?

Standart istisnolar ko'p holatlar uchun yetarli. Lekin murakkab dasturlarda sizga o'z loyihangizga xos xatolik turlari kerak bo'ladi. Masalan:

  * Bank tizimida: `BalansYetarliEmas`, `HisobTopilmadi`, `LimitOshdi`



  * Onlayn do'konda: `MahsulotYoq`, `TolovXatosi`, `YetkazibBerishXatosi`



  * Talabalar tizimida: `TalabaBaholari`, `KursTopilmadi`



Maxsus xatolik sinflari orqali siz:

  * Xatoga qo'shimcha ma'lumotlar (xato kodi, vaqt, manba) biriktira olasiz.



  * Xato turlarini aniq farqlash va har biriga alohida munosabat bildirish imkoniga ega bo'lasiz.



  * Kodni o'quvchanligi va sifatini oshirasiz.



## 5.2. `std::exception` dan meros olib maxsus sinf yaratish

Maxsus xatolik sinfi yaratishning eng to'g'ri usuli — `std::exception` yoki uning hosila sinflaridan meros olishdir. Bunda `what()` virtual metodini qayta aniqlash kerak:
    
    
    #include <iostream>
    #include <exception>
    #include <string>
    using namespace std;
    
    class FaylXatosi : public exception {
        string xabar;
    public:
        FaylXatosi(const string &faylNomi)
            : xabar("Fayl ochishda xatolik: " + faylNomi) {}
    
        // what() metodini qayta aniqlash
        const char* what() const noexcept override {
            return xabar.c_str();
        }
    };
    
    int main() {
        try {
            throw FaylXatosi("ma'lumotlar.csv");
        }
        catch (const FaylXatosi &e) {
            cout << e.what() << endl;
        }
    
        return 0;
    }

**Natija:** `Fayl ochishda xatolik: ma'lumotlar.csv`

`what()` metodi deklaratsiyasidagi `noexcept` kalit so'zi kompilyatorga bu metod ichida hech qanday istisno otilmasligini kafolatlaydi. `override` esa biz ota sinfdagi virtual metodni qayta yozayotganimizni aniq bildiradi.

## 5.3. Qo'shimcha ma'lumotli xatolik sinfi

Maxsus xatolik sinflari oddiy xabardan tashqari qo'shimcha ma'lumotlar saqlashi mumkin:
    
    
    #include <iostream>
    #include <exception>
    #include <string>
    #include <ctime>
    using namespace std;
    
    class DasturXatosi : public exception {
        string xabar;
        int xatoKodi;
        string manba;      // Qaysi funksiyada yuz berdi
        string vaqt;       // Qachon yuz berdi
    
    public:
        DasturXatosi(const string &msg, int kod, const string &src)
            : xabar(msg), xatoKodi(kod), manba(src) {
            // Joriy vaqtni saqlash
            time_t hozir = time(nullptr);
            vaqt = string(ctime(&hozir));
            vaqt.pop_back();  // oxiridagi '\n' ni olib tashlash
        }
    
        const char* what() const noexcept override {
            return xabar.c_str();
        }
    
        int kodniOl() const { return xatoKodi; }
        string manbaniOl() const { return manba; }
        string vaqtniOl() const { return vaqt; }
    
        void toliqMalumot() const {
            cout << "====== XATOLIK HISOBOTI ======" << endl;
            cout << "Xabar:    " << xabar << endl;
            cout << "Kod:      " << xatoKodi << endl;
            cout << "Manba:    " << manba << endl;
            cout << "Vaqt:     " << vaqt << endl;
            cout << "==============================" << endl;
        }
    };
    
    void faylniOchish(const string &nom) {
        // Simulyatsiya
        throw DasturXatosi(
            "Fayl topilmadi: " + nom,
            404,
            "faylniOchish()"
        );
    }
    
    int main() {
        try {
            faylniOchish("hisobot.pdf");
        }
        catch (const DasturXatosi &e) {
            e.toliqMalumot();
        }
    
        return 0;
    }

**Natija:**
    
    
    ====== XATOLIK HISOBOTI ======
    Xabar:    Fayl topilmadi: hisobot.pdf
    Kod:      404
    Manba:    faylniOchish()
    Vaqt:     Mon Apr 06 12:30:15 2026
    ==============================

* * *

# Eng yaxshi amaliyotlar va muhim qoidalar

## 6.1. `noexcept` spetsifikatori (C++11)

`noexcept` kalit so'zi funksiyaning hech qanday istisno otmasligini kafolatlaydi. Agar `noexcept` funksiya ichidan istisno otilsa, dastur darhol `std::terminate()` bilan to'xtatiladi — hech qanday `catch` istisnoni ushlamaydi.
    
    
    // Bu funksiya hech qachon istisno otmaydi
    void xavfsizFunksiya() noexcept {
        // Faqat xavfsiz amallar
        int x = 5 + 3;
    }
    
    // Shartli noexcept — shart bajarilsa istisno otmaydi
    template <typename T>
    void almashtiruv(T &a, T &b) noexcept(noexcept(T(a))) {
        T temp = a;
        a = b;
        b = temp;
    }

**Qachon ishlatish kerak:**

  * Destruktorlar — har doim `noexcept` bo'lishi kerak (default holatda shunday).



  * Move konstruktor va move assignment operator.



  * `swap` funksiyalari.



  * Oddiy getter va setter metodlar.



## 6.2. Istisnolarni reference bilan ushlash

Istisnolarni har doim **const reference** (`const &`) bilan ushlash tavsiya etiladi:
    
    
    // ✅ TO'G'RI — const reference bilan
    catch (const exception &e) {
        cout << e.what() << endl;
    }
    
    // ❌ NOTO'G'RI — qiymat bo'yicha (nusxa ko'chirish)
    catch (exception e) {
        cout << e.what() << endl;  // Slicing muammosi!
    }

Agar istisnoni qiymat bo'yicha (reference siz) ushlasangiz, **object slicing** muammosi yuzaga keladi: hosila sinf obyekti asosiy sinf obyektiga aylanib, maxsus ma'lumotlar yo'qoladi.

## 6.3. Destruktorda istisno otish — taqiqlangan

Destruktor ichida istisno otish juda xavfli va deyarli barcha hollarda taqiqlangan:
    
    
    class XavfliSinf {
    public:
        ~XavfliSinf() {
            // ❌ HECH QACHON bunday qilmang!
            // throw "Destruktorda xatolik";
        }
    };

**Sababi:** Stack Unwinding jarayonida destruktorlar chaqiriladi. Agar shu paytda destruktor ichidan yana istisno otilsa, C++ ikki istisnoni bir vaqtda boshqara olmaydi va `std::terminate()` chaqiriladi — dastur favqulodda to'xtatiladi.

## 6.4. Xatoliklarni ushlash tartibi

`catch` bloklari har doim **aniqdan umumiyga** tartibda joylashtirilishi kerak:
    
    
    // ✅ TO'G'RI tartib:
    try { /* ... */ }
    catch (const out_of_range &e) { /* eng aniq */ }
    catch (const logic_error &e) { /* o'rtacha */ }
    catch (const exception &e) { /* umumiy */ }
    catch (...) { /* har qanday */ }
    
    // ❌ NOTO'G'RI tartib:
    try { /* ... */ }
    catch (const exception &e) { /* Bu hammani ushlaydi! */ }
    catch (const out_of_range &e) { /* Bu hech qachon ishlamaydi */ }

## 6.5. Exception va RAII printsipi

**RAII (Resource Acquisition Is Initialization)** — C++ da resurslarni boshqarishning oltin qoidasi. Uning mohiyati: resurs (xotira, fayl, tarmoq ulanish) obyekt yaratilganda olinadi va obyekt yo'q qilinganda (destruktorda) avtomatik bo'shatiladi.

Exception mexanizmi bilan RAII ideal juftlik tashkil qiladi, chunki Stack Unwinding destruktorlarni avtomatik chaqiradi:
    
    
    #include <iostream>
    #include <fstream>
    #include <stdexcept>
    using namespace std;
    
    class FaylBoshqaruvchi {
        ofstream fayl;
        string faylNomi;
    public:
        FaylBoshqaruvchi(const string &nom) : faylNomi(nom) {
            fayl.open(nom);
            if (!fayl.is_open()) {
                throw runtime_error("Faylni ochib bo'lmadi: " + nom);
            }
            cout << "Fayl ochildi: " << nom << endl;
        }
    
        void yozish(const string &matn) {
            if (!fayl.is_open()) {
                throw runtime_error("Fayl ochiq emas!");
            }
            fayl << matn;
        }
    
        ~FaylBoshqaruvchi() {
            if (fayl.is_open()) {
                fayl.close();
                cout << "Fayl yopildi: " << faylNomi << endl;
            }
        }
    };
    
    int main() {
        try {
            FaylBoshqaruvchi fb("test.txt");
            fb.yozish("Salom dunyo!");
            throw runtime_error("Kutilmagan xatolik!");
            // fb destruktori avtomatik chaqiriladi — fayl yopiladi
        }
        catch (const exception &e) {
            cout << "Xato: " << e.what() << endl;
        }
    
        return 0;
    }

**Natija:**
    
    
    Fayl ochildi: test.txt
    Fayl yopildi: test.txt
    Xato: Kutilmagan xatolik!

Istisno otilgan bo'lsa ham fayl avtomatik yopildi — RAII printsipi bunga kafolat beradi.

* * *

# 7-bob. Xulosa va tavsiyalar

## 7.1. Qachon exception ishlatish kerak, qachon kerak emas?

**Ishlating:**

  * Funksiya o'z vazifasini bajara olmagan holatlarda (fayl ochilmadi, tarmoq uzildi).



  * Konstruktorda xatolik yuz berganda (qaytarish kodi ishlatib bo'lmaydi).



  * Chuqur chaqiruv zanjirlarida xatoni yuqoriga uzatish kerak bo'lganda.



**Ishlatmang:**

  * Oddiy boshqaruv oqimi uchun (masalan, tsikldan chiqish uchun exception otmang).



  * Kutilgan va normal holatlar uchun (masalan, foydalanuvchi "Bekor qilish" tugmasini bosishi xatolik emas).



  * Juda tez-tez chaqiriladigan kodda (exception mexanizmi oddiy `if` dan sekinroq).



## 7.2. Qiyosiy jadval

**Xususiyat**| **Qaytarish kodlari**| **Exception mexanizmi**  
---|---|---  
  
**Kodni o 'qilishi**| Pastroq (har joyda if tekshiruv)| Yuqori (asosiy mantiq toza)  
  
**Konstruktorda ishlashi**|  Mumkin emas| To'liq ishlaydi  
  
**Xatoni e 'tiborsiz qoldirish**| Oson (if yozishni unutish)| Qiyin (ushlanmasa dastur to'xtaydi)  
  
**Tezlik (normal holatda)**|  Tez| Tez (xato bo'lmaganda qo'shimcha sarf yo'q)  
  
**Tezlik (xato holatda)**|  Tez| Sekinroq (stack unwinding)  
  
**Chuqur zanjirda**|  Noqulay (bosqichma-bosqich)| Qulay (avtomatik tarqalish)  
  
## 7.3. Eng ko'p yo'l qo'yiladigan xatolar

  1. **Istisnoni qiymat bo 'yicha ushlash** — `catch(exception e)` o'rniga `catch(const exception &e)` ishlating. Aks holda object slicing muammosi yuzaga keladi.



  2. **Destruktorda istisno otish** — bu dasturning favqulodda to'xtatilishiga olib keladi. Destruktorlar doim `noexcept` bo'lishi kerak.



  3. `**catch**`**bloklarini noto 'g'ri tartibda joylashtirish** — umumiy `catch(const exception &e)` ni birinchi qo'ysangiz, aniqroq `catch` bloklar ishlamay qoladi.



  4. **Exception mexanizmini haddan tashqari ko 'p ishlatish** — oddiy boshqaruv oqimi uchun `if-else` yetarli, exception faqat haqiqiy xatoliklar uchun.



  5. **Ushlangan istisnoni e 'tiborsiz qoldirish** — bo'sh `catch` bloki yozish eng yomon amaliyotdir.



## 7.4. Mustaqil mashqlar

**1-mashq (oson):** Foydalanuvchidan ikkita son qabul qilib, birinchisini ikkinchisiga bo'ladigan dastur yozing. Nolga bo'lishda `invalid_argument`, manfiy son kiritilsa `domain_error` otilsin.

**2-mashq (o 'rta):** `Massiv` sinfi yarating. `operator[]` metodida indeks chegaradan chiqsa `out_of_range` istisnosi otilsin. Salbiy indeks berilsa `invalid_argument` otilsin.

**3-mashq (murakkab):** Onlayn do'kon tizimi uchun xatolik ierarxiyasi yarating: `DokonXatosi` (ildiz), `MahsulotXatosi` (mahsulot topilmadi, mahsulot tugadi), `TolovXatosi` (karta rad etildi, balans yetarli emas), `YetkazishXatosi` (manzil noto'g'ri). Har bir sinf `what()` va qo'shimcha ma'lumot metodlariga ega bo'lsin.

**4-mashq (qo 'shimcha):** 7-bobdagi Bank tizimini kengaytiring: hisoblar ro'yxati (`vector<BankHisobi>`), hisoblar o'rtasida pul o'tkazish (`otkazish()` funksiyasi), va `HisobTopilmadi` istisnosi bilan ishlash.


\newpage

![](https://www.notion.so/icons/telescope_green.svg)

# Nomlar fazosi (Namespace). Loyiha arxitekturasi (.h va .cpp). Kodni modullarga ajratish.

C++ dasturlash tilida loyiha kattalashgan sayin, barcha kodni bitta faylga yozish usuli o'z samaradorligini yo'qota boshlaydi. Kodni mantiqiy bo'laklarga — **modullarga** ajratish zamonaviy dasturlashning eng muhim tamoyillaridan biridir. Bu jarayon C++ da asosan **sarlavha fayllari (.h)** va **manba fayllari (.cpp)** orqali amalga oshiriladi. Shuningdek, turli modullar bir-biri bilan to'qnashmasligi uchun **nomlar fazosi (namespace)** mexanizmi qo'llaniladi. Ushbu qo'llanmada biz kodni modullarga ajratish, loyiha arxitekturasi va nomlar fazosi tushunchalarini batafsil ko'rib chiqamiz.

* * *

# 1-bob. Nima uchun kodni bo'lish kerak?

## 1.1. Muammo: hamma narsa bitta faylda

Tasavvur qiling, sizda katta bir kutubxona bor. Agar hamma kitoblar bitta katta zalda aralash yotgan bo'lsa, kerakli kitobni topish azobga aylanadi. Dasturlashda ham xuddi shunday: agar barcha kodlarni — funksiyalar, o'zgaruvchilar, sinflar — faqat bitta `main.cpp` faylga yozsak, loyiha kattalashgan sayin uni boshqarish, xatosini topish va yangilash deyarli imkonsiz bo'lib qoladi.

Bitta faylda barcha kodni saqlashning kamchiliklari:

  * **O 'qish qiyinligi:** Minglab qatorlik faylda kerakli funksiyani topish vaqt talab qiladi.



  * **Jamoaviy ishlash muammosi:** Bir nechta dasturchi bitta faylda bir vaqtda ishlasa, doimo to'qnashuvlar (merge conflict) yuzaga keladi.



  * **Qayta foydalanish imkonsizligi:** Bir loyiha uchun yozilgan foydali funksiyalarni boshqa loyihada ishlatish qiyinlashadi.



  * **Kompilyatsiya sekinligi:** Bitta belgini o'zgartirsangiz ham, butun fayl qaytadan kompilyatsiya qilinadi.



## 1.2. Modullarga ajratish nima?

**Modullarga ajratish (Modularization)** — bu dasturni mantiqiy bo'laklarga (fayllarga) bo'lib chiqishdir. Har bir modul o'ziga tegishli vazifani bajaradi va boshqa modullar bilan aniq belgilangan interfeys orqali aloqa qiladi.

Bu yondashuvning afzalliklari:

  * **Tartib va tuzilma:** Har bir fayl aniq bir vazifaga javob beradi.



  * **Oson xato topish:** Xato qaysi modulda ekanligini tezda aniqlash mumkin.



  * **Jamoaviy ishlash:** Har bir dasturchi o'z modulida mustaqil ishlaydi.



  * **Qayta foydalanish:** Yozilgan modulni boshqa loyihalarda to'g'ridan-to'g'ri ishlatish mumkin.



  * **Tez kompilyatsiya:** Faqat o'zgartirilgan fayl qayta kompilyatsiya qilinadi.



## 1.3. C++ da modullashtirish tizimi

C++ tilida modullashtirish asosan ikki turdagi fayllar orqali amalga oshiriladi:

**Fayl turi**| **Kengaytmasi**| **O 'xshatma**| **Vazifasi**  
---|---|---|---  
  
Sarlavha fayli (Header)| `.h` yoki `.hpp`| Kitob mundarijasi| **Deklaratsiya** — nima borligini e'lon qilish  
  
Manba fayli (Source)| `.cpp`| Kitob matni| **Realizatsiya** — qanday ishlashini yozish  
  
**Deklaratsiya (Declaration)** — bu kompilyatorga “shunday funksiya/sinf bor” deb xabar berish. Funksiyaning nomi, parametrlari va qaytarish turi ko'rsatiladi, lekin uning ichki mantiqi yozilmaydi.

**Realizatsiya (Definition/Implementation)** — bu deklaratsiya qilingan funksiya yoki sinfning ichki mantiqini, ya'ni “qanday ishlashini” to'liq yozish.

* * *

# 2-bob. Sarlavha va manba fayllari

## 2.1. Sarlavha fayli (.h) — “Nima bor?”

Sarlavha fayli — bu modulning **tashqi ko 'rinishi (interfeysi)** dir. U boshqa fayllarga “menda shunday funksiyalar va sinflar bor, ulardan foydalanishingiz mumkin” deb xabar beradi.

Sarlavha faylida quyidagilar yoziladi:

  * Funksiya prototiplari (deklaratsiyalari).



  * Sinf deklaratsiyalari (maydonlar va metod prototiplari).



  * Konstantalar va makroslar.



  * Tip aliaslar (`typedef`, `using`).



Sarlavha faylida **yozilmaydigan** narsalar:

  * Funksiya tanasi (realizatsiyasi).



  * O'zgaruvchi yaratish (`int x = 5;` kabi).



## 2.2. Manba fayli (.cpp) — “Qanday ishlaydi?”

Manba fayli — bu sarlavha faylida va'da berilgan funksiya va metodlarning **ichki mantiqini** o'z ichiga oladi. Bu faylda deklaratsiya qilingan narsalarning amalda qanday ishlashi yoziladi.

Manba faylida quyidagilar yoziladi:

  * O'zining sarlavha faylini ulash (`#include "fayl.h"`).



  * Kerakli standart kutubxonalarni ulash.



  * Funksiya va metod tanalarini (realizatsiyasini) yozish.



## 2.3. Birinchi amaliy misol: Matematik amallar moduli

Keling, oddiy kalkulyator funksiyalarini alohida modullarga ajratamiz. Loyihamiz 3 ta fayldan iborat bo'ladi.

**1-qadam:**`**math_utils.h**`**— funksiyalar deklaratsiyasi:**
    
    
    #pragma once  // Bu fayl faqat bir marta o'qilishini ta'minlaydi
    
    // Faqat funksiyalarning "shaklini" yozamiz — tanasi yo'q
    int qoshish(int a, int b);
    int ayirish(int a, int b);
    int kopaytirish(int a, int b);
    double bolish(int a, int b);

**2-qadam:**`**math_utils.cpp**`**— funksiyalar realizatsiyasi:**
    
    
    #include "math_utils.h"  // O'zining sarlavha faylini ulash shart!
    #include <stdexcept>      // Xatoliklar uchun
    
    // Funksiyalarning qanday ishlashini yozamiz
    int qoshish(int a, int b) {
        return a + b;
    }
    
    int ayirish(int a, int b) {
        return a - b;
    }
    
    int kopaytirish(int a, int b) {
        return a * b;
    }
    
    double bolish(int a, int b) {
        if (b == 0) {
            throw std::invalid_argument("Nolga bo'lib bo'lmaydi!");
        }
        return static_cast<double>(a) / b;
    }

**3-qadam:**`**main.cpp**`**— asosiy dastur:**
    
    
    #include <iostream>
    #include "math_utils.h"  // O'zimiz yaratgan modulni ulaymiz
    
    int main() {
        int x = 10, y = 5;
    
        std::cout << "Yig'indi: " << qoshish(x, y) << std::endl;      // 15
        std::cout << "Ayirma: " << ayirish(x, y) << std::endl;        // 5
        std::cout << "Ko'paytma: " << kopaytirish(x, y) << std::endl; // 50
        std::cout << "Bo'linma: " << bolish(x, y) << std::endl;       // 2.0
    
        return 0;
    }

## 2.4. `#include` direktivi — `< >` va `" "` farqi

C++ da ikki xil `#include` sintaksisi bor va ular o'rtasida muhim farq mavjud:
    
    
    #include <iostream>       // Standart kutubxona — tizim papkalaridan qidiradi
    #include "math_utils.h"   // O'zimiz yaratgan fayl — joriy papkadan qidiradi

  * **Burchakli qavslar**`**< >**` — kompilyatorning standart kutubxona papkalaridan qidiradi. Standart va uchinchi tomon kutubxonalari uchun ishlatiladi.



  * **Qo 'shtirnoqlar **`**" "**` — avval joriy papkadan, keyin standart papkalardan qidiradi. O'zimiz yaratgan fayllar uchun ishlatiladi.



## 2.5. Kompilyatsiya jarayoni: `.h` va `.cpp` qanday bog'lanadi?

C++ dasturi kompilyatsiya qilinayotganda quyidagi bosqichlar bajariladi:

  1. **Preprocessor (oldindan ishlov berish):** `#include` direktivlari bajariladi — sarlavha fayllarining mazmuni manba fayliga ko'chiriladi.



  2. **Kompilyatsiya:** Har bir `.cpp` fayl alohida kompilyatsiya qilinib, **obyekt fayliga** (`.o` yoki `.obj`) aylantiriladi. `main.cpp` kompilyatsiya paytida faqat `math_utils.h` dagi deklaratsiyalarni ko'radi — funksiyalarning borligini biladi, lekin tanasini bilmaydi.



  3. **Linking (bog 'lash):** Linker barcha obyekt fayllarni birlashtiradi. U `main.cpp` da chaqirilgan `qoshish()` funksiyasining amalda qanday ishlashini `math_utils.o` faylidan topadi va ulaydi.



* * *

# 3-bob. Header Guard — sarlavha himoyasi

## 3.1. Muammo: takroriy ulash

Dasturlashda bitta sarlavha fayli boshqa bir necha fayllar ichida chaqirilishi mumkin. Agar biz hech qanday himoya ishlatmasak, kompilyator bir xil kodni qayta-qayta o'qiydi va “bu funksiya/sinf allaqachon aniqlangan” deb xato beradi.

Masalan, agar `A.h` fayli `B.h` ni ulasa, `main.cpp` esa ikkisini ham ulasa, `B.h` dagi kod ikki marta kiritiladi:
    
    
    // main.cpp
    #include "A.h"   // A.h ichida #include "B.h" bor
    #include "B.h"   // B.h yana bir marta kiritildi — XATO!

## 3.2. Klassik usul: `#ifndef`, `#define`, `#endif`

Bu usul **Header Guard** deb ataladi va uzoq yillar davomida standart himoya usuli bo'lib kelgan:
    
    
    // math_utils.h
    #ifndef MATH_UTILS_H    // Agar MATH_UTILS_H aniqlanMAGAN bo'lsa...
    #define MATH_UTILS_H    // ...uni aniqla va quyidagi kodni o'qi
    
    int qoshish(int a, int b);
    int ayirish(int a, int b);
    
    #endif                  // Shart tugadi

Bu mexanizm quyidagicha ishlaydi: fayl birinchi marta ulanganda `MATH_UTILS_H` nomi aniqlanmagan bo'ladi, shuning uchun `#ifndef` sharti bajariladi va kod o'qiladi. Ikkinchi marta ulanganda `MATH_UTILS_H` allaqachon aniqlangan, shuning uchun `#ifndef` sharti bajarilmaydi va kod o'tkazib yuboriladi.

## 3.3. Zamonaviy usul: `#pragma once`

`#pragma once` — bu Header Guard ning zamonaviy, sodda va eng ko'p qo'llaniladigan ko'rinishidir. U kompilyatorga “ushbu faylni butun loyiha davomida faqat bir marta o'qi” deb buyruq beradi:
    
    
    // math_utils.h
    #pragma once  // Shu birgina qator yetarli!
    
    int qoshish(int a, int b);
    int ayirish(int a, int b);

`**#pragma once**`**ning afzalliklari:**

  * Yozish **juda oddiy** — faqat bitta qator.



  * Nom to'qnashuvlari xavfi yo'q (klassik usulda `#ifndef` nomlari tasodifan bir xil bo'lib qolishi mumkin).



  * Ko'pchilik zamonaviy kompilyatorlar tomonidan qo'llab-quvvatlanadi (GCC, Clang, MSVC).



💡

Tavsiya: Bugungi kunda `#pragma once` standart amaliyotga aylangan. Barcha yangi loyihalarda uni ishlatish tavsiya etiladi.

## 3.4. Ikki usulni taqqoslash

**Xususiyat**| `**#ifndef / #define / #endif**`| `**#pragma once**`  
---|---|---  
  
Yozish| 3 ta qator kerak| Faqat 1 ta qator  
  
Nom to'qnashuvlari| Xavfi bor| Xavfi yo'q  
  
Standart| ✅ ISO C++ standarti| ⚠️ Rasmiy standart emas, lekin barcha kompilyatorlar qo'llaydi  
  
Tavsiya| Eski loyihalar uchun| Yangi loyihalar uchun  
  
* * *

# 4-bob. Sinflarni modullarga ajratish

## 4.1. Sinf deklaratsiyasi — sarlavha faylida (.h)

Sarlavha fayli sinfning **tashqi ko 'rinishi (interfeysi)** hisoblanadi. Unda sinfning qanday ma'lumotlari (maydonlari) va qanday qobiliyatlari (metodlari) borligi ko'rsatiladi, lekin metodlar qanday ishlashi yozilmaydi.

Tartib qoidasi:

  1. **Header Guard:** `#pragma once` — doim eng tepada.



  2. **Kutubxonalar:** Faqat sinf maydonlari uchun zarur bo'lgan kutubxonalar.



  3. **Sinf deklaratsiyasi:** `class SinfNomi { ... };`



  4. **Maydonlar:** Odatda `private` qismda.



  5. **Metod prototiplari:** Faqat ularning nomi, qaytarish turi va parametrlari. Tanasi yozilmaydi.



**Misol (**`**Talaba.h**`**):**
    
    
    #pragma once
    #include <string>
    
    class Talaba {
    private:
        // 1. Maydonlar (Attributes)
        std::string ism;
        double gpa;
    
    public:
        // 2. Konstruktor prototipi
        Talaba(std::string ism_k, double gpa_k);
    
        // 3. Metodlar prototiplari (Tanasi yo'q!)
        void malumotniChiqar();
        bool stipendiyaOladimi();
        std::string ismniOl() const;
        double gpaniOl() const;
    };

## 4.2. Sinf realizatsiyasi — manba faylida (.cpp)

Bu yerda `.h` faylida deklaratsiya qilingan metodlarning ichki mantiqi yoziladi. Har bir metod oldidan `SinfNomi::` operatorini qo'shish shart — bu kompilyatorga “bu metod aynan shu sinfga tegishli” deb aytish uchun kerak.

**Misol (**`**Talaba.cpp**`**):**
    
    
    #include "Talaba.h"   // O'zining sarlavha faylini ulash shart!
    #include <iostream>
    
    // Konstruktorni amalga oshirish
    Talaba::Talaba(std::string ism_k, double gpa_k) {
        ism = ism_k;
        gpa = gpa_k;
    }
    
    // Metodlarni amalga oshirish
    void Talaba::malumotniChiqar() {
        std::cout << "Talaba: " << ism << ", GPA: " << gpa << std::endl;
    }
    
    bool Talaba::stipendiyaOladimi() {
        return gpa >= 4.0;
    }
    
    std::string Talaba::ismniOl() const {
        return ism;
    }
    
    double Talaba::gpaniOl() const {
        return gpa;
    }

**Nima uchun**`**SinfNomi::**`**kerak?** Chunki `.cpp` fayli ichida bir nechta sinflarning metodlari bo'lishi mumkin. Agar `::` operatorisiz yozilsa, kompilyator buni oddiy funksiya deb tushunadi, sinf metodi deb emas.

## 4.3. Sinfdan foydalanish — `main.cpp`
    
    
    #include <iostream>
    #include "Talaba.h"  // Talaba sinfi interfeysini ulaymiz
    
    int main() {
        Talaba t1("Ali Valiyev", 3.8);
        Talaba t2("Sami Rahimov", 4.2);
    
        t1.malumotniChiqar();  // Talaba: Ali Valiyev, GPA: 3.8
        t2.malumotniChiqar();  // Talaba: Sami Rahimov, GPA: 4.2
    
        if (t2.stipendiyaOladimi()) {
            std::cout << t2.ismniOl() << " stipendiya oladi!" << std::endl;
        }
    
        return 0;
    }

## 4.4. Loyiha fayllari tuzilishi

Yaxshi tashkil etilgan loyiha quyidagicha ko'rinishga ega bo'ladi:
    
    
    Loyiha/
    ├── include/          # Sarlavha fayllari
    │   ├── Talaba.h
    │   ├── Kurs.h
    │   └── math_utils.h
    ├── src/              # Manba fayllari
    │   ├── main.cpp
    │   ├── Talaba.cpp
    │   ├── Kurs.cpp
    │   └── math_utils.cpp
    └── README.md

Katta loyihalarda sarlavha fayllarini `include/` papkasiga, manba fayllarini `src/` papkasiga ajratish keng tarqalgan amaliyotdir.

* * *

# 5-bob. Nomlar fazosi (Namespace)

## 5.1. Muammo: nomlar to'qnashuvi

Tasavvur qiling, bitta guruhda ikkita “Ali” ismli talaba bor. Agar o'qituvchi “Ali, doskaga chiq!” desa, ikkalasi ham hayron bo'ladi. Ularni ajratish uchun familiyadan foydalaniladi: “Valiyev Ali” yoki “G'aniyev Ali”.

Dasturlashda ham loyiha kattalashganda turli kutubxonalar va modullarda bir xil nomli funksiyalar yoki sinflar uchrab qolishi mumkin. Masalan, ikkita alohida modulda `hisoblash()` funksiyasi bo'lishi mumkin. **Namespace (Nomlar fazosi)** — bu funksiyalar, sinflar va o'zgaruvchilarni nomlangan guruhlar bo'yicha ajratish mexanizmidir.

## 5.2. Namespace yaratish sintaksisi
    
    
    namespace NomlarFazosi {
        // Bu yerda e'lon qilingan hamma narsa shu namespace ga tegishli
        int funksiya();
        class MeningSinfim { };
        int ozgaruvchi = 42;
    }

Namespace ichidagi elementlarga murojaat qilish uchun **Scope Resolution Operator (**`**::**`**)** ishlatiladi:
    
    
    NomlarFazosi::funksiya();
    NomlarFazosi::ozgaruvchi;

C++ da `std::cout` ni ishlatganimizda, aslida biz `std` (standard) nomlar fazosidagi `cout` ob'yektiga murojaat qilamiz.

## 5.3. Amaliy misol: bir xil nomli funksiyalar

Ikkita modulimiz bo'ladi: biri kvadratning yuzini, ikkinchisi doiraning yuzini hisoblaydi. Ikkalasi ham `hisoblash()` deb nomlanadi.

**1-qadam:**`**geometriya.h**`
    
    
    #pragma once
    
    namespace Kvadrat {
        double hisoblash(double tomon);
    }
    
    namespace Doira {
        double hisoblash(double radius);
    }

**2-qadam:**`**geometriya.cpp**`
    
    
    #include "geometriya.h"
    #include <cmath>  // M_PI va pow uchun
    
    namespace Kvadrat {
        double hisoblash(double tomon) {
            return tomon * tomon;
        }
    }
    
    namespace Doira {
        double hisoblash(double radius) {
            return M_PI * radius * radius;
        }
    }

**3-qadam:**`**main.cpp**`
    
    
    #include <iostream>
    #include "geometriya.h"
    
    int main() {
        double r = 5.0;
        double a = 4.0;
    
        // Namespace orqali aniq qaysi funksiya kerakligini ko'rsatamiz
        std::cout << "Kvadrat yuzi: " << Kvadrat::hisoblash(a) << std::endl;
        std::cout << "Doira yuzi: " << Doira::hisoblash(r) << std::endl;
    
        return 0;
    }

**Natija:**
    
    
    Kvadrat yuzi: 16
    Doira yuzi: 78.5398

`Kvadrat::hisoblash` va `Doira::hisoblash` — nomlar bir xil, lekin ular butunlay boshqa funksiyalar. Namespace ularni bir-biridan aniq ajratib turadi.

## 5.4. `using` direktivasi

Har safar `std::cout`, `std::endl` deb yozish noqulay bo'lishi mumkin. `using` direktivasi yordamida namespace ni “ochish” mumkin:
    
    
    // 1-usul: Butun namespace ni ochish (kichik dasturlar uchun)
    using namespace std;
    cout << "Salom" << endl;  // std:: kerak emas
    
    // 2-usul: Faqat kerakli elementni ochish (tavsiya etiladi)
    using std::cout;
    using std::endl;
    cout << "Salom" << endl;
    
    // 3-usul: Har safar to'liq yozish (eng xavfsiz)
    std::cout << "Salom" << std::endl;

⚠️

Muhim: `using namespace std;` ni sarlavha fayllarida (.h) ishlatish TAQIQLANADI! Chunki bu header ni ulagan barcha fayllarda nom to'qnashuvlarini keltirib chiqarishi mumkin. Sarlavha fayllarida har doim to'liq nom (`std::string`, `std::cout`) yozing. Manba fayllarida (.cpp) esa ehtiyotkorlik bilan ishlatish mumkin.

## 5.5. Ichma-ich namespace lar

Namespace lar bir-birining ichiga joylashtirilishi mumkin. Bu katta loyihalarda modullarni ierarxik tarzda tashkil qilishda foydali:
    
    
    namespace Loyiha {
        namespace Foydalanuvchi {
            class Admin {
                // ...
            };
    
            class Mehmon {
                // ...
            };
        }
    
        namespace MalumotlarBazasi {
            void ulanish();
            void yopish();
        }
    }
    
    // Foydalanish
    Loyiha::Foydalanuvchi::Admin admin;
    Loyiha::MalumotlarBazasi::ulanish();

C++17 da ichma-ich namespace larni qisqa yozish mumkin:
    
    
    // C++17 sintaksisi
    namespace Loyiha::Foydalanuvchi {
        class Admin { /* ... */ };
    }

Namespace — bu loyihani tartibga soluvchi “papka” tizimiga o'xshaydi. Fayl tizimida qanday qilib bir xil nomli rasmni turli papkalarda saqlash mumkin bo'lsa, kodda ham shunday.

## 5.6. Nomsiz namespace — fayl darajasidagi izolyatsiya

Agar namespace ga nom berilmasa, undagi elementlar faqat **shu fayl ichida** ko'rinadi. Bu C dagi `static` kalit so'zining zamonaviy alternatividir:
    
    
    // yordamchi.cpp
    namespace {
        // Bu funksiya faqat shu fayl ichida ishlatilishi mumkin
        int ichkiFunksiya() {
            return 42;
        }
    }
    
    void tashqiFunksiya() {
        int natija = ichkiFunksiya();  // Ishlaydi
    }
    
    // boshqa_fayl.cpp
    // ichkiFunksiya();  // XATO! Bu yerda ko'rinmaydi

Bu usul loyiha ichidagi yordamchi funksiyalarni boshqa modullardan yashirish uchun ishlatiladi.

* * *

# 6-bob. Amaliy loyiha — talabalar boshqaruv tizimi

Keling, barcha o'rgangan bilimlarimizni bitta loyihada qo'llaymiz. Loyihamiz uchta moduldan iborat bo'ladi: `Talaba`, `Kurs` va asosiy dastur. Barcha sinflar `Universitet` namespace ichida joylashadi.

`**Talaba.h**` — Talaba sinfi interfeysi:
    
    
    #pragma once
    #include <string>
    #include <iostream>
    
    namespace Universitet {
    
    class Talaba {
    private:
        std::string ism;
        int id;
        double gpa;
    
    public:
        Talaba(const std::string &ism, int id, double gpa);
    
        std::string ismniOl() const;
        int idniOl() const;
        double gpaniOl() const;
        void gpaniYangila(double yangiGpa);
        void malumotChiqar() const;
        bool alochiMi() const;
    };
    
    }  // namespace Universitet

`**Talaba.cpp**` — Talaba sinfi realizatsiyasi:
    
    
    #include "Talaba.h"
    
    namespace Universitet {
    
    Talaba::Talaba(const std::string &ism, int id, double gpa)
        : ism(ism), id(id), gpa(gpa) {}
    
    std::string Talaba::ismniOl() const { return ism; }
    int Talaba::idniOl() const { return id; }
    double Talaba::gpaniOl() const { return gpa; }
    
    void Talaba::gpaniYangila(double yangiGpa) {
        if (yangiGpa >= 0.0 && yangiGpa <= 4.0) {
            gpa = yangiGpa;
        }
    }
    
    void Talaba::malumotChiqar() const {
        std::cout << "ID: " << id << " | " << ism
                  << " | GPA: " << gpa
                  << (alochiMi() ? " (A'lochi)" : "") << std::endl;
    }
    
    bool Talaba::alochiMi() const {
        return gpa >= 3.5;
    }
    
    }  // namespace Universitet

`**Kurs.h**` — Kurs sinfi interfeysi:
    
    
    #pragma once
    #include <string>
    #include <vector>
    #include "Talaba.h"
    
    namespace Universitet {
    
    class Kurs {
    private:
        std::string nomi;
        int kredit;
        std::vector<Talaba*> talabalar;
    
    public:
        Kurs(const std::string &nomi, int kredit);
    
        void talabaQoshish(Talaba *t);
        void royxatChiqar() const;
        int talabalarSoni() const;
    };
    
    }  // namespace Universitet

`**Kurs.cpp**` — Kurs sinfi realizatsiyasi:
    
    
    #include "Kurs.h"
    
    namespace Universitet {
    
    Kurs::Kurs(const std::string &nomi, int kredit)
        : nomi(nomi), kredit(kredit) {}
    
    void Kurs::talabaQoshish(Talaba *t) {
        talabalar.push_back(t);
        std::cout << t->ismniOl() << " '" << nomi << "' kursiga qo'shildi" << std::endl;
    }
    
    void Kurs::royxatChiqar() const {
        std::cout << "\n=== " << nomi << " (" << kredit << " kredit) ===" << std::endl;
        std::cout << "Talabalar soni: " << talabalar.size() << std::endl;
        for (const auto *t : talabalar) {
            t->malumotChiqar();
        }
    }
    
    int Kurs::talabalarSoni() const { return talabalar.size(); }
    
    }  // namespace Universitet

`**main.cpp**` — asosiy dastur:
    
    
    #include <iostream>
    #include "Talaba.h"
    #include "Kurs.h"
    
    using Universitet::Talaba;
    using Universitet::Kurs;
    
    int main() {
        // Talabalar yaratish
        Talaba t1("Ali Valiyev", 101, 3.8);
        Talaba t2("Vali Karimov", 102, 3.5);
        Talaba t3("Sami Rahimov", 103, 4.0);
        Talaba t4("Nodira Aliyeva", 104, 3.9);
    
        // Kurslar yaratish
        Kurs dasturlash("C++ Dasturlash", 5);
        Kurs matematika("Oliy Matematika", 4);
    
        // Talabalarni kurslarga qo'shish
        std::cout << "=== TALABALAR QO'SHISH ===" << std::endl;
        dasturlash.talabaQoshish(&t1);
        dasturlash.talabaQoshish(&t2);
        dasturlash.talabaQoshish(&t3);
        matematika.talabaQoshish(&t1);
        matematika.talabaQoshish(&t4);
    
        // Kurs ro'yxatlarini chiqarish
        dasturlash.royxatChiqar();
        matematika.royxatChiqar();
    
        // GPA yangilash
        std::cout << "\n=== GPA YANGILASH ===" << std::endl;
        t2.gpaniYangila(3.7);
        std::cout << t2.ismniOl() << " ning yangi GPA si: " << t2.gpaniOl() << std::endl;
    
        return 0;
    }

**Natija:**
    
    
    === TALABALAR QO'SHISH ===
    Ali Valiyev 'C++ Dasturlash' kursiga qo'shildi
    Vali Karimov 'C++ Dasturlash' kursiga qo'shildi
    Sami Rahimov 'C++ Dasturlash' kursiga qo'shildi
    Ali Valiyev 'Oliy Matematika' kursiga qo'shildi
    Nodira Aliyeva 'Oliy Matematika' kursiga qo'shildi
    
    === C++ Dasturlash (5 kredit) ===
    Talabalar soni: 3
    ID: 101 | Ali Valiyev | GPA: 3.8 (A'lochi)
    ID: 102 | Vali Karimov | GPA: 3.5 (A'lochi)
    ID: 103 | Sami Rahimov | GPA: 4 (A'lochi)
    
    === Oliy Matematika (4 kredit) ===
    Talabalar soni: 2
    ID: 101 | Ali Valiyev | GPA: 3.8 (A'lochi)
    ID: 104 | Nodira Aliyeva | GPA: 3.9 (A'lochi)
    
    === GPA YANGILASH ===
    Vali Karimov ning yangi GPA si: 3.7

* * *

# 7-bob. Xulosa va tavsiyalar

## 7.1. Asosiy tushunchalar xulosa jadvali

**Tushuncha**| **Tavsifi**  
---|---  
  
**Sarlavha fayli (.h)**|  Deklaratsiya — "nima bor?" (interfeys)  
  
**Manba fayli (.cpp)**|  Realizatsiya — "qanday ishlaydi?" (ichki mantiq)  
  
`**#pragma once**`|  Sarlavha faylini takroriy ulanishdan himoya qilish  
  
`**#include <...>**`| Standart kutubxonalarni ulash  
  
`**#include "..."**`| O'z fayllarimizni ulash  
  
`**SinfNomi::**`| .cpp da metodning qaysi sinfga tegishliligini bildirish  
  
**Namespace**|  Nomlarni guruhlash, to'qnashuvlarni oldini olish  
  
`**::**`|  Scope Resolution Operator — sohani aniqlash  
  
`**using**`|  Namespace ni ochish / qisqartirish  
  
**Linker**|  Obyekt fayllarni birlashtirish, deklaratsiya va realizatsiyani bog'lash  
  
## 7.2. Eng ko'p yo'l qo'yiladigan xatolar

  1. **Sinf deklaratsiyasidan keyin nuqtali vergulni unutish** — `.h` faylida `class Talaba { ... }` dan keyin `};` qo'yishni ko'pincha unutishadi. Bu tushunarsiz kompilyatsiya xatolariga olib keladi.



  2. `**::**`**operatorini tashlab ketish** — `.cpp` faylida `void malumotniChiqar()` deb yozsangiz, bu oddiy funksiya bo'lib qoladi, sinf metodi emas. To'g'risi: `void Talaba::malumotniChiqar()`.



  3. **Maydonlarni**`**.cpp**`**da qayta e 'lon qilish** — ba'zi boshlovchilar metod ichida `std::string ism;` deb qayta yozishadi. Maydonlar allaqachon `.h` da e'lon qilingan — `.cpp` da ulardan shunchaki foydalanish kerak.



  4. `**#pragma once**`**ni unutish** — sarlavha fayli himoyasiz qolsa, takroriy ulash xatolariga olib keladi.



  5. `**.h**`**faylda**`**using namespace std;**`**yozish** — bu header ni ulagan barcha fayllarda nom to'qnashuvlarini keltirib chiqaradi. Sarlavha fayllarida doim `std::string`, `std::cout` deb to'liq yozing.



  6. **O 'zining header faylini **`**.cpp**`**da ulamaslik** — `Talaba.cpp` da `#include "Talaba.h"` yozmaslik xatolarga olib keladi.



## 7.3. Mustaqil mashqlar

**1-mashq (oson):** `string_utils.h` va `string_utils.cpp` moduli yarating. Unda `kattaHarfga()`, `kichikHarfga()`, `teskariQilish()` funksiyalari bo'lsin. `main.cpp` dan ularni chaqirib sinab ko'ring.

**2-mashq (o 'rta):** `Kitob` sinfini modullarga ajrating (`Kitob.h`, `Kitob.cpp`). Maydonlar: nomi, muallif, yili, narxi. Metodlar: malumotChiqar, narxniYangila, eskiMi (50 yildan eski bo'lsa true). Barchasini `Kutubxona` namespace ichiga joylashtiring.

**3-mashq (murakkab):** 6-bobdagi loyihaga `Oqituvchi` sinfini qo'shing (`Oqituvchi.h`, `Oqituvchi.cpp`). Har bir kursga o'qituvchi biriktirilsin. Barchasini `Universitet` namespace ichida tashkil qiling.

**4-mashq (qo 'shimcha):** Loyiha tuzilmasini professional ko'rinishga keltiring: sarlavha fayllarini `include/` papkasiga, manba fayllarini `src/` papkasiga ajrating. `CMakeLists.txt` fayli yordamida loyihani quring.


\newpage

![](https://www.notion.so/icons/construction-crane_green.svg)

# C++ da zamonaviy GUI yaratish. Qt va Windows Forms (C++/CLI)

C++ dasturlash tilida **grafik foydalanuvchi interfeysi (GUI)** yaratish — bu dasturiy ta'minotni foydalanuvchilarga qulay va vizual tarzda taqdim etishning asosiy usullaridan biridir. Zamonaviy operatsion tizimlar, mobil ilovalar va veb-xizmatlar — barchasi GUI orqali ishlaydi. Ushbu qo'llanmada biz C++ da GUI yaratishning ikki asosiy texnologiyasi — **Qt freymvorki** (asosiy fokus) va **Windows Forms (C++/CLI)** ni batafsil ko'rib chiqamiz.

* * *

# 1-bob. GUI dasturlashga kirish

## 1.1. GUI nima? CLI vs GUI farqi

**GUI (Graphical User Interface)** — bu foydalanuvchi dastur bilan oynalar, tugmalar, menyular va boshqa vizual elementlar orqali muloqot qiladigan interfeys turi. **CLI (Command Line Interface)** dan farqli o'laroq, GUI da foydalanuvchi buyruqlarni yoddan yozishi shart emas — u sichqoncha bilan tugmalarni bosadi, menyulardan tanlaydi va ma'lumotlarni maxsus maydonlarga kiritadi.

Har ikki interfeys turining o'z afzalliklari bor. CLI tez ishlaydi, avtomatlashtirish uchun qulay va kam resurs talab qiladi. GUI esa intuitiv, o'rganish oson va vizual ma'lumotlarni ko'rsatishda juda samarali. Zamonaviy dasturlashda ko'pchilik foydalanuvchilarga mo'ljallangan ilovalar GUI asosida quriladi.

## 1.2. C++ da GUI yaratish vositalari

C++ tilida GUI yaratish uchun bir nechta freymvork va kutubxonalar mavjud:

**Vosita**| **Platforma**| **Xususiyati**  
---|---|---  
  
**Qt**|  Windows, macOS, Linux, Mobile| Eng mashhur, kross-platform, boy ekotizim  
  
**wxWidgets**|  Windows, macOS, Linux| Native ko'rinish, bepul  
  
**GTK+**|  Linux (asosan), Windows| GNOME ish stoli asosi  
  
**FLTK**|  Windows, macOS, Linux| Juda yengil va tez  
  
**Windows Forms (C++/CLI)**|  Faqat Windows| .NET platformasi, faqat Microsoft  
  
**Dear ImGui**|  Barcha platformalar| O'yin va vositalar uchun (Immediate Mode)  
  
## 1.3. Nima uchun Qt eng mashhur tanlov?

Qt bir nechta muhim sabablarga ko'ra C++ GUI dasturlashda **standart de-fakto** hisoblanadi:

  * **Kross-platform:** Bitta kod bazasi bilan Windows, macOS, Linux, Android va iOS uchun ilova yaratish mumkin.



  * **Boy ekotizim:** GUI dan tashqari tarmoq, ma'lumotlar bazasi, multimedia, 3D grafika va boshqa modullar mavjud.



  * **Signal-Slot mexanizmi:** Ob'yektlar o'rtasidagi aloqani boshqarishning elegant va xavfsiz usuli.



  * **Qt Creator IDE:** Kuchli integratsiyalashgan dasturlash muhiti vizual interfeys dizayni bilan birga keladi.



  * **Katta jamoa:** Dunyodagi minglab kompaniyalar (Mercedes, LG, Bosch, AMD) Qt dan foydalanadi.



  * **Ikki litsenziya:** Ochiq kodli (GPLv3/LGPLv3) va tijorat litsenziyasi mavjud.



## 1.4. Windows Forms (C++/CLI) qisqacha tavsifi

Windows Forms — Microsoft ning .NET platformasi uchun mo'ljallangan GUI freymvorki. C++/CLI (Common Language Infrastructure) orqali ishlatiladi. U faqat Windows da ishlaydi va zamonaviy loyihalarda kamroq qo'llaniladi. Biz uni 10-bobda qisqacha ko'rib chiqamiz.

* * *

# 2-bob. Qt freymvorkiga kirish

## 2.1. Qt nima?

**Qt** ("kyut" deb o'qiladi) — bu 1991-yilda Norvegiyada Haavard Nord va Eirik Chambe-Eng tomonidan yaratilgan kross-platform dasturlash freymvorkidir. Hozirda Qt Group (Finlyandiya) tomonidan rivojlantirilmoqda.

Qt ning ikki asosiy versiyasi:

  * **Qt 5** — uzoq vaqt davomida standart bo'lgan barqaror versiya.



  * **Qt 6** — zamonaviy versiya (C++17 talab qiladi), yangilangan arxitektura va yaxshilangan ishlash tezligi.



## 2.2. Qt ning asosiy xususiyatlari

**Kross-platform:** Qt da yozilgan dastur turli operatsion tizimlarda qayta kompilyatsiya qilinib ishga tushiriladi. Bitta kod bazasi — ko'p platforma.

**Signal-Slot mexanizmi:** Qt ning eng muhim innovatsiyasi. Ob'yektlar o'rtasidagi aloqani boshqarishning xavfsiz va moslashuvchan usuli. Masalan, tugma bosilganda (`signal`) ma'lum bir funksiya (`slot`) avtomatik chaqiriladi.

**Meta-Object System:** Qt o'zining meta-ob'yekt tizimiga ega. Bu tizim C++ tiliga runtime da tip ma'lumotlarini olish (reflection), signal-slot mexanizmi va dinamik xususiyatlar kabi imkoniyatlarni qo'shadi.

## 2.3. Qt modullarining tuzilishi

Qt juda ko'p modullardan iborat. Eng muhimlari:

  * **Qt Core** — asosiy sinflar (`QObject`, `QString`, `QList`, hodisalar davri).



  * **Qt Widgets** — klassik GUI elementlari (tugma, matn maydoni, jadval).



  * **Qt GUI** — past darajadagi grafika (rendering, shriftlar, rasmlar).



  * **Qt Network** — tarmoq bilan ishlash (HTTP, TCP, UDP).



  * **Qt SQL** — ma'lumotlar bazasi bilan ishlash.



  * **Qt Multimedia** — audio va video.



  * **Qt Quick/QML** — deklarativ UI yaratish tili (zamonaviy mobil ilovalar uchun).



## 2.4. Qt o'rnatish

Qt ni o'rnatish uchun rasmiy saytdan ([qt.io](http://qt.io)) **Qt Online Installer** ni yuklab olish kerak. U o'z ichiga oladi:

  * **Qt Creator** — integratsiyalashgan dasturlash muhiti (IDE).



  * **Qt kutubxonalari** — kerakli versiya va modullar.



  * **qmake yoki CMake** — loyihani qurish (build) tizimlari.



  * **Qt Designer** — vizual interfeys yaratish vositasi.



Qt Creator da yangi loyiha yaratish:

  1. `File → New Project → Application (Qt) → Qt Widgets Application`



  2. Loyiha nomi va joylashuvini tanlash.



  3. Build tizimini tanlash (qmake yoki CMake).



  4. Kit (kompilyator) ni tanlash.



## 2.5. Birinchi Qt loyiha — "Salom Dunyo"
    
    
    #include <QApplication>
    #include <QLabel>
    
    int main(int argc, char *argv[]) {
        QApplication app(argc, argv);  // Qt dasturini yaratish
    
        QLabel label("Salom, Dunyo!");  // Matn yorlig'i
        label.setStyleSheet("font-size: 24px; padding: 20px;");
        label.show();  // Oynani ko'rsatish
    
        return app.exec();  // Hodisalar davrini boshlash
    }

Bu dastur ekranda "Salom, Dunyo!" yozuvi bor kichik oyna ochadi. `app.exec()` hodisalar davrini (event loop) ishga tushiradi — bu oynani ochiq holda ushlab turadi va foydalanuvchi harakatlarini kuzatadi.

* * *

# 3-bob. Qt Core — asosiy tushunchalar

## 3.1. `QObject` — barcha Qt ob'yektlarning otasi

`QObject` — Qt ning eng asosiy sinfi. Deyarli barcha Qt sinflari undan meros oladi. U quyidagi imkoniyatlarni beradi:

  * Signal-Slot mexanizmi.



  * Parent-Child (ota-bola) ierarxiyasi va avtomatik xotira boshqaruvi.



  * Ob'yekt nomi va dinamik xususiyatlar.



  * Hodisalar (events) bilan ishlash.



## 3.2. Signal va Slot mexanizmi — Qt ning yuragi

Signal-Slot mexanizmi Qt ning eng muhim xususiyatidir. U ob'yektlar o'rtasidagi aloqani boshqaradi:

  * **Signal** — ob'yektda biror hodisa sodir bo'lganda chiqariladigan xabar. Masalan, tugma bosildi (`clicked`), matn o'zgardi (`textChanged`).



  * **Slot** — signalga javoban chaqiriladigan funksiya. U oddiy C++ funksiyasiga o'xshaydi.



  * `**connect()**` — signal va slotni bir-biriga bog'laydi.



Bu mexanizmni hayotiy misolga o'xshatish mumkin: signal — bu qo'ng'iroq tugmasi, slot — eshikni ochadigan harakat. Tugma bosilganda (signal) eshik ochildi (slot).

## 3.3. `connect()` funksiyasining sintaksislari

**Zamonaviy sintaksis (C++11, tavsiya etiladi):**
    
    
    connect(sender, &SenderClass::signalName,
            receiver, &ReceiverClass::slotName);
    
    // Misol:
    connect(button, &QPushButton::clicked,
            this, &MainWindow::buttonBosildi);

**Lambda bilan (eng moslashuvchan):**
    
    
    connect(button, &QPushButton::clicked, [=]() {
        qDebug() << "Tugma bosildi!";
        label->setText("Bosildi!");
    });

**Eski sintaksis (SIGNAL/SLOT makroslari):**
    
    
    // Eski usul — tavsiya etilmaydi (kompilyatsiya vaqtida tekshirilmaydi)
    connect(button, SIGNAL(clicked()), this, SLOT(buttonBosildi()));

Zamonaviy sintaksis (funksiya ko'rsatkichi yoki lambda) afzalroq, chunki xatolar **kompilyatsiya vaqtida** aniqlanadi. Eski makros usulida esa xatolar faqat dastur ishlash vaqtida (runtime) aniqlanadi.

## 3.4. `Q_OBJECT` makrosi va MOC

Signal va slotlardan foydalanish uchun sinf deklaratsiyasida `Q_OBJECT` makrosini yozish **shart** :
    
    
    class MeningOynam : public QMainWindow {
        Q_OBJECT  // Bu makrosiz signal-slot ISHLAMAYDI!
    
    public:
        MeningOynam(QWidget *parent = nullptr);
    
    signals:
        void malumotniBerish(const QString &xabar);  // Signal
    
    private slots:
        void tugmaBosildi();  // Slot
    };

**MOC (Meta-Object Compiler)** — Qt ning maxsus kompilyatori. U `Q_OBJECT` makrosini o'z ichiga olgan sinflarni qayta ishlab, signal-slot mexanizmi uchun zarur qo'shimcha kodni avtomatik generatsiya qiladi. Bu jarayon oddiy C++ kompilyatsiyasidan oldin bajariladi.

## 3.5. Qt ning o'z ma'lumot turlari

Qt o'zining konteyner va ma'lumot turlariga ega. Ular STL turlari bilan bir qatorda ishlatilishi mumkin:
    
    
    // QString — Unicode matnlar uchun
    QString ism = "Salom";
    QString natija = QString("Baho: %1 ball").arg(95);
    
    // QList — dinamik ro'yxat (vector ga o'xshash)
    QList<int> sonlar = {10, 20, 30};
    sonlar.append(40);
    
    // QMap — kalit-qiymat lug'ati
    QMap<QString, int> yoshlar;
    yoshlar["Ali"] = 20;
    yoshlar["Vali"] = 22;
    
    // QStringList — satrlar ro'yxati
    QStringList mevalar = {"Olma", "Banan", "Anor"};

## 3.6. Xotira boshqaruvi: Parent-Child ierarxiyasi

Qt da xotira boshqaruvining eng muhim xususiyati — **Parent-Child ierarxiyasi**. Agar ob'yektga "ota" (parent) berilsa, ota ob'yekt yo'q qilinganda uning barcha "bolalari" ham **avtomatik yo 'q qilinadi**:
    
    
    QWidget *oyna = new QWidget;           // Ota
    QPushButton *tugma = new QPushButton("Bos", oyna);  // Bola
    QLabel *yorliq = new QLabel("Matn", oyna);           // Bola
    
    delete oyna;  // tugma va yorliq ham avtomatik o'chiriladi!

Bu mexanizm tufayli Qt dasturlarida xotira sizishi (memory leak) xavfi ancha kam bo'ladi. `QWidget` lar doim parent bilan yaratiladi va faqat eng yuqori darajadagi oynani o'chirish kifoya.

## 3.7. Event Loop — hodisalar davri

`QApplication::exec()` **hodisalar davrini (event loop)** ishga tushiradi. Bu doimiy sikl bo'lib, u quyidagi ishlarni bajaradi:

  1. Foydalanuvchi harakatlarini kuzatadi (sichqoncha, klaviatura).



  2. Taymerlar va tarmoq hodisalarini boshqaradi.



  3. Oynalarni qayta chizadi.



  4. Signallarni slot larga yetkazadi.



Dastur `exec()` chaqirilganidan keyin shu siklda ishlaydi va foydalanuvchi oynani yopguncha davom etadi.

* * *

# 4-bob. Qt Widgets — asosiy UI elementlari

## 4.1. `QWidget` — barcha vizual elementlarning asosiy sinfi

Barcha ko'rinadigan UI elementlari `QWidget` sinfidan meros oladi. U elementning pozitsiyasi, o'lchami, ko'rinishi va hodisalarini boshqaradi.

## 4.2. Oyna yaratish
    
    
    #include <QApplication>
    #include <QMainWindow>
    
    int main(int argc, char *argv[]) {
        QApplication app(argc, argv);
    
        QMainWindow oyna;
        oyna.setWindowTitle("Mening dasturim");
        oyna.resize(800, 600);  // 800x600 piksel
        oyna.show();
    
        return app.exec();
    }

Qt da uchta asosiy oyna turi mavjud:

  * `**QWidget**` — eng oddiy oyna (bo'sh konteyner).



  * `**QMainWindow**` — to'liq dastur oynasi (menyu, toolbar, statusbar bilan).



  * `**QDialog**` — dialog oynasi (ma'lumot so'rash, tasdiqlash uchun).



## 4.3. Matn elementlari
    
    
    // QLabel — matn yorlig'i (faqat ko'rsatish uchun)
    QLabel *yorliq = new QLabel("Ism kiriting:", this);
    
    // QLineEdit — bir qatorli matn kiritish
    QLineEdit *ismKiritish = new QLineEdit(this);
    ismKiritish->setPlaceholderText("Ismingizni yozing...");
    
    // QTextEdit — ko'p qatorli matn kiritish
    QTextEdit *matn = new QTextEdit(this);
    matn->setPlainText("Bu yerga yozing...");

## 4.4. Tugmalar
    
    
    // QPushButton — oddiy tugma
    QPushButton *tugma = new QPushButton("Bosing", this);
    connect(tugma, &QPushButton::clicked, [=]() {
        qDebug() << "Tugma bosildi!";
    });
    
    // QCheckBox — belgilash katakchasi
    QCheckBox *belgi = new QCheckBox("Roziman", this);
    connect(belgi, &QCheckBox::stateChanged, [=](int holat) {
        qDebug() << "Holat:" << (holat ? "Belgilangan" : "Belgilanmagan");
    });
    
    // QRadioButton — tanlash tugmasi (bir nechta variantdan biri)
    QRadioButton *erkak = new QRadioButton("Erkak", this);
    QRadioButton *ayol = new QRadioButton("Ayol", this);

## 4.5. Ro'yxatlar
    
    
    // QComboBox — tushuvchi ro'yxat
    QComboBox *fakultet = new QComboBox(this);
    fakultet->addItems({"Informatika", "Matematika", "Fizika", "Kimyo"});
    connect(fakultet, &QComboBox::currentTextChanged, [=](const QString &matn) {
        qDebug() << "Tanlandi:" << matn;
    });
    
    // QListWidget — ko'rinadigan ro'yxat
    QListWidget *royxat = new QListWidget(this);
    royxat->addItems({"Ali", "Vali", "Sami"});
    
    // QTableWidget — jadval
    QTableWidget *jadval = new QTableWidget(3, 4, this);  // 3 qator, 4 ustun
    jadval->setHorizontalHeaderLabels({"Ism", "Familiya", "Yosh", "GPA"});
    jadval->setItem(0, 0, new QTableWidgetItem("Ali"));
    jadval->setItem(0, 1, new QTableWidgetItem("Valiyev"));

## 4.6. Slayderlar va progressbar
    
    
    // QSlider — slayder
    QSlider *slayder = new QSlider(Qt::Horizontal, this);
    slayder->setRange(0, 100);
    connect(slayder, &QSlider::valueChanged, [=](int qiymat) {
        qDebug() << "Qiymat:" << qiymat;
    });
    
    // QProgressBar — jarayon ko'rsatkichi
    QProgressBar *progress = new QProgressBar(this);
    progress->setValue(65);
    
    // QSpinBox — sonli kiritish
    QSpinBox *yosh = new QSpinBox(this);
    yosh->setRange(16, 60);
    yosh->setValue(20);

## 4.7. Menyu va toolbar
    
    
    // QMainWindow ichida menyu yaratish
    QMenuBar *menyuBar = menuBar();
    QMenu *faylMenu = menyuBar->addMenu("&Fayl");
    
    QAction *yangiAction = new QAction("&Yangi", this);
    yangiAction->setShortcut(QKeySequence::New);
    faylMenu->addAction(yangiAction);
    
    QAction *saqlashAction = new QAction("&Saqlash", this);
    saqlashAction->setShortcut(QKeySequence::Save);
    faylMenu->addAction(saqlashAction);
    
    faylMenu->addSeparator();
    
    QAction *chiqishAction = new QAction("&Chiqish", this);
    faylMenu->addAction(chiqishAction);
    connect(chiqishAction, &QAction::triggered, this, &QMainWindow::close);
    
    // Toolbar
    QToolBar *toolbar = addToolBar("Asosiy");
    toolbar->addAction(yangiAction);
    toolbar->addAction(saqlashAction);

## 4.8. Dialog oynalari
    
    
    // QMessageBox — xabar oynasi
    QMessageBox::information(this, "Ma'lumot", "Saqlandi!");
    QMessageBox::warning(this, "Ogohlantirish", "Ma'lumot to'liq emas!");
    
    // Tasdiqlash oynasi
    QMessageBox::StandardButton javob = QMessageBox::question(
        this, "Tasdiqlash", "Rostdan o'chirmoqchimisiz?",
        QMessageBox::Yes | QMessageBox::No
    );
    if (javob == QMessageBox::Yes) {
        qDebug() << "O'chirildi";
    }
    
    // QFileDialog — fayl tanlash
    QString fayl = QFileDialog::getOpenFileName(
        this, "Faylni tanlang", "", "Matn fayllari (*.txt);;Barcha fayllar (*)"
    );
    
    // QInputDialog — ma'lumot so'rash
    QString ism = QInputDialog::getText(
        this, "Kiritish", "Ismingizni kiriting:"
    );

* * *

# 5-bob. Layout (Joylashtirish) tizimlari

## 5.1. Nima uchun layout kerak?

UI elementlarini oynaga joylashtirishning ikki usuli bor: **absolyut pozitsiya** (piksellar bilan) va **layout tizimlari**. Absolyut pozitsiya oyna o'lchami o'zgarganda elementlar joyidan qo'zg'almaydi va bir-birining ustiga tushib qolishi mumkin. Layout tizimlari esa elementlarni **avtomatik joylashtiradi va oyna o 'lchamiga moslaydi**.

## 5.2. Asosiy layout turlari
    
    
    // QVBoxLayout — vertikal (yuqoridan pastga)
    QVBoxLayout *vertikal = new QVBoxLayout;
    vertikal->addWidget(new QLabel("Ism:"));
    vertikal->addWidget(new QLineEdit);
    vertikal->addWidget(new QLabel("Familiya:"));
    vertikal->addWidget(new QLineEdit);
    vertikal->addWidget(new QPushButton("Saqlash"));
    
    // QHBoxLayout — gorizontal (chapdan o'ngga)
    QHBoxLayout *gorizontal = new QHBoxLayout;
    gorizontal->addWidget(new QPushButton("Bekor"));
    gorizontal->addWidget(new QPushButton("OK"));
    
    // QGridLayout — jadval shakli
    QGridLayout *grid = new QGridLayout;
    grid->addWidget(new QLabel("Ism:"), 0, 0);      // 0-qator, 0-ustun
    grid->addWidget(new QLineEdit, 0, 1);            // 0-qator, 1-ustun
    grid->addWidget(new QLabel("Familiya:"), 1, 0);  // 1-qator, 0-ustun
    grid->addWidget(new QLineEdit, 1, 1);            // 1-qator, 1-ustun
    
    // QFormLayout — forma uchun maxsus
    QFormLayout *forma = new QFormLayout;
    forma->addRow("Ism:", new QLineEdit);
    forma->addRow("Familiya:", new QLineEdit);
    forma->addRow("Yosh:", new QSpinBox);
    forma->addRow("Fakultet:", new QComboBox);

## 5.3. Ichma-ich layoutlar

Murakkab interfeyslar yaratish uchun layoutlarni bir-birining ichiga joylashtirish mumkin:
    
    
    // Asosiy vertikal layout
    QVBoxLayout *asosiy = new QVBoxLayout;
    
    // Yuqori qism — forma
    QFormLayout *forma = new QFormLayout;
    forma->addRow("Ism:", new QLineEdit);
    forma->addRow("Familiya:", new QLineEdit);
    asosiy->addLayout(forma);
    
    // Pastki qism — tugmalar gorizontal
    QHBoxLayout *tugmalar = new QHBoxLayout;
    tugmalar->addStretch();  // Chapga bo'sh joy
    tugmalar->addWidget(new QPushButton("Bekor"));
    tugmalar->addWidget(new QPushButton("Saqlash"));
    asosiy->addLayout(tugmalar);
    
    // Oynaga o'rnatish
    QWidget *markaziy = new QWidget;
    markaziy->setLayout(asosiy);
    setCentralWidget(markaziy);

## 5.4. `QTabWidget` va `QSplitter`
    
    
    // QTabWidget — tabli oyna
    QTabWidget *tablar = new QTabWidget(this);
    tablar->addTab(new QWidget, "Asosiy");
    tablar->addTab(new QWidget, "Sozlamalar");
    tablar->addTab(new QWidget, "Yordam");
    
    // QSplitter — o'lchamini o'zgartirish mumkin bo'lgan ajratgich
    QSplitter *ajratgich = new QSplitter(Qt::Horizontal, this);
    ajratgich->addWidget(new QListWidget);
    ajratgich->addWidget(new QTextEdit);

* * *

# 6-bob. Signal-Slot mexanizmi (chuqur)

## 6.1. O'z signal va slotlarini yaratish
    
    
    // meningsinfim.h
    class MeningSinfim : public QObject {
        Q_OBJECT
    
    public:
        MeningSinfim(QObject *parent = nullptr) : QObject(parent) {}
    
        void ishBoshla() {
            emit jarayonBoshlandi();  // Signal chiqarish
            // ... biror ish bajarish ...
            emit jarayonTugadi(100);  // Parametrli signal
        }
    
    signals:  // Signallar — faqat deklaratsiya, tanasi yo'q
        void jarayonBoshlandi();
        void jarayonTugadi(int natija);
        void xatoYuzBerdi(const QString &xabar);
    
    public slots:  // Slotlar — oddiy funksiyalar
        void xabarniKorsat(const QString &xabar) {
            qDebug() << "Xabar:" << xabar;
        }
    };

## 6.2. Bog'lash misollari
    
    
    MeningSinfim *ob = new MeningSinfim(this);
    
    // Signal → Slot
    connect(ob, &MeningSinfim::jarayonTugadi, [=](int natija) {
        qDebug() << "Jarayon tugadi. Natija:" << natija;
    });
    
    // Bir signal → ko'p slot
    connect(tugma, &QPushButton::clicked, this, &MainWindow::saqlash);
    connect(tugma, &QPushButton::clicked, this, &MainWindow::logYozish);
    connect(tugma, &QPushButton::clicked, [=]() {
        statusBar()->showMessage("Saqlandi!", 3000);
    });

## 6.3. `disconnect()` — bog'lanishni uzish
    
    
    // Ma'lum bir bog'lanishni uzish
    disconnect(tugma, &QPushButton::clicked, this, &MainWindow::saqlash);
    
    // Signalning barcha bog'lanishlarini uzish
    disconnect(tugma, &QPushButton::clicked, nullptr, nullptr);

* * *

# 7-bob. Qt Designer — vizual interfeys yaratish

## 7.1. Qt Designer nima?

Qt Designer — bu **drag-and-drop** (sudrab tashlash) usulida grafik interfeys yaratish vositasidir. U Qt Creator IDE ichiga integratsiyalangan. Dasturchi UI elementlarini sichqoncha bilan joylashtiradi, xususiyatlarini o'zgartiradi va natija `.ui` fayliga saqlanadi.

## 7.2. `.ui` fayllarini kodda ishlatish

Designer da yaratilgan interfeys `.ui` faylida XML formatda saqlanadi. Bu fayl `uic` kompilyatori orqali C++ header fayliga (`ui_mainwindow.h`) aylantiriladi. Kodda uni quyidagicha ishlatish mumkin:
    
    
    // mainwindow.h
    #include <QMainWindow>
    
    namespace Ui { class MainWindow; }
    
    class MainWindow : public QMainWindow {
        Q_OBJECT
    
    public:
        MainWindow(QWidget *parent = nullptr);
        ~MainWindow();
    
    private slots:
        void saqlashBosildi();
    
    private:
        Ui::MainWindow *ui;  // Designer interfeysi
    };
    
    // mainwindow.cpp
    #include "mainwindow.h"
    #include "ui_mainwindow.h"
    
    MainWindow::MainWindow(QWidget *parent)
        : QMainWindow(parent), ui(new Ui::MainWindow)
    {
        ui->setupUi(this);  // Interfeysni o'rnatish
    
        // Designer da yaratilgan elementlarga murojaat
        connect(ui->saqlashButton, &QPushButton::clicked,
                this, &MainWindow::saqlashBosildi);
    }
    
    MainWindow::~MainWindow() {
        delete ui;
    }
    
    void MainWindow::saqlashBosildi() {
        QString ism = ui->ismLineEdit->text();
        QString familiya = ui->familiyaLineEdit->text();
        qDebug() << "Saqlandi:" << ism << familiya;
    }

## 7.3. Designer vs qo'lda kod yozish

  * **Designer** — tez prototiplash, murakkab formalar, vizual sozlash uchun qulay.



  * **Qo 'lda kod** — dinamik interfeyslar, dasturiy yaratilishi kerak bo'lgan elementlar uchun.



Amaliyotda ko'pchilik dasturchilar **ikkalasini birga** ishlatadi: asosiy oyna tuzilishi Designer da, dinamik qismlar esa kodda yaratiladi.

* * *

# 8-bob. Hodisalar bilan ishlash (Event Handling)

## 8.1. Hodisa (Event) tushunchasi

Qt da har bir foydalanuvchi harakati (sichqoncha bosish, klaviatura bosish, oyna o'lchamini o'zgartirish) **hodisa (event)** sifatida qayta ishlanadi. Hodisalar `QEvent` sinfining hosila sinflari orqali ifodalanadi.

## 8.2. Asosiy hodisalar
    
    
    class MeningOynam : public QMainWindow {
        Q_OBJECT
    
    protected:
        // Sichqoncha bosilganda
        void mousePressEvent(QMouseEvent *event) override {
            if (event->button() == Qt::LeftButton) {
                qDebug() << "Chap tugma bosildi:" << event->pos();
            }
        }
    
        // Klaviatura bosilganda
        void keyPressEvent(QKeyEvent *event) override {
            if (event->key() == Qt::Key_Escape) {
                close();  // Oynani yopish
            }
            if (event->modifiers() & Qt::ControlModifier && event->key() == Qt::Key_S) {
                qDebug() << "Ctrl+S bosildi — Saqlash!";
            }
        }
    
        // Oyna yopilayotganda
        void closeEvent(QCloseEvent *event) override {
            QMessageBox::StandardButton javob = QMessageBox::question(
                this, "Chiqish", "Rostdan chiqmoqchimisiz?"
            );
            if (javob == QMessageBox::Yes) {
                event->accept();   // Yopishga ruxsat
            } else {
                event->ignore();   // Yopishni bekor qilish
            }
        }
    
        // Oyna o'lchami o'zgarganda
        void resizeEvent(QResizeEvent *event) override {
            qDebug() << "Yangi o'lcham:" << event->size();
        }
    };

## 8.3. `QTimer` — vaqtga asoslangan hodisalar
    
    
    // Bir martalik taymer (3 soniyadan keyin)
    QTimer::singleShot(3000, [=]() {
        qDebug() << "3 soniya o'tdi!";
    });
    
    // Takrorlanuvchi taymer (har 1 soniyada)
    QTimer *taymer = new QTimer(this);
    connect(taymer, &QTimer::timeout, [=]() {
        static int soniya = 0;
        qDebug() << "Vaqt:" << ++soniya << "soniya";
    });
    taymer->start(1000);  // 1000 ms = 1 soniya

* * *

# 9-bob. Stil va ko'rinish (Styling)

## 9.1. Qt Style Sheets (QSS)

Qt Style Sheets — bu CSS ga o'xshash stil tizimi. U orqali widget larning ko'rinishini to'liq o'zgartirish mumkin:
    
    
    // Bitta elementga stil berish
    tugma->setStyleSheet("""
        QPushButton {
            background-color: #4CAF50;
            color: white;
            border: none;
            padding: 10px 20px;
            font-size: 16px;
            border-radius: 5px;
        }
        QPushButton:hover {
            background-color: #45a049;
        }
        QPushButton:pressed {
            background-color: #3d8b40;
        }
    """);
    
    // Butun dasturga stil berish
    app.setStyleSheet("""
        QMainWindow {
            background-color: #2b2b2b;
        }
        QLabel {
            color: #ffffff;
            font-size: 14px;
        }
        QLineEdit {
            background-color: #3c3f41;
            color: #ffffff;
            border: 1px solid #555;
            padding: 5px;
            border-radius: 3px;
        }
    """);

## 9.2. Qorong'i rejim (Dark Theme) misoli
    
    
    void qoronggiRejimOrnatish(QApplication &app) {
        app.setStyleSheet(R"(
            * {
                background-color: #1e1e2e;
                color: #cdd6f4;
                font-family: 'Segoe UI';
            }
            QPushButton {
                background-color: #45475a;
                border: 1px solid #585b70;
                padding: 8px 16px;
                border-radius: 6px;
            }
            QPushButton:hover { background-color: #585b70; }
            QLineEdit, QTextEdit, QComboBox {
                background-color: #313244;
                border: 1px solid #45475a;
                padding: 6px;
                border-radius: 4px;
            }
            QTableWidget {
                gridline-color: #45475a;
                background-color: #1e1e2e;
                alternate-background-color: #313244;
            }
            QHeaderView::section {
                background-color: #45475a;
                padding: 6px;
            }
        )");
    }

* * *

# 10-bob. Windows Forms (C++/CLI) — qisqacha ko'rib chiqish

## 10.1. C++/CLI nima?

**C++/CLI** — bu Microsoft tomonidan yaratilgan C++ kengaytmasi bo'lib, u .NET Framework bilan ishlash imkonini beradi. "CLI" Common Language Infrastructure (Umumiy Til Infratuzilmasi) degan ma'noni anglatadi.

C++/CLI da ikkita dunyo birlashadi:

  * **Managed kod** — .NET ning boshqariladigan xotirasi (garbage collector).



  * **Unmanaged kod** — oddiy C++ kodi (qo'lda xotira boshqaruvi).



## 10.2. Windows Forms asoslari

Windows Forms — .NET platformasi uchun GUI freymvorki. Visual Studio da loyiha yaratish: `File → New Project → CLR Empty Project (.NET Framework)`.
    
    
    // Form1.h
    #pragma once
    
    namespace MeningDasturim {
        using namespace System;
        using namespace System::Windows::Forms;
    
        public ref class Form1 : public Form {
        public:
            Form1() {
                // Oyna sozlamalari
                this->Text = L"Salom Dastur";
                this->Size = System::Drawing::Size(400, 300);
    
                // Tugma yaratish
                Button^ tugma = gcnew Button();
                tugma->Text = L"Bosing";
                tugma->Location = System::Drawing::Point(150, 100);
                tugma->Size = System::Drawing::Size(100, 40);
                tugma->Click += gcnew EventHandler(this, &Form1::tugmaBosildi);
                this->Controls->Add(tugma);
    
                // Matn yorlig'i
                Label^ yorliq = gcnew Label();
                yorliq->Text = L"Salom, Dunyo!";
                yorliq->Location = System::Drawing::Point(140, 50);
                yorliq->AutoSize = true;
                this->Controls->Add(yorliq);
            }
    
        private:
            void tugmaBosildi(Object^ sender, EventArgs^ e) {
                MessageBox::Show(L"Tugma bosildi!", L"Xabar");
            }
        };
    }

## 10.3. Qt va Windows Forms taqqoslashi

**Xususiyat**| **Qt**| **Windows Forms (C++/CLI)**  
---|---|---  
  
**Platforma**|  Windows, macOS, Linux, Mobile| Faqat Windows  
  
**Til**|  Standart C++ (C++17)| C++/CLI (Microsoft kengaytmasi)  
  
**Aloqa mexanizmi**|  Signal-Slot| Event-Delegate  
  
**Xotira boshqaruvi**|  Parent-Child ierarxiyasi| Garbage Collector (.NET)  
  
**Vizual dizayner**|  Qt Designer (Qt Creator ichida)| Visual Studio Designer  
  
**Stil tizimi**|  Qt Style Sheets (CSS ga o'xshash)| Cheklangan  
  
**Zamonaviylik**|  Faol rivojlanmoqda (Qt 6)| Eski texnologiya (.NET Framework)  
  
**Litsenziya**|  Open Source + Tijorat| Faqat Visual Studio bilan  
  
**Qo 'llash sohasi**| Desktop, Embedded, Mobile| Faqat Windows desktop  
  
* * *

# 11-bob. Amaliy loyiha — Talabalar boshqaruv tizimi (Qt)

## 11.1. Loyiha tuzilishi

Quyidagi dastur `QMainWindow` \+ `QTableWidget` \+ `QDialog` yordamida talabalar ro'yxatini boshqaradi:
    
    
    // main.cpp
    #include <QApplication>
    #include "mainwindow.h"
    
    int main(int argc, char *argv[]) {
        QApplication app(argc, argv);
    
        // Qorong'i stil
        app.setStyleSheet(R"(
            * { background-color: #1e1e2e; color: #cdd6f4; font-size: 14px; }
            QPushButton {
                background-color: #89b4fa; color: #1e1e2e;
                border: none; padding: 8px 16px; border-radius: 6px; font-weight: bold;
            }
            QPushButton:hover { background-color: #74c7ec; }
            QLineEdit, QSpinBox, QDoubleSpinBox, QComboBox {
                background-color: #313244; border: 1px solid #45475a;
                padding: 6px; border-radius: 4px;
            }
            QTableWidget {
                gridline-color: #45475a; background-color: #1e1e2e;
                alternate-background-color: #313244;
            }
            QHeaderView::section { background-color: #45475a; padding: 6px; }
        )");
    
        MainWindow oyna;
        oyna.show();
        return app.exec();
    }
    
    // mainwindow.h
    #pragma once
    #include <QMainWindow>
    #include <QTableWidget>
    #include <QJsonArray>
    
    class MainWindow : public QMainWindow {
        Q_OBJECT
    
    public:
        MainWindow(QWidget *parent = nullptr);
    
    private slots:
        void talabaqoshish();
        void talabaOchirish();
        void qidirish(const QString &matn);
        void saqlash();
        void yuklash();
    
    private:
        QTableWidget *jadval;
        QLineEdit *qidiruvMaydoni;
        QString faylNomi = "talabalar.json";
    };
    
    // mainwindow.cpp
    #include "mainwindow.h"
    #include <QVBoxLayout>
    #include <QHBoxLayout>
    #include <QPushButton>
    #include <QLineEdit>
    #include <QLabel>
    #include <QDialog>
    #include <QFormLayout>
    #include <QSpinBox>
    #include <QDoubleSpinBox>
    #include <QComboBox>
    #include <QMessageBox>
    #include <QFile>
    #include <QJsonDocument>
    #include <QJsonObject>
    #include <QJsonArray>
    #include <QHeaderView>
    
    MainWindow::MainWindow(QWidget *parent) : QMainWindow(parent) {
        setWindowTitle("Talabalar Boshqaruv Tizimi");
        resize(900, 600);
    
        QWidget *markaz = new QWidget(this);
        QVBoxLayout *asosiy = new QVBoxLayout(markaz);
    
        // Qidiruv paneli
        QHBoxLayout *panel = new QHBoxLayout;
        qidiruvMaydoni = new QLineEdit;
        qidiruvMaydoni->setPlaceholderText("Qidirish...");
        connect(qidiruvMaydoni, &QLineEdit::textChanged, this, &MainWindow::qidirish);
        panel->addWidget(qidiruvMaydoni);
    
        QPushButton *qoshishBtn = new QPushButton("+ Qo'shish");
        connect(qoshishBtn, &QPushButton::clicked, this, &MainWindow::talabaqoshish);
        panel->addWidget(qoshishBtn);
    
        QPushButton *ochirishBtn = new QPushButton("O'chirish");
        ochirishBtn->setStyleSheet("background-color: #f38ba8; color: #1e1e2e;");
        connect(ochirishBtn, &QPushButton::clicked, this, &MainWindow::talabaOchirish);
        panel->addWidget(ochirishBtn);
        asosiy->addLayout(panel);
    
        // Jadval
        jadval = new QTableWidget(0, 5, this);
        jadval->setHorizontalHeaderLabels({"Ism", "Familiya", "Yosh", "Fakultet", "GPA"});
        jadval->horizontalHeader()->setStretchLastSection(true);
        jadval->setAlternatingRowColors(true);
        jadval->setSelectionBehavior(QAbstractItemView::SelectRows);
        asosiy->addWidget(jadval);
    
        setCentralWidget(markaz);
        yuklash();
    }
    
    void MainWindow::talabaqoshish() {
        QDialog dialog(this);
        dialog.setWindowTitle("Yangi talaba");
        QFormLayout forma(&dialog);
    
        QLineEdit *ism = new QLineEdit;
        QLineEdit *familiya = new QLineEdit;
        QSpinBox *yosh = new QSpinBox; yosh->setRange(16, 60); yosh->setValue(20);
        QComboBox *fakultet = new QComboBox;
        fakultet->addItems({"Informatika", "Matematika", "Fizika", "Kimyo", "Biologiya"});
        QDoubleSpinBox *gpa = new QDoubleSpinBox;
        gpa->setRange(0, 4.0); gpa->setSingleStep(0.1); gpa->setValue(3.0);
    
        forma.addRow("Ism:", ism);
        forma.addRow("Familiya:", familiya);
        forma.addRow("Yosh:", yosh);
        forma.addRow("Fakultet:", fakultet);
        forma.addRow("GPA:", gpa);
    
        QPushButton *saqlash = new QPushButton("Saqlash");
        forma.addRow(saqlash);
        connect(saqlash, &QPushButton::clicked, &dialog, &QDialog::accept);
    
        if (dialog.exec() == QDialog::Accepted && !ism->text().isEmpty()) {
            int qator = jadval->rowCount();
            jadval->insertRow(qator);
            jadval->setItem(qator, 0, new QTableWidgetItem(ism->text()));
            jadval->setItem(qator, 1, new QTableWidgetItem(familiya->text()));
            jadval->setItem(qator, 2, new QTableWidgetItem(QString::number(yosh->value())));
            jadval->setItem(qator, 3, new QTableWidgetItem(fakultet->currentText()));
            jadval->setItem(qator, 4, new QTableWidgetItem(QString::number(gpa->value())));
            this->saqlash();
        }
    }
    
    void MainWindow::talabaOchirish() {
        int qator = jadval->currentRow();
        if (qator >= 0) {
            auto javob = QMessageBox::question(this, "Tasdiqlash", "O'chirilsinmi?");
            if (javob == QMessageBox::Yes) {
                jadval->removeRow(qator);
                saqlash();
            }
        }
    }
    
    void MainWindow::qidirish(const QString &matn) {
        for (int i = 0; i < jadval->rowCount(); i++) {
            bool mosKeladi = false;
            for (int j = 0; j < jadval->columnCount(); j++) {
                if (jadval->item(i, j) &&
                    jadval->item(i, j)->text().contains(matn, Qt::CaseInsensitive)) {
                    mosKeladi = true;
                    break;
                }
            }
            jadval->setRowHidden(i, !mosKeladi);
        }
    }
    
    void MainWindow::saqlash() {
        QJsonArray massiv;
        for (int i = 0; i < jadval->rowCount(); i++) {
            QJsonObject obj;
            obj["ism"] = jadval->item(i, 0)->text();
            obj["familiya"] = jadval->item(i, 1)->text();
            obj["yosh"] = jadval->item(i, 2)->text().toInt();
            obj["fakultet"] = jadval->item(i, 3)->text();
            obj["gpa"] = jadval->item(i, 4)->text().toDouble();
            massiv.append(obj);
        }
        QFile fayl(faylNomi);
        if (fayl.open(QIODevice::WriteOnly)) {
            fayl.write(QJsonDocument(massiv).toJson());
        }
    }
    
    void MainWindow::yuklash() {
        QFile fayl(faylNomi);
        if (!fayl.open(QIODevice::ReadOnly)) return;
        QJsonArray massiv = QJsonDocument::fromJson(fayl.readAll()).array();
        for (const QJsonValue &val : massiv) {
            QJsonObject obj = val.toObject();
            int qator = jadval->rowCount();
            jadval->insertRow(qator);
            jadval->setItem(qator, 0, new QTableWidgetItem(obj["ism"].toString()));
            jadval->setItem(qator, 1, new QTableWidgetItem(obj["familiya"].toString()));
            jadval->setItem(qator, 2, new QTableWidgetItem(QString::number(obj["yosh"].toInt())));
            jadval->setItem(qator, 3, new QTableWidgetItem(obj["fakultet"].toString()));
            jadval->setItem(qator, 4, new QTableWidgetItem(QString::number(obj["gpa"].toDouble())));
        }
    }

* * *

# 12-bob. Xulosa va tavsiyalar

## 12.1. Qt va Windows Forms — yakuniy qiyosiy jadval

**Mezon**| **Qt**| **Windows Forms**  
---|---|---  
  
**Kross-platform**|  ✅ Ha (Win, Mac, Linux, Mobile)| ❌ Faqat Windows  
  
**Zamonaviylik**|  ✅ Faol (Qt 6, 2024+)| ❌ Eski (.NET Framework)  
  
**C++ standarti**|  ✅ ISO C++17| ❌ C++/CLI (kengaytma)  
  
**Ekotizim**|  ✅ Juda boy (Network, SQL, QML)| ⚠️ Cheklangan  
  
**Stil tizimi**|  ✅ QSS (CSS ga o'xshash)| ⚠️ Cheklangan  
  
**Bozorda talab**|  ✅ Yuqori (embedded, desktop, mobile)| ⚠️ Past (faqat eski loyihalar)  
  
## 12.2. Qt ni o'rganish yo'l xaritasi (Roadmap)

  1. **Boshlang 'ich:** `QWidget`, asosiy elementlar, layout, signal-slot.



  2. **O 'rta:** Qt Designer, hodisalar, QSS, `QFile`/`QJsonDocument`.



  3. **Ilg 'or:** `QML`/Qt Quick, `Model/View`, `QThread`, `QNetwork`, `QSql`.



  4. **Professional:** Custom widget yaratish, plugin arxitekturasi, Qt Test.



## 12.3. Eng ko'p yo'l qo'yiladigan xatolar

  1. `**Q_OBJECT**`**makrosini unutish** — signal-slot mexanizmi ishlamaydi. Kompilyatsiya xatosi yoki runtime xatosi kelib chiqadi.



  2. **Parent bermaslik** — `new QWidget` bilan yaratilgan ob'yektga parent berilmasa, xotira sizishi (memory leak) sodir bo'ladi.



  3. **Eski**`**SIGNAL/SLOT**`**makroslarini ishlatish** — xatolar faqat runtime da aniqlanadi. Zamonaviy funksiya ko'rsatkichi sintaksisini ishlating.



  4. **Layout ishlatmaslik** — absolyut pozitsiya bilan joylashtirilgan elementlar turli ekran o'lchamlarida buziladi.



  5. **Event Loop ni bloklash** — uzoq davom etadigan amalni asosiy oqimda (main thread) bajarish interfeysni "muzlatadi". Bunday amallar uchun `QThread` yoki `QtConcurrent` ishlating.



## 12.4. Mustaqil mashqlar

**1-mashq (oson):** Oddiy kalkulyator yarating: ikkita `QLineEdit` (sonlar uchun), to'rtta `QPushButton` (+, -, *, /), va natija uchun `QLabel`. Layout bilan chiroyli joylashtiring.

**2-mashq (o 'rta):** To-Do List (vazifalar ro'yxati) dasturini yarating. `QListWidget` da vazifalar ko'rsinadi. Yangi vazifa qo'shish, bajarilgan deb belgilash (`QCheckBox`) va o'chirish imkoniyati bo'lsin. JSON faylga saqlash va yuklash amalga oshirilsin.

**3-mashq (murakkab):** 11-bobdagi Talabalar tizimiga quyidagilarni qo'shing: `QMenuBar` bilan menyu (Fayl → Yangi/Saqlash/Chiqish), ustunlar bo'yicha saralash imkoniyati, va statistika oynasi (`QDialog` da o'rtacha GPA, talabalar soni va fakultet bo'yicha taqsimot).

**4-mashq (qo 'shimcha):** Oddiy matn muharriri (Notepad) yarating: `QTextEdit`, menyu (Yangi, Ochish, Saqlash, Saqlash sifatida), `QFileDialog` bilan fayl tanlash, va `QStatusBar` da fayl nomi va satrlar sonini ko'rsating.


\newpage

