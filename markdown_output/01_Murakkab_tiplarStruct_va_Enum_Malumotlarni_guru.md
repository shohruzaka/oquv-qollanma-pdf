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
