% Dasturlash 2
% O'quv Qo'llanma

\newpage

# Kirish: Nega aynan C++?

Dasturlash dunyosida yuzlab tillar mavjud bo‘lib, ularning har biri ma’lum bir sohada o‘z afzalliklariga ega. Biroq, C++ tili o‘zining 40 yildan ortiq tarixi davomida yetakchilikni qo‘ldan boy bermay kelmoqda. Ushbu **"Dasturlash 2"** o‘quv qo‘llanmasi sizga ushbu kuchli tilning nafaqat sintaksisini, balki uning ortida yotgan chuqur mantiqiy tamoyillarni o‘rgatadi.

### C++ tilining zamonaviy texnologiyalardagi o‘rni

C++ — bu nafaqat "eski" til, balki zamonaviy dunyoning "dvigateli" hisoblanadi. Bugungi kunda biz foydalanadigan ko‘plab texnologiyalar aynan shu tilda qurilgan:
*   **Operatsion tizimlar:** Windows, macOS va Linuxning asosiy qismlari.
*   **Brauzerlar:** Google Chrome, Firefox va Safari.
*   **O‘yin sanoati:** Unreal Engine kabi dunyodagi eng kuchli o‘yin dvigatellari.
*   **Moliya tizimlari:** Dunyo fond birjalari va bank tizimlarining yuqori tezlik talab qiluvchi qismlari.
*   **Sun’iy intellekt:** TensorFlow va PyTorch kabi kutubxonalarning ichki, tezkor qismlari.

### Kursning maqsadi va vazifalari

Ushbu o‘quv qo‘llanma dasturlashning asosiy tushunchalaridan professional darajadagi dasturiy ta’minotni loyihalashga o‘tish ko‘prigidir. Biz ushbu kurs davomida quyidagi vazifalarni bajaramiz:
1.  **Matnlar bilan ishlash:** Zamonaviy dasturlarda ma’lumotlarning 80% matn ko‘rinishida bo‘ladi. Biz `std::string` kutubxonasini mukammal o‘rganamiz.
2.  **Obyektga yo‘naltirilgan dasturlash (OOP):** Dasturni obyektlar va ularning munosabatlari asosida qurishni, kodni qayta ishlatish va himoya qilishni (Inkapsulyatsiya, Merosxo‘rlik, Polimorfizm) o‘rganamiz.
3.  **Standart Shablonlar Kutubxonasi (STL):** Tayyor konteynerlar (vector, map, set) va algoritmlar yordamida "velosiped ixtiro qilmasdan" samarali kod yozishni o‘zlashtiramiz.
4.  **Xatoliklar bilan ishlash:** Dasturimiz kutilmagan vaziyatlarda to‘xtab qolmasligi uchun xatolarni professional boshqarishni o‘rganamiz.

### Qanday o‘rganish kerak?

Dasturlashni o‘rganish — bu amaliyotdir. Har bir bobda berilgan kod namunalarini shunchaki o‘qib o‘tib ketmang. Ularni o‘zingizning kod tahrirlagichingizda (Visual Studio, Code::Blocks yoki CLion) yozib ko'ring, natijani tahlil qiling va o'zgartirishlar kiritib eksperiment o'tkazing.

Keling, dasturlashning ushbu sehrli va mantiqiy dunyosiga birgalikda sayohat qilamiz!


\newpage

# 1-bob. C++ da matnlar bilan ishlash. String kutubxonasi metodlari.

## Satrlarga kirish

Dasturlashda matnli ma'lumotlar (ismlar, manzillar, xabarlar) bilan ishlash eng ko'p uchraydigan vazifalardan biridir. C++ tilida buni amalga oshirishning ikkita asosiy yo‘li bor.

### 1.1. C-style string va C++ `std::string`

C++ tili C tilining davomchisi bo‘lgani uchun, unda hali ham eski uslubdagi matnlar ishlatiladi. Lekin zamonaviy dasturlashda `std::string` klassi mutloq yetakchidir.

*   **C-style string:** Bu shunchaki belgilar massivi (`char` array). Uning oxiri har doim maxfiy `\0` (null-terminator) belgisi bilan tugaydi.
    *   *Kamchiligi:* Hajmi chegaralangan, xotira bilan ishlash xavfli, matnlarni qo‘shish yoki solishtirish uchun qo‘shimcha funksiyalar (`strcpy`, `strlen`) kerak.

*   **C++ `std::string`:** Bu maxsus klass bo‘lib, u massivni o‘z ichiga oladi, lekin uni boshqarishni to‘liq avtomatlashtiradi.
    *   *Afzalligi:* Hajmi dinamik ravishda o‘zgaradi, xavfsiz va juda ko‘p tayyor metodlarga ega.

> **💡 Sehrli sumka qiyosi:**
> **C-style string** — bu qo‘lda yasalgan oddiy qog‘oz quti. Agar unga sig‘maydigan narsa solmoqchi bo‘lsangiz, quti yirtilib ketadi (Buffer Overflow).  
> **std::string** — bu "sehrli" sumka. Ichiga qancha narsa solsangiz, u o‘zi shuncha kengayaveradi.

### 1.2. Nega `std::string` ni tanlashimiz kerak?

| Xususiyat | C-style String (char[]) | C++ std::string |
| :--- | :--- | :--- |
| **Turi** | Belgilar massivi | Klass (Obyekt) |
| **Hajmi** | Statik (Oldindan belgilangan) | Dinamik (O'zi o'zgaradi) |
| **Birlashtirish** | `strcat()` funksiyasi kerak | Shunchaki `+` operatori |
| **Xavfsizlik** | Past (Xato qilish oson) | Yuqori (Avtomatlashgan) |

### 1.3. Kutubxonani ulash va ishni boshlash

C++ da matnlar bilan ishlash uchun `#include <string>` sarlavha faylini ulashimiz shart.

**Eng oddiy namuna:**

```cpp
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
```

**🖥 Natija:**
`Assalomu alaykum, Aziz!`

---

## 2. Satrlarni yaratish va kiritish-chiqarish

### 2.1. Satrlarni yaratish (Initsializatsiya)

```cpp
string s1;              // Bo‘sh satr
string s2 = "Salom";    // Qiymat bilan
string s3("Dunyo");     // Konstruktor orqali
string s4 = s2;         // Nusxa olish
string s5(5, 'A');      // Takrorlanuvchi belgilar: "AAAAA"
```

### 2.2. Kiritish va chiqarish (Input/Output)

**A) `cin >>` operatori:** Satrni faqat birinchi bo‘shliqqa (probel) gacha o‘qiydi.
```cpp
string ism;
cout << "Ismingizni kiriting: ";
cin >> ism; // "Ali Valiyev" kiritilsa, faqat "Ali" o'qiladi.
```

**B) `getline()` funksiyasi:** Butun bir gapni (probellari bilan) o‘qib olish uchun.
```cpp
string toliqIsm;
cout << "To'liq ismingizni kiriting: ";
getline(cin, toliqIsm); // "Ali Valiyev" - hammasini o'qiydi.
```

> **⚠️ Muhim maslahat:** Agar siz `cin >>` dan keyin darrov `getline()` ishlatmoqchi bo‘lsangiz, oraliqda `cin.ignore();` funksiyasini chaqirib qo‘yishingiz shart. Aks holda, `getline()` oldingi kiritishdan qolgan "Enter" belgisini o‘qib oladi.

---

## 3. O‘lcham va Sig‘im (Capacity) metodlari

*   **`size()` / `length()`**: Satrdagi belgilar sonini qaytaradi.
*   **`empty()`**: Satr bo'sh bo'lsa `true` qaytaradi.
*   **`clear()`**: Satr ichidagi barcha belgilarni o'chirib tashlaydi.
*   **`capacity()`**: Satrga xotiradan hozircha ajratilgan umumiy joy.

```cpp
string s = "C++";
cout << "Uzunligi: " << s.size() << endl;      // 3
s.clear();
if (s.empty()) cout << "Satr bo'sh!" << endl;
```

---

## 4. Elementlarga murojaat (Access)

*   **`s[i]`**: Indeks orqali murojaat (tezkor, lekin xavfsizligi past).
*   **`s.at(i)`**: Indeks orqali murojaat (xavfsiz, chegaradan chiqsa xato beradi).
*   **`front()` / `back()`**: Birinchi va oxirgi harfga murojaat.

```cpp
string s = "Dastur";
cout << s[0];      // 'D'
cout << s.at(1);   // 'a'
s.back() = '!';    // "Dastur!"
```

---

## 5. Satrni tahrirlash (Modifiers)

*   **`push_back('A')`**: Oxiriga bitta belgi qo'shish.
*   **`append("matn")`**: Matn qo'shish.
*   **`insert(index, "matn")`**: Ko'rsatilgan joyga matn qistirish.
*   **`erase(index, len)`**: Ma'lum bir qismni o'chirish.
*   **`replace(index, len, "yangi")`**: Bir qismni boshqasiga almashtirish.

```cpp
string s = "Salom";
s.push_back('!');            // "Salom!"
s.insert(0, "Assalom, ");     // "Assalom, Salom!"
s.erase(8, 6);               // "Assalom, !"
```

---

## 6. Qidiruv va Kesib olish (Operations)

*   **`find("soz")`**: So'zning birinchi uchragan indeksini qaytaradi. Topilmasa `string::npos` qaytaradi.
*   **`substr(index, len)`**: Matndan nusxa kesib oladi.

```cpp
string email = "ali.valiyev@university.uz";
size_t joy = email.find('@');
if (joy != string::npos) {
    string login = email.substr(0, joy); // "ali.valiyev"
}
```

---

## 7. Taqqoslash va Konvertatsiya (Conversion)

*   **`compare(s2)`**: Ikki matnni solishtiradi (0 bo'lsa - teng).
*   **`to_string(son)`**: Sonni matnga aylantiradi.
*   **`stoi(matn)`**: Matnni butun songa (`int`) aylantiradi.

```cpp
int yosh = 20;
string s = "Men " + to_string(yosh) + " yoshdaman";

string narx_m = "150";
int narx = stoi(narx_m); // 150
```


\newpage

# 2-bob. Murakkab tiplar (Struct va Enum). Ma’lumotlarni guruhlash.

## 1. Nima uchun bizga murakkab tiplar kerak?

Dasturlashni endi boshlaganlar odatda oddiy (primitiv) ma'lumot tiplari bilan ishlashadi: `int` (butun son), `double` (kasr son), `string` (matn). Lekin real loyihalarda ma'lumotlar kamdan-kam holda yakka holda yuradi. Ular doim qandaydir mantiqiy butunlikning bir qismi bo'ladi.

### 1.1. Ma'lumotlarni tarqoqlikdan qutqarish (Muammo)

Tasavvur qiling, biz universitet talabalari uchun **onlayn dasturlash olimpiadasi platformasini** yaratyapmiz. Har bir ishtirokchi haqida quyidagi ma'lumotlarni saqlashimiz kerak:

1. Ism-sharifi (`string`)
2. To'g'ri ishlagan masalalari soni (`int`)
3. Sarflagan umumiy vaqti (`double`)

Agar bizda bitta ishtirokchi bo'lsa, muammo yo'q. Lekin ishtirokchilar 100 ta bo'lsa, buni qanday saqlaymiz?

**Noto'g'ri (eski) yondashuv — Parallel massivlar:**
```cpp
string ismlar[100];
int ishlaganMasalalari[100];
double sarflaganVaqti[100];
```

### 1.2. Ma'lumotlarni guruhlash falsafasi (Yechim)

Aynan shu muammoni hal qilish uchun C++ bizga **O'zimizning shaxsiy ma'lumot tipimizni** yaratish imkonini beradi. Biz tarqoq ma'lumotlarni bitta mantiqiy "quti"ga joylaymiz va unga umumiy nom beramiz.

Bu nafaqat kodni tartibli qiladi, balki inson miyasi ma'lumotlarni qanday qabul qilsa, dastur ham xuddi shunday ishlashini ta'minlaydi.

---

## 2. `struct` (Struktura) asoslari

C++ tilida ma'lumotlarni guruhlash uchun `struct` (structure — tuzilma) kalit so'zidan foydalaniladi.

### 2.1. E'lon qilish (Sintaksis)

Yangi tip yaratish qoidasi juda oddiy. Odatda strukturani `main` funksiyasidan tashqarida, yuqoriroqda e'lon qilish tavsiya etiladi (shunda dasturdagi barcha funksiyalar uni taniydi).

```cpp
#include <iostream>
#include <string>
using namespace std;

// O'zimizning yangi tipimizni yaratyapmiz
struct Ishtirokchi {
    string ism;
    int masalalarSoni;
    double vaqt;
}; // DIQQAT: Struktura oxirida nuqtali vergul (;) qo'yilishi shart!
```

Bu kod xotiradan hali joy ajratmaydi. U shunchaki kompilyatorga: _"Agar men kelajakda `Ishtirokchi` degan narsa yaratsam, uning ichida mana shu uchta maydon bo'lishi kerak"_, deb qolip chizib beradi xolos.

### 2.2. Maydonlarga (Fields) murojaat qilish

Endi biz ushbu qolipdan foydalanib, haqiqiy obyektlar yaratamiz. Struktura ichidagi o'zgaruvchilar **maydonlar (fields)** deb ataladi. Ularga yetib borish uchun nuqta (`.`) operatoridan foydalanamiz.

```cpp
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
```

**🖥 Natija:**
```
Olimpiada qatnashchisi: Azizbek
Natija: 5 ta masala.
```

### 2.3. Initsializatsiya usullari (Tezkor to'ldirish)

Yuqoridagi kabi har bir maydonni alohida yozib chiqish zerikarli. C++ da qiymatlarni bittada berishning zamonaviy usullari mavjud:

**A) Jingalak qavslar orqali (Uniform Initialization):**  
Siz qiymatlarni qanday ketma-ketlikda e'lon qilgan bo'lsangiz, shunday tartibda yozishingiz mumkin.
```cpp
Ishtirokchi talaba2 = {"Sardor", 4, 145.2};
```

**B) Standart qiymatlar (Default values - C++11):**
Siz qolipning o'zidayoq ba'zi maydonlarga dastlabki qiymatni berib ketishingiz mumkin.
```cpp
struct Ishtirokchi {
    string ism = "Noma'lum";
    int masalalarSoni = 0; // Yangi ishtirokchi ro'yxatdan o'tsa, bali 0 dan boshlanadi
    double vaqt = 0.0;
};

// Endi faqat ismini bersak, qolganlari avtomatik 0 bo'ladi
Ishtirokchi talaba3 = {"Nodira"};
```

---

## 3. `struct` bilan murakkab amallar

Biz bitta ishtirokchi uchun ma'lumotlar "qutisi"ni yaratishni o'rgandik. Lekin real dasturlarda obyeklar har doim ko'p bo'ladi va ular bir-biri bilan uzviy bog'lanadi. Ushbu bobda strukturalarni qanday qilib keng miqyosda ishlatishni ko'rib chiqamiz.

### 3.1. Strukturalar massivini (Array of structs) yaratish

Tasavvur qiling, olimpiadaga 100 nafar talaba keldi. Har biri uchun alohida `talaba1`, `talaba2` deb o'zgaruvchi yaratib chiqmaymiz. Buning o'rniga, butun boshli **strukturalar massivini** yaratamiz.

Bu xuddi ichida 100 ta bo'linmasi bor katta javonga o'xshaydi va har bir bo'linmada bittadan `Ishtirokchi` ning to'liq ma'lumoti turadi.

```cpp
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
```

**🖥 Natija:**
```
Azizbek 5 ta masala yechdi.
Nodira 8 ta masala yechdi.
```

Ko'rib turganingizdek, endi chalkashlik yo'q. `ro'yxat[0]` deganda aniq bitta odamning barcha ma'lumotlariga murojaat qilyapmiz. Agar massivni saralash (sort) kerak bo'lsa ham, faqatgina indekslarning o'rni almashadi, ichidagi ma'lumotlar qanday bo'lsa shundayligicha, birgalikda ko'chadi.

### 3.2. Ichma-ich strukturalar (Nested structs)

Ba'zan bir obyektning ichidagi maydonlar ham murakkablashib ketadi. Masalan, ishtirokchining manzili: viloyat, tuman, ko'cha nomlaridan iborat bo'lishi mumkin. Ularni bitta `string` ga yozish o'rniga, mantiqan alohida strukturaga ajratgan ma'qul.

Bu **quti ichidagi quti** degani.

```cpp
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
```

> **💡 Muhim qoida:** Ichma-ich struktura yaratayotganda, ichkarida ishlatiladigan struktura (bu yerda `Manzil`) asosiy strukturadan (`Ishtirokchi`) **oldin** e'lon qilingan bo'lishi shart. Kompilyator yuqoridan pastga o'qiydi.

### 3.3. Funksiyalar va strukturalar (Nusxa & Havola)

Strukturalarni xuddi oddiy tiplar kabi funksiyalarga argument sifatida berish yoki funksiyadan qaytarish mumkin. Lekin bu yerda judayam nozik va professional dasturchilar e'tibor beradigan bitta jihat bor: **Xotira sarfi**.

Tasavvur qiling, `Ishtirokchi` strukturasi ichida juda ko'p ma'lumot bor. Uni funksiyaga oddiygina bersak nima bo'ladi?

**Yomon amaliyot (Nusxa olish - Pass by Value):**
```cpp
void malumotChiqar(Ishtirokchi t) { // Funksiya butun boshli strukturaning nusxasini oladi!
    cout << t.ism << "ning natijasi: " << t.masalalarSoni << endl;
}
```
Bu yerda har safar funksiya chaqirilganda kompyuter `Ishtirokchi` ning to'liq dublikatini yaratadi. Bu xotira va vaqtni bekorga sarflashdir.

**Yaxshi amaliyot (Havola orqali berish - Pass by Reference):**
```cpp
// '&' belgisi nusxa emas, originalga yo'l ko'rsatishini bildiradi.
// 'const' esa funksiya ichida xato qilib ma'lumotni o'zgartirib qo'ymaslik uchun himoya!
void malumotChiqar(const Ishtirokchi& t) { 
    cout << t.ism << "ning natijasi: " << t.masalalarSoni << endl;
}

// Agar ma'lumotni O'ZGARTIRISH kerak bo'lsa, 'const' qo'yilmaydi:
void bonusQosh(Ishtirokchi& t, int bonus) {
    t.masalalarSoni += bonus; // Original ma'lumot o'zgaradi!
}
```

> **🏆 Oltin qoida:** Strukturalarni funksiyaga uzatayotganda doimo havola (`&`) orqali uzating. Agar funksiya ichida o'zgartirish kerak bo'lmasa, uni `const` bilan himoyalang.

---

## 4. `enum` (Sanaq tiplar) va kod xavfsizligi

Dasturlashda ko‘pincha shunday holatlar bo‘ladiki, bizdagi o‘zgaruvchi faqat ma'lum bir chegaralangan qiymatlarni qabul qilishi kerak. Ishtirokchilarning musobaqadagi joriy holatini (statusini) saqlashimiz kerak bo'lsin.

Ularning holatlari:
1. Ro'yxatdan o'tgan (lekin hali musobaqa boshlanmagan)
2. Qatnashmoqda (ayni paytda masala yechyapti)
3. Tugatdi (vaqti tugadi yoki o'zi topshirdi)
4. Chetlatildi (qoida buzganligi uchun)

### 4.1. "Sehrli raqamlar" (Magic Numbers) muammosi

Buni kodda qanday ifodalaymiz? Tajribasiz dasturchilar odatda oddiy butun sonlardan (`int`) foydalanishadi:
```cpp
int holat = 1; // 1 - qatnashmoqda, degan ma'noni bildiradi
```

Bu yondashuvning juda katta xavfi bor:
*   **Tushunarsizlik:** Oradan bir oy o'tib kodni o'qiyotganingizda yoki boshqa dasturchi ko'rganda `holat = 3` nima ekanligini qayerdan biladi? Buni dasturlashda **"Sehrli raqamlar"** deb ataladi.
*   **Xavfsizlik yo'qligi:** Hech kim sizni `holat = 99;` deb yozishdan to'xtata olmaydi. Vaholanki, bizda 99 degan holat umuman yo'q!

### 4.2. Standart `enum` (Enumeration) sintaksisi

Bu muammoni hal qilish uchun C++ bizga inson tiliga yaqin bo'lgan `enum` (sanaq) tipini taklif qiladi. U raqamlarga ma'noli nomlar berish orqali kodni o'qishni juda osonlashtiradi.

```cpp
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
```

Ko'rib turganingizdek, endi kod xuddi ochiq kitobdek o'qilyapti. Talabalarga tushuntirayotganda, buni xuddi svetoforga o'xshatish mumkin: svetoforda faqat Qizil, Sariq va Yashil bor, unga "Ko'k" rangni berib bo'lmaydi. `enum` ham xuddi shunday qat'iy chegaradir.

### 4.3. Zamonaviy yondashuv — `enum class` (C++11)

Standart `enum` yaxshi, lekin uning eski C tilidan qolib ketgan bitta nozik kamchiligi bor — nomlarning aralashib ketishi (Scope Leak) va oddiy sonlarga o'z-o'zidan aylanib qolishi.

Masalan, agar sizda ikkita alohida `enum` bo'lsa va ularning ichida bir xil so'z ishtirok etsa, kompilyator xato beradi:
```cpp
enum Ulanish { KUTILMOQDA, ULANDI, UZILDI };
enum Musobaqa { KUTILMOQDA, BOSHLANDI, TUGADI }; // XATO! "KUTILMOQDA" so'zi avval ishlatilgan!
```

Zamonaviy C++ (C++11 standartidan boshlab) bu muammoni `enum class` (Qat'iy tipli sanaq) orqali ajoyib tarzda hal qilgan.

**Qanday yoziladi?**  
Shunchaki `enum` so'zi yoniga `class` so'zini qo'shib qo'yamiz. Endi ularga murojaat qilish uchun har doim "Oila familiyasi"ni, ya'ni tip nomini ko'rsatish shart bo'ladi (`::` operatori yordamida).

```cpp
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
```

### 4.4. Nega `enum class` dan foydalanishimiz shart?

Katta arxitekturali tizimlarni loyihalashtirayotganda kod xavfsizligi birinchi o'rinda turadi. `enum class` sizni ikkita narsadan asraydi:
1. Ismlar to'qnashuvidan (har bir `enum` o'zining yopiq hududiga ega).
2. Tasodifiy matematik hisob-kitoblardan (tasavvur qiling, `QATNASHMOQDA + TUGATDI` deb yozish mantiqsizlik, standart `enum` bunga ruxsat beradi, lekin `enum class` qat'iyan man qiladi).

---

## 5. `union` (Birlashma) — Xotirani ekstremal tejash

`struct` da biz turli xil ma'lumotlarni bitta qutiga soldik va ularning har biri quti ichida **o'zining alohida joyiga** ega edi. Lekin ba'zan shunday vaziyatlar bo'ladiki, biz bitta obyektdagi bir nechta o'zgaruvchilardan **faqat bittasini** bir vaqtning o'zida ishlatamiz.

### 5.1. `union` nima? (Mantiqiy o'xshatish)

Tasavvur qiling, biz xotirasi juda cheklangan qurilmalar (masalan, Raspberry Pi yoki kichik IoT datchiklari) uchun tarmoq himoyasi dasturini yozyapmiz. Tarmoqdan kelayotgan ma'lumot (paket) uch xil ko'rinishda bo'lishi mumkin: yoki butun son (`int`), yoki kasr son (`float`), yoki 4 baytli oddiy matn (`char[4]`). Lekin hech qachon uchtasi birdaniga kelmaydi.

Agar biz buni `struct` bilan qilsak:
```cpp
struct TarmoqPaketi {
    int butunSon;    // 4 bayt
    float kasrSon;   // 4 bayt
    char matn[4];    // 4 bayt
}; // Umumiy xotira: 12 bayt
```

Biz har bir paket uchun 12 bayt ajratamiz, garchi uning faqat 4 bayti ishlatilsa ham. Qolgan 8 bayt doim bo'sh turadi. Bu xotirani isrof qilishdir!

Aynan shu muammoni `union` hal qiladi. `union` — bu barcha a'zolari **bitta xotira manzilini** ulashadigan maxsus ma'lumot tipidir.

### 5.2. `union` sintaksisi va ishlashi

Keling, yuqoridagi misolni `union` ga o'zgartiramiz:
```cpp
#include <iostream>
using namespace std;

union SensorMalumoti {
    int butunSon;
    float kasrSon;
    char matn[4];
};

int main() {
    SensorMalumoti datchik;

    // union hajmi uning eng katta a'zosiga teng bo'ladi (bu yerda 4 bayt)
    cout << "Xotira hajmi: " << sizeof(datchik) << " bayt." << endl;

    // 1. Butun son yozamiz
    datchik.butunSon = 404;
    cout << "Son: " << datchik.butunSon << endl;

    // 2. Endi kasr son yozamiz (DIQQAT: Oldingi butun son ustidan yoziladi!)
    datchik.kasrSon = 3.14f;
    cout << "Kasr son: " << datchik.kasrSon << endl;
    
    return 0;
}
```

> **⚠️ Asosiy qoida:** `union` ichida o'nlab o'zgaruvchilar bo'lishi mumkin, lekin ulardan **faqat bittasi** faol bo'la oladi. Siz bitta o'zgaruvchiga qiymat yozishingiz bilan, qolganlarining qiymati buziladi (ustidan yozib yuboriladi).

---

## 6. C++ "kapoti ostida" — Xotira taqsimoti (Alignment va Padding)

Tasavvur qiling, bizda shunday struktura bor:
```cpp
struct TestNatijasi {
    char baho;      // 1 bayt (A, B, C...)
    double ball;    // 8 bayt (masalan, 95.5)
    int urinishlar; // 4 bayt 
};
```

Matematik jihatdan hisoblasak, bu struktura xotiradan qancha joy olishi kerak?
**1 + 8 + 4 = 13 bayt.** Lekin C++ da `sizeof(TestNatijasi)` deb yozib ko'rsangiz, natija **24 bayt** chiqishini ko'rasiz! Nega axir? Qolgan 11 bayt qayerdan keldi?

### 6.1. Protsessorning "dangasaligi" (Alignment)

Gap shundaki, kompyuter protsessori xotiradan ma'lumotni baytma-bayt (1 baytdan) o'qimaydi. Bu juda sekin bo'lardi. U xotirani bloklarga bo'lib (masalan, 4 yoki 8 baytlik bo'laklarda) o'qiydi.

Agar 8 baytlik `double` tipidagi o'zgaruvchi xotiraning yarmidan boshlanib, ikkinchi blokiga o'tib ketsa, protsessor uni o'qish uchun xotiraga ikki marta murojaat qilishiga to'g'ri keladi. Bunga yo'l qo'ymaslik uchun, C++ kompilyatori o'zgaruvchilarni **xotira chegaralariga tekislaydi (Alignment)**.

### 6.2. Bo'shliqlarni to'ldirish (Padding)

Tekislash uchun kompilyator o'zgaruvchilar orasiga bo'sh, hech qanday ma'noga ega bo'lmagan "axlat" baytlarni qo'shib chiqadi. Buni **Padding (To'ldirish)** deyiladi.

Yuqoridagi misolda kompyuter nima qildi:
1. `char baho` (1 bayt) yozildi.
2. Keyin 8 baytlik `double` keldi. Lekin u 8 ga karrali manzildan boshlanishi kerak! Shuning uchun kompilyator `char` dan keyin **7 bayt bo'sh joy (padding)** tashladi.
3. Keyin `double` ni yozdi (8 bayt).
4. Oxirida `int urinishlar` (4 bayt) yozildi. Butun struktura hajmi eng katta elementga (8 ga) karrali bo'lishi uchun oxiriga yana **4 bayt bo'sh joy** qo'shildi.  
**Jami:** 1 + 7 (bo'sh) + 8 + 4 + 4 (bo'sh) = **24 bayt**.

### 6.3. Qanday qilib xotirani tejash mumkin?

Juda oddiy **"Oltin qoida"** mavjud: **Struktura ichidagi o'zgaruvchilarni hajmi bo'yicha kattasidan kichigiga qarab (yoki bir xil hajmdagilarni yonma-yon) joylashtiring!**

Keling, strukturani qayta yozamiz:
```cpp
struct OptimizatsiyaQilinganNatija {
    double ball;    // 8 bayt
    int urinishlar; // 4 bayt
    char baho;      // 1 bayt
};
```

Kompilyator buni qanday saqlaydi:
1. `double` (8 bayt) yozildi.
2. `int` (4 bayt) yozildi.
3. `char` (1 bayt) yozildi.
4. Oxirida struktura hajmini 8 ga karrali qilish uchun faqatgina **3 bayt bo'sh joy** qo'shildi.  
**Jami:** 8 + 4 + 1 + 3 (bo'sh) = **16 bayt**.

> **🏆 Natija:** Bitta tuzilmadan 8 bayt tejadik. Agar platformamizda millionta shunday yozuv bo'lsa, bu shunchaki qatorlarning o'rnini almashtirish orqali **8 Megabayt** tezkor xotirani tejash deganidir!


\newpage

# 3-bob. Obyektga yo‘naltirilgan dasturlash tushunchasi. Konstruktor va destruktor.

## 1. Obyektga Yo'naltirilgan Dasturlash (OOP) falsafasi

### 1.1. OOP nima va u nima uchun kerak?

Dasturlashni o'rganishni boshlaganingizda, odatda kodni yuqoridan pastga qarab qadamma-qadam bajariladigan buyruqlar ketma-ketligi sifatida yozasiz. Bunga **Protsedurali dasturlash** deyiladi. 

Aynan loyihalar kattalashgani sari ma'lumotlar va funksiyalarni alohida boshqarish qiyinlashib ketadi. Shu muammoni hal qilish uchun **Obyektga Yo'naltirilgan Dasturlash (OOP)** yuzaga kelgan. OOP — bu shunchaki yangi kod yozish usuli emas, balki muammoga butunlay yangicha qarash falsafasidir.

**Protsedurali dasturlashdan asosiy farqi:**
*   **Protsedurali dasturlashda:** "Dastur nima ish qilishi kerak?" degan savol birinchi o'rinda turadi.
*   **OOP da:** "Dastur qanday obyektlar ustida ishlaydi va ular bir-biri bilan qanday aloqa qiladi?" degan savol muhimroq.

### 1.2. Sinf (Class) va Obyekt (Object) tushunchalari

**Sinf (Class) — bu Qolip (Chizma)**  
Sinf bu — xuddi biror mahsulotning chizmasi yoki qolipi. U xotiradan joy egallamaydi.

**Obyekt (Object) — bu nusxa (haqiqiy mahsulot)**  
Obyekt — bu sinf asosida yaratilgan haqiqiy nusxa. U kompyuter xotirasidan aniq joy egallaydi.

```cpp
class Person {
    // sinf komponentlari
};

int main() {
    Person person; // Obyekt yaratish
}
```

### 1.3. Sinf a'zolari: atributlar va metodlar

Keling, talabalar ro'yxatini yurituvchi dastur misolida ko'rib chiqamiz.

```cpp
#include <iostream>
#include <string>

using namespace std;

// 1. Sinf (Qolip) yaratish
class Talaba {
public: // Ruxsat berish modifikatori
    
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
    // 2. Obyekt yaratish
    Talaba talaba1; 
    talaba1.ism = "Aziz";
    talaba1.yosh = 20;
    talaba1.ball = 85.5;

    Talaba talaba2;
    talaba2.ism = "Malika";
    talaba2.yosh = 19;

    talaba1.salomlashish();
    talaba2.salomlashish();

    return 0;
}
```

**🖥 Natija:**
```
Salom, mening ismim Aziz va men 20 yoshdaman.
Salom, mening ismim Malika va men 19 yoshdaman.
```

---

## 2. Obyektning hayot sikli: Konstruktor va Destruktor

### 2.1. Konstruktor nima?

**Konstruktor** — bu obyekt yaratilayotgan vaqtda avtomatik ravishda ishga tushadigan maxsus funksiyadir.

| Xususiyat | Konstruktor | Oddiy funksiya (Metod) |
| :--- | :--- | :--- |
| **Nomi** | Klass nomi bilan bir xil | Ixtiyoriy nom |
| **Qaytaruvchi turi** | Yo'q (hatto void ham emas) | Albatta bo'lishi shart |
| **Chaqirilishi** | Avtomatik (yaratilganda) | Qo'lda (`obj.func()`) |

```cpp
class Robot {
public:
    string name;

    Robot() {
        name = "Noma'lum Robot";
        cout << "Konstruktor ishladi! Robot yaratildi." << endl;
    }
};
```

### 2.2. Default (standart) konstruktor

Agar siz klass ichida umuman konstruktor yozmasangiz, kompilyator siz uchun bo'sh konstruktor yaratib beradi. Ammo bitta bo'lsa ham parametrli konstruktor yozsangiz, kompilyator yordam berishni to'xtatadi.

> **💡 Maslahat:** Agar parametrli konstruktor yozsangiz-u, lekin obyektni bo'sh yaratmoqchi bo'lsangiz (`Telefon t2;`), xatolik yuz beradi. Buning oldini olish uchun bo'sh konstruktorni ham o'zingiz yozishingiz kerak.

### 2.3. Initializer list (initsializatsiya ro'yxati)

C++ da har doim Initializer list usuli tavsiya etiladi, chunki u tezroq va `const` o'zgaruvchilar uchun yagona yo'ldir.

```cpp
// Tavsiya etilgan usul:
Student(string n, int a) : name(n), age(a) {
    // Tanasi bo'sh qolishi mumkin
}
```

### 2.4. `this` ko'rsatkichi

`this` — obyektning o'z-o'ziga murojaat qilish usuli.

```cpp
Talaba(string ism, int yosh) {
    this->ism = ism;   // this->ism bu obyektning atributi
    this->yosh = yosh;
}
```

### 2.5. Destruktor (obyektning o'lishi)

**Destruktor** — obyekt xotiradan o'chib ketayotganda ishlaydigan eng oxirgi funksiyadir. Uning nomi `~` belgisi bilan boshlanadi.

```cpp
~Mashina() {
    cout << "[-] " << rusumi << " obyekti o'chirildi." << endl;
}
```


\newpage

# 4-bob. Inkapsulyatsiya (Encapsulation) prinsipi. getter va setter funksiyalari.

## 1. Inkapsulyatsiya (Encapsulation)

### 1.1. Encapsulation tamoyili nima va nima uchun `private` tavsiya etiladi?

Dasturlashda **Encapsulation** — bu ma'lumotlarni va u ma'lumotlar bilan ishlovchi funksiyalarni bitta "qobiqqa" (klassga) o'rash hamda ularni tashqi aralashuvdan himoya qilishdir.

### Nima uchun `private` qilish kerak? (Hayotiy misol)

Tasavvur qiling, sizda **"Hamyon"** degan klass bor. Unda `int pul_miqdori` degan o'zgaruvchi bor.

*   Agar u `public` bo'lsa, istalgan odam (dasturning istalgan qismi) hamyoningizni ochib, ichidagi pulni o'zgartirishi mumkin.
*   Agar u `private` bo'lsa, unga hech kim to'g'ridan-to'g'ri tega olmaydi. Pul qo'shish yoki olish uchun faqat siz ruxsat bergan "tugmalar" (metodlar) orqali ishlashga majbur bo'ladi.

### `private` saqlashning 3 ta asosiy sababi:

1.  **Nazorat (Control):** Foydalanuvchi ma'lumotni noto'g'ri o'zgartirib qo'ymasligi uchun.
2.  **Xavfsizlik (Security):** Klassning ichki ishlash mexanizmini yashirasiz.
3.  **O'zgartirish osonligi (Flexibility):** Klass ichidagi o'zgaruvchi nomini o'zgartirsangiz ham, tashqi dunyo bunga bog'liq bo'lmaydi.

```cpp
class BankHisobi {
private:
    double balans; // Tashqaridan ko'rinmaydi

public:
    double getBalans() {
        return balans;
    }
};
```

---

## 2. Getter va Setter funksiyalari

**Getter** — bu `private` o'zgaruvchining qiymatini **faqat o'qish** uchun xizmat qiladigan funksiya.
**Setter** — bu `private` o'zgaruvchining qiymatini **o'zgartirish** uchun xizmat qiladigan funksiya.

```cpp
#include <iostream>
#include <string>
using namespace std;

class Shaxs {
private:
    string ism; // Maxfiy o'zgaruvchi

public:
    // SETTER
    void setIsm(string n) {
        ism = n;
    }

    // GETTER
    string getIsm() {
        return ism;
    }
};

int main() {
    Shaxs odam;
    odam.setIsm("Ali"); 
    cout << "Ismi: " << odam.getIsm(); 
    return 0;
}
```

**🖥 Natija:**
```
Ismi: Ali
```

> **💡 Maslahat:** Setter funksiyasi ichida biz **nazorat** o'rnata olamiz. Masalan, ism bo'sh bo'lmasligini tekshirishimiz mumkin.

### 2.1. Ma'lumotlarni tekshirish (Validation)

Tasavvur qiling, bizda `User` klassi bor va uning yoshi hech qachon manfiy bo'lishi mumkin emas:

```cpp
#include <iostream>
using namespace std;

class User {
private:
    int yosh;

public:
    void setYosh(int y) {
        if (y >= 0 && y <= 150) { 
            yosh = y;
            cout << "Yosh muvaffaqiyatli saqlandi." << endl;
        } else {
            cout << "XATO: Noto'g'ri yosh kiritildi!" << endl;
        }
    }

    int getYosh() {
        return yosh;
    }
};

int main() {
    User prof;
    prof.setYosh(-5);  
    prof.setYosh(35);  
    return 0;
}
```

**🖥 Natija:**
```
XATO: Noto'g'ri yosh kiritildi!
Yosh muvaffaqiyatli saqlandi.
```

---

## 3. `this` ko'rsatkichi (pointer)

### 3.1. `this` nima?

`this` — bu **hozirgi vaqtda ishlayotgan obyektning xotiradagi manzili**.

> **💡 Eslatma:** `this` — bu obyektning o'z-o'ziga ishora qilishi. U har doim klassning **metodlari ichidagina** mavjud bo'ladi.

### 3.2. Ismlar to'qnashuvi (Naming Conflict)

Agar parametr nomi va atribut nomi bir xil bo'lsa, `this->` orqali ularni ajratamiz.

```cpp
class Talaba {
public:
    string ism;

    void setIsm(string ism) {
        // this->ism — bu klassning a'zosi
        // ism — bu funksiyaga kelgan parametr
        this->ism = ism; 
    }
};
```

### 3.3. Method Chaining — Metodlar zanjiri

Bu usul metodlarni xuddi zanjirdek bir-biriga ulab yuborish imkonini beradi.

**Zanjirli usul:**
```cpp
myRobot.setName("Titan").setVersion(2.0).setPower(100);
```

Buning uchun funksiya oxirida `return *this;` (mening o'zimni qaytar) deb yozish kerak.

```cpp
#include <iostream>
#include <string>
using namespace std;

class Robot {
private:
    string name;
    int power;

public:
    Robot& setName(string name) {
        this->name = name;
        return *this; 
    }

    Robot& setPower(int power) {
        this->power = power;
        return *this; 
    }

    void info() {
        cout << name << " quvvati: " << power << "%" << endl;
    }
};

int main() {
    Robot bot;
    bot.setName("Optimus").setPower(95).info();
    return 0;
}
```

**🖥 Natija:**
```
Optimus quvvati: 95%
```


\newpage

# 5-bob. Nomlar fazosi (Namespace). Loyiha arxitekturasi (.h va .cpp).

C++ dasturlash tilida loyiha kattalashgan sayin, barcha kodni bitta faylga yozish usuli o'z samaradorligini yo'qota boshlaydi. Kodni mantiqiy bo'laklarga — **modullarga** ajratish zamonaviy dasturlashning eng muhim tamoyillaridan biridir. 

Bu jarayon C++ da asosan **sarlavha fayllari (.h)** va **manba fayllari (.cpp)** orqali amalga oshiriladi. Shuningdek, turli modullar bir-biri bilan to'qnashmasligi uchun **nomlar fazosi (namespace)** mexanizmi qo'llaniladi. Ushbu bobda biz kodni modullarga ajratish, loyiha arxitekturasi va nomlar fazosi tushunchalarini batafsil ko'rib chiqamiz.

---

## 1. Nima uchun kodni bo'lish kerak?

### 1.1. Muammo: hamma narsa bitta faylda

Tasavvur qiling, sizda katta bir kutubxona bor. Agar hamma kitoblar bitta katta zalda aralash yotgan bo'lsa, kerakli kitobni topish azobga aylanadi. Dasturlashda ham xuddi shunday: agar barcha kodlarni faqat bitta `main.cpp` faylga yozsak, loyiha kattalashgan sayin uni boshqarish deyarli imkonsiz bo'lib qoladi.

**Bitta faylda ishlashning kamchiliklari:**
*   **O'qish qiyinligi:** Minglab qatorlik faylda kerakli funksiyani topish qiyin.
*   **Jamoaviy ishlash:** Bir nechta dasturchi bitta faylda bir vaqtda ishlasa, doimo to'qnashuvlar (merge conflict) yuzaga keladi.
*   **Kompilyatsiya sekinligi:** Bitta belgini o'zgartirsangiz ham, butun loyiha qaytadan kompilyatsiya qilinadi.

### 1.2. Modullarga ajratish nima?

**Modullarga ajratish (Modularization)** — bu dasturni mantiqiy bo'laklarga (fayllarga) bo'lib chiqishdir. Har bir modul o'ziga tegishli vazifani bajaradi.

**Afzalliklari:**
*   **Tartib va tuzilma:** Har bir fayl aniq bir vazifaga javob beradi.
*   **Qayta foydalanish:** Yozilgan modulni boshqa loyihalarda ishlatish mumkin.
*   **Tez kompilyatsiya:** Faqat o'zgartirilgan fayl qayta kompilyatsiya qilinadi.

### 1.3. C++ da modullashtirish tizimi

| Fayl turi | Kengaytmasi | O'xshatma | Vazifasi |
| :--- | :--- | :--- | :--- |
| **Sarlavha (Header)** | `.h` yoki `.hpp` | Mundarija | **Deklaratsiya** — nima borligini e'lon qilish |
| **Manba (Source)** | `.cpp` | Kitob matni | **Realizatsiya** — qanday ishlashini yozish |

---

## 2. Sarlavha va manba fayllari

### 2.1. Sarlavha fayli (.h) — “Nima bor?”

Sarlavha faylida quyidagilar yoziladi:
*   Funksiya prototiplari.
*   Sinf deklaratsiyalari.
*   Konstantalar va makroslar.

> **⚠️ Diqqat:** Sarlavha faylida odatda funksiya tanasi (mantiqi) yozilmaydi.

### 2.2. Manba fayli (.cpp) — “Qanday ishlaydi?”

Manba faylida sarlavha faylida va'da berilgan funksiyalarning **ichki mantiqi** yoziladi.

### 2.3. Amaliy misol: Matematik amallar moduli

**1. `math_utils.h` — Deklaratsiya:**
```cpp
#pragma once  // Header guard

int qoshish(int a, int b);
int ayirish(int a, int b);
```

**2. `math_utils.cpp` — Realizatsiya:**
```cpp
#include "math_utils.h"

int qoshish(int a, int b) {
    return a + b;
}

int ayirish(int a, int b) {
    return a - b;
}
```

**3. `main.cpp` — Foydalanish:**
```cpp
#include <iostream>
#include "math_utils.h"

int main() {
    std::cout << "Yig'indi: " << qoshish(10, 5) << std::endl;
    return 0;
}
```

**🖥 Natija:**
```
Yig'indi: 15
```

---

## 3. Header Guard — Sarlavha himoyasi

### 3.1. Muammo: takroriy ulash

Agar bitta sarlavha fayli bir nechta joyda ulanganda, kompilyator uni qayta-qayta o'qiydi va "nomlar takrorlandi" degan xato beradi.

### 3.2. Zamonaviy usul: `#pragma once`

`#pragma once` — kompilyatorga “ushbu faylni butun loyiha davomida faqat bir marta o'qi” deb buyruq beradi.

```cpp
#pragma once
// Kodlar bu yerda...
```

> **💡 Maslahat:** Bugungi kunda `#pragma once` standart amaliyotga aylangan va barcha zamonaviy loyihalarda foydalaniladi.

---

## 4. Sinflarni modullarga ajratish

### 4.1. Sinf deklaratsiyasi (.h)
```cpp
#pragma once
#include <string>

class Talaba {
private:
    std::string ism;
public:
    Talaba(std::string ism_k);
    void malumotniChiqar();
};
```

### 4.2. Sinf realizatsiyasi (.cpp)
Metodlar oldidan `SinfNomi::` (Scope resolution) qo'shish shart.
```cpp
#include "Talaba.h"
#include <iostream>

Talaba::Talaba(std::string ism_k) : ism(ism_k) {}

void Talaba::malumotniChiqar() {
    std::cout << "Talaba: " << ism << std::endl;
}
```

---

## 5. Nomlar fazosi (Namespace)

### 5.1. Muammo: nomlar to'qnashuvi

Turli kutubxonalarda bir xil nomli funksiyalar bo'lishi mumkin. Masalan, `Square::calculate()` va `Circle::calculate()`.

### 5.2. Namespace yaratish
```cpp
namespace Geometriya {
    double yuzaniHisobla(double a) { return a * a; }
}

// Foydalanish:
double yuzi = Geometriya::yuzaniHisobla(5.0);
```

### 5.3. `using` direktivasi
*   `using namespace std;` — Butun boshli guruhni ochish (H faylda ishlatish taqiqlanadi!).
*   `using std::cout;` — Faqat kerakli elementni ochish.
*   `std::cout` — To'liq nom bilan murojaat qilish (eng xavfsiz yo'l).

---

## 6. Loyiha fayllari tuzilishi

Professional loyiha tuzilmasi odatda quyidagicha bo'ladi:
```
Loyiha/
├── include/          # Sarlavha fayllari (.h)
├── src/              # Manba fayllari (.cpp)
└── main.cpp          # Kirish nuqtasi
```

---

## 7. Xulosa va tavsiyalar

### 7.1. Eng ko'p yo'l qo'yiladigan xatolar
1.  **Nuqtali vergul:** Sinf deklaratsiyasidan keyin `};` ni unutish.
2.  **`::` operatori:** `.cpp` faylida `SinfNomi::` ni tashlab ketish.
3.  **`.h` faylda `using namespace std;`:** Bu boshqa fayllarda kutilmagan nomlar to'qnashuviga olib keladi.

### 7.2. Mustaqil mashq
`Kitob` sinfini modullarga ajrating (`Kitob.h`, `Kitob.cpp`). Barchasini `Kutubxona` namespace ichiga joylashtiring va `main.cpp` da foydalanib ko'ring.


\newpage

# 6-bob. Operatorlarni qayta yuklash (Operator Overloading)

C++ dasturlash tilida kompilyator faqat asosiy tiplar (`int`, `float`, `double`, `char`) ustida qanday amal bajarishni "biladi". Masalan, `5 + 10` deganda u protsessorga "qo'shish" buyrug'ini berishni tushunadi. 

Lekin siz yaratgan sinf (class) yoki struktura (struct) — bu murakkab tuzilma bo'lib, kompilyator ikki "Talaba" ni yoki ikki "Koordinata" ni qo'shish deganda nima qilish kerakligini avtomat ravishda bilmaydi. **Operatorlarni qayta yuklash (Operator Overloading)** — bu kompilyatorga "Mening sinfim uchun `+` belgisi ishlatilganda aynan mana shu mantiqiy funksiyani ishga tushir" deb o'rgatish mexanizmidir.

---

## 1. Operatorlarni qayta yuklash tushunchasi

### 1.1. Muammo: sinflar ustida amallar

Oddiy sonlar ustida amallar bajarish juda oson:
```cpp
int a = 10, b = 5;
int c = a + b;     // 15 — kompilyator buni tushunadi
bool d = (a == b); // false — buni ham tushunadi
```

Lekin o'zimiz yaratgan sinf bilan shunday qilsak, kompilyator xato beradi:
```cpp
class Point {
public:
    int x, y;
    Point(int xVal, int yVal) : x(xVal), y(yVal) {}
};

int main() {
    Point p1(10, 20);
    Point p2(5, 15);

    // Point p3 = p1 + p2;  // ❌ XATO! Kompilyator buni tushunmaydi
}
```

### 1.2. Yechim: operatorni qayta yuklash

**Operatorlarni qayta yuklash** — bu mavjud operatorlarga (`+`, `-`, `==`, `<<` va boshqalar) o'z sinflarimiz uchun yangi ma'no berish imkoniyatidir.

```cpp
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
    p3.chopEtish();  
    return 0;
}
```

**🖥 Natija:**
```
Natija: (15, 35)
```

### 1.3. Orqa fonda nima sodir bo'ladi?

`p3 = p1 + p2;` yozganimizda, kompilyator orqa fonda quyidagi funksiyani chaqiradi:
`p3 = p1.operator+(p2);`

Bu yerda:
*   `p1` — funksiyani chaqirayotgan obyekt (`this` orqali).
*   `+` — funksiya nomi (`operator+`).
*   `p2` — argument sifatida berilayotgan obyekt.

---

## 2. Sintaksis va asosiy qoidalar

### 2.1. Umumiy sintaksis

```cpp
Qaytaruvchi_Tur operatorBelgi (Argumentlar) {
    // Amallar mantiqi
}
```

### 2.2. Qayta yuklanishi mumkin bo'lgan operatorlar

C++ da faqat tilda mavjud bo'lgan operatorlarni qayta yuklash mumkin.

**Qayta yuklanishi MUMKIN bo'lganlar:**
`+` `-` `*` `/` `%` `^` `&` `|` `~` `!` `=` `<` `>` `+=` `-=` `*=` `/=` `%=` `^=` `&=` `|=` `<<` `>>` `<<=` `>>=` `==` `!=` `<=` `>=` `&&` `||` `++` `--` `[]` `()` `->` `new` `delete`

**Qayta yuklanishi MUMKIN BO'LMAGANlar:**
`::` (scope resolution), `.` (a'zo murojaat), `.*` (a'zo ko'rsatkich murojaat), `?:` (shartli operator), `sizeof`, `typeid`

> **⚠️ Muhim qoida:**
> 1. Yangi belgilar (`@`, `$`) qo'shib bo'lmaydi.
> 2. Operandlar sonini o'zgartirib bo'lmaydi (`+` har doim 2 ta operandli).
> 3. Ustuvorlik tartibini (priority) o'zgartirib bo'lmaydi.

---

## 3. Member vs Global funksiya

### 3.1. Qachon global funksiya kerak?

Agar operatorning **chap tomoni** sizning sinfingiz bo'lmasa, global funksiya kerak bo'ladi. Masalan, `10 + p1` holatida `10` (int) ichida `operator+` yo'q.

```cpp
#include <iostream>

class Point {
private:
    int x, y;
public:
    Point(int xVal = 0, int yVal = 0) : x(xVal), y(yVal) {}

    void show() { std::cout << "(" << x << ", " << y << ")\n"; }

    // Friend e'loni (private maydonlarga kirish uchun)
    friend Point operator+(int son, const Point& obj);
};

// GLOBAL FUNCTION: int + Point
Point operator+(int son, const Point& obj) {
    return Point(son + obj.x, son + obj.y);
}

int main() {
    Point p1(5, 5);
    Point p2 = 10 + p1;
    p2.show();
    return 0;
}
```

**🖥 Natija:**
```
(15, 15)
```

---

## 4. `<<` va `>>` operatorlari (Oqimlar)

O'zimiz yaratgan obyektni `cout` orqali chiqarish uchun `<<` operatorini doimo **global** funksiya sifatida yuklaymiz.

```cpp
#include <iostream>

class Point {
private:
    int x, y;
public:
    Point(int xVal = 0, int yVal = 0) : x(xVal), y(yVal) {}

    friend std::ostream& operator<<(std::ostream& os, const Point& obj);
};

std::ostream& operator<<(std::ostream& os, const Point& obj) {
    os << "Point(" << obj.x << ", " << obj.y << ")";
    return os; // Zanjir (chain) uchun
}

int main() {
    Point p1(10, 20);
    std::cout << "Natija: " << p1 << std::endl;
    return 0;
}
```

**🖥 Natija:**
```
Natija: Point(10, 20)
```

---

## 5. O'zlashtirish operatori (`=`) va Nusxalash

### 5.1. Muammo: Shallow Copy (Yuzaki nusxa)

Dinamik xotira (`new`) ishlatilganda, standart `=` operatori faqat ko'rsatkichni nusxalaydi. Bu ikki obyekt bitta joyga ishora qilishiga va xatolarga olib keladi.

### 5.2. Yechim: Deep Copy (Chuqur nusxa)

```cpp
class Massiv {
    int* data;
    int hajm;
public:
    Massiv(int n) : hajm(n) { data = new int[n]; }
    ~Massiv() { delete[] data; }

    // O'zlashtirish operatori (Deep Copy)
    Massiv& operator=(const Massiv& boshqa) {
        if (this == &boshqa) return *this; // O'ziga o'zini tekshirish

        delete[] data; // Eski xotirani o'chirish
        hajm = boshqa.hajm;
        data = new int[hajm]; // Yangi xotira
        for (int i = 0; i < hajm; i++) data[i] = boshqa.data[i];

        return *this;
    }
};
```

---

## 6. Inkrement va dekrement (`++`, `--`)

Prefiks va postfiks turlarini ajratish uchun postfiksga bo'sh `int` parametri qo'shiladi.

```cpp
class Counter {
    int qiymat;
public:
    Counter(int v = 0) : qiymat(v) {}

    // PREFIKS: ++c
    Counter& operator++() {
        ++qiymat;
        return *this;
    }

    // POSTFIKS: c++
    Counter operator++(int) {
        Counter eski = *this;
        ++qiymat;
        return eski;
    }
};
```

---

## 7. Amaliy loyiha — Kasrlar (Fraction) sinfi

Matematik kasrlar (`1/2`, `3/4`) bilan ishlovchi to'liq sinf namunasi:

```cpp
#include <iostream>
using namespace std;

class Fraction {
    int surat, maxraj;

    void qisqartir() {
        int a = abs(surat), b = abs(maxraj);
        while (b) { int t = b; b = a % b; a = t; }
        surat /= a; maxraj /= a;
    }

public:
    Fraction(int s = 0, int m = 1) : surat(s), maxraj(m) {
        if (maxraj == 0) throw invalid_argument("Maxraj 0!");
        qisqartir();
    }

    Fraction operator+(const Fraction& f) const {
        return Fraction(surat * f.maxraj + f.surat * maxraj, maxraj * f.maxraj);
    }

    friend ostream& operator<<(ostream& os, const Fraction& f) {
        os << f.surat << "/" << f.maxraj;
        return os;
    }
};

int main() {
    Fraction a(1, 2), b(1, 3);
    cout << a << " + " << b << " = " << (a + b) << endl;
    return 0;
}
```

**🖥 Natija:**
```
1/2 + 1/3 = 5/6
```

---

## 8. Xulosa jadvali

| Operator | Qaytarish turi | Joylashuvi |
| :--- | :--- | :--- |
| `+`, `-`, `*` | Yangi obyekt | Member / Global |
| `+=`, `-=` | `SinfNomi&` | Member |
| `==`, `!=` | `bool` | Member |
| `=`, `[]`, `()` | Referens/Obyekt | Faqat Member |
| `<<`, `>>` | Oqim referensi | Faqat Global |

> **🏆 Oltin qoida:** Operatorlarni qayta yuklayotganda mantiqni o'zgartirmang. `+` har doim mantiqan qo'shish amalini bajarishi kerak.


\newpage

# 7-bob. Class ichidagi static o‘zgaruvchi va metodlar. const metodlar va o‘zgarmas obyektlar.

Ushbu bobda C++ tilining `static` va `const` kalit so'zlari batafsil ko'rib chiqiladi. `static` a'zolar barcha obyektlarga umumiy bo'lgan resurslarni saqlash uchun xizmat qiladi, `const` esa ma'lumotlarning o'zgarmasligini kafolatlaydi va kutilmagan xatolarning oldini oladi.

---

## 1. Static tushunchasi — nima va nima uchun?

### 1.1. Muammo: har bir obyektning o'z nusxasi

Odatda, har bir obyekt o'zining alohida maydonlariga ega bo'ladi. Ammo ba'zan barcha obyektlarga umumiy bo'lgan bitta o'zgaruvchi kerak bo'ladi.

**Hayotiy misol:** Universitetdagi talabalar sonini saqlash uchun har bir `Talaba` obyektida alohida hisoblagich tutish mantiqsiz. Bu ma'lumot sinfning o'ziga tegishli — demak, u **static** bo'lishi lozim.

### 1.2. Static o'zgaruvchi xotirada qayerda joylashadi?

C++ dasturi xotirani uchta hududga ajratadi:
*   **Stack:** lokal o'zgaruvchilar saqlanadi; funksiya tugashi bilan yo'qoladi.
*   **Heap:** `new` orqali ajratilgan dinamik xotira; dasturchi tomonidan boshqariladi.
*   **Data Segment:** `static` o'zgaruvchilar aynan shu yerda joylashadi; dastur boshidan oxirigacha yashaydi.

> **💡 Eslatma:** Static o'zgaruvchi barcha obyektlar uchun **yagona manzilda** saqlanadi va dastur tugaguncha mavjud bo'ladi.

### 1.3. Static qachon ishlatiladi?
1.  **Umumiy holat boshqaruvi:** yaratilgan obyektlar soni, umumiy resurslar.
2.  **Singleton namunasi:** dastur davomida faqat bitta nusxada mavjud bo'ladigan sinf.
3.  **Yordamchi funksiyalar:** obyektsiz chaqiriladigan matematik yoki utilit metodlar.
4.  **Sinf darajasidagi konstantalar:** `static const` yoki `static constexpr` qiymatlar.

---

## 2. Static o'zgaruvchilar

### 2.1. E'lon va ta'rif qoidasi

Static o'zgaruvchi **sinf ichida e'lon** qilinadi, lekin **sinf tashqarisida ta'rif** beriladi:

```cpp
class Talaba {
    static int jami;        // e'lon (sinf ichida)
public:
    Talaba()  { ++jami; }
    ~Talaba() { --jami; }
    static int getJami() { return jami; }
};

int Talaba::jami = 0;       // ta'rif (sinf tashqarisida)
```

> **⚠️ Muhim qoida:** Ta'rif sinf ichida yozilsa, o'zgaruvchi ko'p marta yaratiladi (agar sarlavha fayli bir nechta joyda ulanganda) va kompilyatsiya xatosi beradi.

### 2.2. Amaliy misol: obyekt hisoblagich

```cpp
#include <iostream>
#include <string>
using namespace std;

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
    { 
        Talaba a("Alisher"), b("Malika"), c("Jasur");
        cout << "Jami: " << Talaba::getJami() << endl; 
    } 
    cout << "Blokdan keyin: " << Talaba::getJami() << endl;
    return 0;
}
```

**🖥 Natija:**
```
Jami: 3
Blokdan keyin: 0
```

### 2.3. Static o'zgaruvchi qoidalari

| Qoida | Izoh |
| :--- | :--- |
| **Sinf ichida faqat e'lon** | `static int x;` — xotira hali ajratilmagan |
| **Sinf tashqarisida ta'rif** | `int ClassName::x = 0;` — bu majburiy |
| **Dastur davomida yashaydi** | Hech qachon yo'q qilinmaydi |
| **`::` orqali kirish** | `ClassName::variable` yoki `obj.variable` |
| **`this` ko'rsatkichi yo'q** | Hech qanday obyektga bog'liq emas |

---

## 3. Static metodlar

### 3.1. Static metod nima?

Static metodlar sinfning o'ziga tegishli bo'lib, hech qanday konkret obyektga bog'lanmaydi. Ularni sinf nomi orqali chaqirish mumkin.

**Asosiy cheklovlari:**
*   **`this` ko'rsatkichi yo'q.**
*   **Oddiy a'zolarga kira olmaydi** (chunki ular obyektga bog'liq).
*   **Faqat static a'zolar bilan ishlaydi.**

### 3.2. Amaliy misol: Singleton namunasi

**Singleton** — dastur davomida faqat bitta nusxada mavjud bo'ladigan sinf (masalan: konfiguratsiya).

```cpp
class Konfig {
    Konfig() = default; // Private konstruktor
    static Konfig* misol;
public:
    static Konfig* getInstance() {
        if (!misol) misol = new Konfig();
        return misol;
    }
};

Konfig* Konfig::misol = nullptr;
```

---

## 4. const metodlar

### 4.1. const metod nima?

`const` metod — bu sinf obyektini **o'zgartirmasligini kafolat beruvchi** metod.

```cpp
class Raqam {
    int qiymat;
public:
    int get() const { return qiymat; }   // OK: o'qiydi
    void set(int v) { qiymat = v; }      // ERROR if called on const object
};
```

### 4.2. const metodda nima mumkin, nima emas?

| Amal | Holati | Sababi |
| :--- | :--- | :--- |
| **A'zoni o'qish** | ✅ Mumkin | O'zgartirmaydi |
| **A'zoni o'zgartirish** | ❌ Taqiqlangan | const kafolatini buzadi |
| **Static a'zoni o'zgartirish** | ✅ Mumkin | Ular `this`ga bog'liq emas |
| **mutable a'zoni o'zgartirish**| ✅ Mumkin | `mutable` — maxsus istisno |

---

## 5. O'zgarmas (const) obyektlar

### 5.1. const obyekt nima?

`const` bilan yaratilgan obyektni umuman o'zgartirib bo'lmaydi. Bunday obyektda faqat `const` metodlarni chaqirish mumkin.

```cpp
const Tortburchak t(4.0, 6.0);
cout << t.yuza();        // ✅ yuza() — const
// t.kattalashtir(2);    // ❌ XATO!
```

### 5.2. const referens parametrlar

Professional C++ kodda katta obyektlar **const referens** orqali uzatiladi:
`void chiqar(const Tortburchak& t);`

> **🏆 Oltin qoida:** `const referens` = **Tezlik** (nusxa yo'q) + **Xavfsizlik** (o'zgartirish mumkin emas).

---

## 6. mutable kalit so'zi

`mutable` — `const` metod ichida ham o'zgarishiga ruxsat beriladigan maxsus kalit so'z. Odatda **kesh (cache)** yoki **statistika** uchun ishlatiladi.

**Amaliy misol:**
```cpp
class Doira {
    double radius;
    mutable double kesh = 0.0;
    mutable bool hisoblangan = false;
public:
    double yuza() const {
        if (!hisoblangan) {
            kesh = 3.14159 * radius * radius;
            hisoblangan = true;
        }
        return kesh;
    }
};
```

---

## 7. static const va constexpr

Sinf darajasidagi konstantalarni e'lon qilishning eng yaxshi usuli:

```cpp
class Matematik {
public:
    static const int MAKSIMUM = 1000;
    static constexpr double PI = 3.14159;
};
```

| Xususiyat | static const | static constexpr |
| :--- | :--- | :--- |
| **Hisoblash vaqti** | Runtime yoki Compile-time | Faqat Compile-time |
| **Tavsiya** | Eski kodlar uchun | ✅ Zamonaviy C++ uchun |

---

## 8. Mashqlar

1.  **📝 Mashq 1 (Oson):** `jami_nusxalar` static o'zgaruvchisiga ega `Hisoblagich` sinfini yarating. Konstruktor va destruktor orqali uning qiymatini boshqaring.
2.  **📝 Mashq 2 (O'rta):** `const` metodlar bilan 2D matritsa sinfini yozing.
3.  **📝 Mashq 3 (Qiyin):** `static` va `mutable` ni birgalikda qo'llab, veb-sahifa yuklovchi va natijani keshga saqlovchi mexanizmni amalga oshiring.


\newpage

# 8-bob. Merosxo‘rlik tushunchasi. Kodni qayta ishlatish (Reusability).

C++ dasturlash tilida **merosxo'rlik (inheritance)** — bu bir klassning boshqa klassning xususiyatlari va metodlarini o'zlashtirishi imkonini beradigan mexanizm hisoblanadi. Bu OOP (Object Oriented Programming) ning asosiy tamoyillaridan biri bo'lib, u **kodni qayta ishlatish (code reuse)** va klasslar o'rtasida mantiqiy ierarxiya yaratish imkonini beradi.

Oddiy qilib aytganda, yangi klass yaratishda hamma narsani boshidan yozish shart emas. Agar oldindan yaratilgan klass sizga kerakli funksionallikni allaqachon bajarayotgan bo'lsa, yangi klass o'sha klassdan **meros olishi** mumkin.

Bu jarayonda ikki asosiy tushuncha mavjud:
*   **Base class (bazaviy klass)** — xususiyatlari meros qilib olinadigan "ota" klass.
*   **Derived class (hosila klass)** — bazaviy klassdan meros oladigan "farzand" klass.

---

## 1. Merosxo'rlik nima uchun kerak?

### 1.1. U dasturlashdagi qanday asosiy muammolarni hal qiladi?

1.  **Kodni qayta ishlatish (Code Reusability):** Har bir obyekt uchun bir xil kodni qayta-qayta yozavermaslik uchun, umumiy xususiyatlar bitta asosiy sinfga jamlanadi. Boshqa sinflar esa shu kodni shunchaki meros qilib oladi.
2.  **Kod takrorlanishining oldini olish (DRY):** Faqat asosiy sinfdagi kodni o'zgartirish kifoya qiladi, bu esa butun tizim bo'ylab xatolar (bug) kelib chiqish ehtimolini kamaytiradi.
3.  **Mantiqiy ierarxiya:** Dastur arxitekturasini real hayotdagi obyektlar munosabatiga moslashtirishga yordam beradi. Masalan, "Mashina - bu Transport vositasi" (**is-a** munosabati).

### 1.2. Asosiy sinf va Hosila sinf

OOP da sinflar iyerarxiyasi daraxtsimon tuzilmani tashkil qiladi:

*   **Asosiy sinf (Base/Parent):** Umumiy bo'lgan xususiyatlar va metodlarni o'zida jamlagan "shablon". U o'zining "farzandlarini" bilmaydi.
*   **Hosila sinf (Derived/Child):** Ota sinfning barcha ruxsat etilgan a'zolarini tayyor holda oladi va o'zining o'ziga xos yangi xususiyatlarini qo'shadi.

---

## 2. C++ da merosxo'rlik sintaksisi

C++ da merosxo'rlik quyidagi ko'rinishda yoziladi:

```cpp
class HosilaKlass : ruxsat_darajasi OtaKlass {
    // Qo'shimcha a'zolar
};
```

### 2.1. Amaliy misol

Tasavvur qiling, sizda `Inson` va `Talaba` sinflari bor. Har bir talaba baribir inson hisoblanadi.

```cpp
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

    talaba1.malumotKorsat(); 
    talaba1.oqishJoyi();     

    return 0;
}
```

**🖥 Natija:**
```
Ismi: Aziz, Yoshi: 20
Aziz TATU da o'qiydi.
```

---

## 3. Ruxsat berish darajalari va meros olish turlari

### 3.1. Sinf a'zolarining ruxsat darajalari

Asosiy sinf ichida ma'lumotlar 3 xil darajada bo'lishi mumkin:
*   **public:** Hamma joydan murojaat qilish mumkin.
*   **private:** Faqat o'sha sinf ichidan murojaat qilinadi. Hosila sinf bunga **to'g'ridan-to'g'ri** kira olmaydi.
*   **protected:** Tashqaridan (main dan) yopiq, lekin **hosila sinflar ichidan** ochiq bo'ladi.

### 3.2. Meros olish turlari (Inheritance Mode)

| Ota sinfdagi a'zo | public meros bo'lganda | protected meros bo'lganda | private meros bo'lganda |
| :--- | :--- | :--- | :--- |
| **public** | public bo'lib qoladi | protected ga aylanadi | private ga aylanadi |
| **protected** | protected bo'lib qoladi | protected bo'lib qoladi | private ga aylanadi |
| **private** | Murojaat qilib bo'lmaydi | Murojaat qilib bo'lmaydi | Murojaat qilib bo'lmaydi |

> **💡 Eslatma:** Amaliyotda 95% hollarda **public** meros olish turidan foydalaniladi.

### 3.3. Amaliy kod misoli (`protected` qanday ishlaydi?)

```cpp
#include <iostream>
#include <string>
using namespace std;

class Shaxs {
private:
    string maxfiyParol; // Hosila sinf bunga to'g'ridan-to'g'ri kira OLMAYDI
protected:
    int yosh; // Hosila sinf kira oladi, lekin main() kira olmaydi
public:
    string ism;
    void parolOrnat(string p) { maxfiyParol = p; }
};

class Oqituvchi : public Shaxs {
public:
    void malumotKirit() {
        ism = "Alisher";   // OK (public)
        yosh = 35;         // OK (protected)
        // maxfiyParol = "123"; // XATO! (private)
        parolOrnat("12345"); // OK (public metod orqali)
    }
    void korsatish() {
        cout << "Ism: " << ism << ", Yosh: " << yosh << endl;
    }
};

int main() {
    Oqituvchi ustoz;
    ustoz.ism = "Vali"; // OK
    // ustoz.yosh = 40; // XATO! main() uchun protected a'zo yopiq.
    ustoz.malumotKirit();
    ustoz.korsatish();
    return 0;
}
```

---

## 4. Konstruktor va Destruktorlarning ishlash ketma-ketligi

Merosxo'rlik zanjirida ob'yektning hayot tsikli qat'iy qonuniyat asosida ishlaydi.

### 4.1. Konstruktorlarning ishlash tartibi (Yuqoridan pastga)
Hosila sinfdan obyekt yaratilganda:
1.  **Asosiy sinf (Base)** konstruktori ishga tushadi.
2.  **Hosila sinf (Derived)** konstruktori ishlaydi.
*Sababi: Hosila sinf tayyor bo'lishi uchun avval ota sinfdan kelgan qism poydevor sifatida tayyor bo'lishi kerak.*

### 4.2. Destruktorlarning ishlash tartibi (Pastdan yuqoriga)
Obyekt xotiradan o'chirilayotganda:
1.  **Hosila sinf (Derived)** destruktori ishlaydi.
2.  **Asosiy sinf (Base)** destruktori ishlaydi.

### 4.3. Muhim qoida: parametrli konstruktorlar
Agar ota sinf parametrli konstruktorga ega bo'lsa, uni hosila sinfning **initializer list** qismida chaqirish shart:

```cpp
class Asosiy {
public:
    Asosiy(int x) { cout << "Asosiy: " << x << endl; }
};

class Hosila : public Asosiy {
public:
    Hosila(int x, int y) : Asosiy(x) { 
        cout << "Hosila: " << y << endl; 
    }
};
```

---

## 5. Metodlarni qayta aniqlash (Method Overriding)

Hosila sinf ota sinfdagi metodni xuddi o'sha nom bilan qaytadan yozishi **Method Overriding** deb ataladi.

### 5.1. Asosiy sinfdagi asl metodga murojaat
Override qilingan metoddan ota sinfning metodini chaqirish uchun **Scope Resolution Operator (::)** ishlatiladi.

### 5.2. Amaliy kod misoli

```cpp
#include <iostream>
using namespace std;

class Hayvon {
public:
    void ovozChiqarish() { cout << "Hayvon ovozi..." << endl; }
};

class Kuchuk : public Hayvon {
public:
    // Method Overriding
    void ovozChiqarish() { cout << "Vov-vov!" << endl; }

    void otaOvoziniChaqir() {
        Hayvon::ovozChiqarish(); // Ota sinf metodini chaqirish
    }
};

int main() {
    Kuchuk oqtoy;
    oqtoy.ovozChiqarish();      // "Vov-vov!"
    oqtoy.otaOvoziniChaqir();   // "Hayvon ovozi..."
    return 0;
}
```

**🖥 Natija:**
```
Vov-vov!
Hayvon ovozi...
```

### 5.3. Muhim farq: Overloading va Overriding

*   **Overloading:** Bitta sinf ichida nomi bir xil, lekin **parametrlari har xil** bo'lgan metodlar.
*   **Overriding:** Ota va farzand sinflar o'rtasida nomi va **parametrlari aynan bir xil** bo'lgan metodni qayta yozish.


\newpage

# 9-bob. Polimorfizm va Virtual funksiyalar.

**Polimorfizm** termini yunoncha "poly" (ko‘p) va "morph" (shakl) so‘zlaridan tashkil topgan bo‘lib, "ko‘p shakllilik" ma’nosini anglatadi. Kompyuter fanlari va dasturlash metodologiyasida **polimorfizm** — bu turli tipli obyektlarga yagona interfeys orqali murojaat qilish imkoniyatidir.

Ilmiy nuqtai nazardan polimorfizm dasturiy ta’minotni yanada yuqori darajada **abstrakt** (ya’ni batafsil narsalarni yashiradigan) qiladi. Boshqacha aytganda, dasturning asosiy qismi “bu nima qilishi kerak”ni biladi, lekin “buni qanday amalga oshirish kerak” degan batafsil ichki mexanizmni bilishga majbur emas.

### 1.1. Eng muhim qismi — ajratish (Decoupling)

Polimorfizm tizimning qolgan qismini **obyektning aniq (konkret) realizatsiyasidan ajratib qo‘yadi**.

*   Dasturning bir qismi faqat **umumiy shartnoma** (interfeys) bilan ishlaydi.
*   Har xil obyektlar o‘zining ichki “qanday qilish” usulini o‘zi hal qiladi.
*   Natijada, siz biror joyni o‘zgartirsangiz, butun dastur buzilmaydi.

> **💡 Oddiy hayotiy misol:**
> Avtomobil haydashni tasavvur qiling. Siz faqat “gaz pedalini bosish”ni bilasiz (bu - yagona interfeys). Pedal ostida benzinli, elektr yoki gibrid dvigatel bo‘lsa ham, sizga farqi yo‘q - pedal bir xil ishlaydi. Bu yerda **polimorfizm** dvigatelning ichki tuzilishini sizdan ajratib qo‘yadi.

**Xulosa:** Polimorfizm kodni “qattiq bog‘lanish”dan qutqarib, uni **moslashuvchan va kengaytiriladigan** qiladi.

---

## 2. Polimorfizmning dasturlashdagi o‘rni va ahamiyati

Polimorfizm quyidagi strategik afzalliklarni taqdim etadi:
*   **Kodning qayta ishlatilishi (Reusability):** Umumiy interfeys yoziladi va u ko‘plab turli klasslar uchun xizmat qiladi.
*   **Ochiqlik/Yopiqlik tamoyili (Open/Closed Principle):** Tizim yangi funksionallik qo‘shish uchun ochiq, lekin mavjud kodni o‘zgartirish uchun yopiq bo‘ladi.
*   **Murakkablikni boshqarish:** Dasturchi "qanday bajarish" (implementation) haqida emas, balki "nima qilish" (interface) haqida qayg‘uradi.

### 2.1. Open/Closed Principle — batafsil tushuntirish

Bu tamoyil dasturlashdagi **SOLID** tamoyillarining ikkinchisi (O harfi) bo‘lib, zamonaviy dasturlashning eng muhim qoidalaridan biri hisoblanadi.

> **⚠️ Ta'rifi:** Dasturiy ta’minotning har qanday komponenti (class, modul, funksiya va h.k.) yangi funksiyalarni qo‘shish uchun **ochiq** bo‘lishi kerak, lekin mavjud kodni o‘zgartirish uchun **yopiq** bo‘lishi kerak.

---

## 3. Polimorfizmning tasnifi (Taxonomiyasi)

C++ tilida polimorfizm asosan ikki yirik guruhga bo‘linadi:

### 3.1. Statik Polimorfizm (Compile-time Polymorphism)

Statik polimorfizmda qaysi funksiya chaqirilishi **kompilyatsiya jarayonida** aniqlanadi. Bu "Erta bog‘lanish" (**Early Binding**) deb ham ataladi.
*   **Funksiyalarni qayta yuklash (Function Overloading)**
*   **Operatorlarni qayta yuklash (Operator Overloading)**
*   **Parametrik Polimorfizm (Templates)**

### 3.2. Dinamik Polimorfizm (Run-time Polymorphism)

Dinamik polimorfizmda qaysi funksiya bajarilishi dastur **ishlab turgan vaqtda (runtime)** obyektning haqiqiy turiga qarab aniqlanadi. Bu "Kech bog‘lanish" (**Late Binding**) deb ataladi va asosan **Virtual funksiyalar** yordamida amalga oshiriladi.

### 3.3. Statik va Dinamik polimorfizmning qiyosiy tahlili

| Xususiyat | Statik Polimorfizm | Dinamik Polimorfizm |
| :--- | :--- | :--- |
| **Bog'lanish vaqti** | Kompilyatsiya vaqtida | Dastur ijrosi (Runtime) vaqtida |
| **Mexanizm** | Overloading, Templates | Virtual functions, Inheritance |
| **Tezkorlik** | Yuqori | Bir oz pastroq (VTable lookup) |
| **Xotira sarfi** | Kamroq | Ko'proq (VTable va VPTR) |

---

## 4. Statik Polimorfizm (Kompilyatsiya vaqtidagi bog‘lanish)

### 4.1. Funksiyalarni qayta yuklash (Function Overloading)

```cpp
#include <iostream>
using namespace std;

class Hisoblagich {
public:
    int qoshish(int a, int b) { return a + b; }
    int qoshish(int a, int b, int c) { return a + b + c; }
    double qoshish(double a, double b) { return a + b; }
};
```
Kompilyator qaysi versiyani ishlatishni argumentlarga qarab **oldindan** bilib oladi.

### 4.2. Shablonlar (Templates)

```cpp
template <typename T>
T maksimal(T a, T b) {
    return (a > b) ? a : b;
}

// Ishlatilishi:
// maksimal(10, 20);   -> int nusxasi yaratiladi
// maksimal(5.5, 2.1); -> double nusxasi yaratiladi
```

---

## 5. Dinamik Polimorfizm va Vorislik (Inheritance)

Dinamik polimorfizm — bu dastur **ishlab turgan vaqtda** qaysi funksiya chaqirilishini aniqlashdir.

> **💡 Oltin qoida:** Asosiy klass (Base class) turidagi ko'rsatkich orqali uning istalgan hosilaviy klass (Derived class) obyektiga murojaat qilish mumkin.
> `User* u = new Student(); // Bu mutlaqo to'g'ri kod!`

### 5.1. Muammo: Nega bizga virtual funksiyalar kerak? (Erta bog'lanish muammosi)

```cpp
#include <iostream>
#include <string>
using namespace std;

class User {
public:
    void info() { cout << "Bu tizim foydalanuvchisi." << endl; }
};

class Student : public User {
public:
    void info() { cout << "Bu talaba. Bali: 4.5" << endl; }
};

int main() {
    User* userPtr;
    Student s;
    userPtr = &s; 

    userPtr->info(); // DIQQAT: "Bu tizim foydalanuvchisi" chiqadi!
    return 0;
}
```
**Nega?** Kompilyator ko'rsatkichning ichida **kim** turganiga emas, uning **turiga** (User) qarab `info()`ni chaqiradi. Buni **Early Binding** deyiladi.

---

## 6. Virtual funksiyalar — Polimorfizmning asosi

Dasturimiz ko'rsatkich ishora qilib turgan **haqiqiy obyektni** tanishi uchun bizga `virtual` funksiyalar kerak.

### 6.1. Muammoning yechimi (Amaliy kod)

```cpp
#include <iostream>
#include <string>
using namespace std;

class User {
public:
    virtual void info() { // Virtual kalit so'zi qo'shildi
        cout << "Bu umumiy tizim foydalanuvchisi." << endl;
    }
};

class Student : public User {
public:
    void info() override { // override - tahrir qilinayotganini bildiradi
        cout << "Bu talaba. Uning o'rtacha bali: 4.5" << endl;
    }
};

class Teacher : public User {
public:
    void info() override {
        cout << "Bu o'qituvchi. Fani: Ma'lumotlar tuzilmasi." << endl;
    }
};

int main() {
    User* u1 = new Student();
    User* u2 = new Teacher();

    u1->info(); // Natija: Bu talaba...
    u2->info(); // Natija: Bu o'qituvchi...
    return 0;
}
```

**🖥 Natija:**
```
Bu talaba. Uning o'rtacha bali: 4.5
Bu o'qituvchi. Fani: Ma'lumotlar tuzilmasi.
```

---

## 7. Ichki mexanizm: VTable va VPTR

### 7.1. VTable (Virtual Table) nima?
**VTable** — bu kompilyator tomonidan virtual funksiyalari bor har bir klass uchun yaratiladigan **statik jadval**. Unda virtual funksiyalarning xotiradagi manzillari saqlanadi.

### 7.2. VPTR (Virtual Pointer) nima?
**VPTR** — bu obyekt ichiga kompilyator tomonidan yashirincha qo'shib qo'yiladigan **ko'rsatkich**. U obyekt tegishli bo'lgan **VTable**'ga ishora qilib turadi.

> **🔍 Jarayon:** `u1->info()` chaqirilganda:
> 1. Obyekt ichidagi `vptr` o'qiladi.
> 2. `vptr` orqali `Student VTable` jadvaliga boriladi.
> 3. Jadvaldan `info()`ning haqiqiy manzili olinadi va bajariladi.

---

## 8. Virtual Destruktorlar

Obyektni o'chirishda xotira "sizib chiqishi" (Memory Leak) oldini olish uchun virtual destruktorlar shart.

### 8.1. Muammo va Yechim

Agar ota klass destruktori `virtual` bo'lmasa, `delete u;` buyrug'i farzand klass destruktorini ishlatmaydi.

```cpp
class User {
public:
    virtual ~User() { // Har doim destruktorni virtual qiling!
        cout << "User o'chirildi\n"; 
    }
};
```

---

## 9. Eng oddiy va amaliy misol: Shakllar (Shape)

```cpp
#include <iostream>
#include <vector>
#include <memory>

class Shakl {
public:
    virtual ~Shakl() = default;
    virtual void chiz() const = 0; // Sof virtual funksiya
    virtual double yuzaHisobla() const = 0;
};

class Doira : public Shakl {
    double radius;
public:
    Doira(double r) : radius(r) {}
    void chiz() const override { std::cout << "🟢 Doira chizildi\n"; }
    double yuzaHisobla() const override { return 3.14 * radius * radius; }
};

class Kvadrat : public Shakl {
    double tomon;
public:
    Kvadrat(double t) : tomon(t) {}
    void chiz() const override { std::cout << "🔲 Kvadrat chizildi\n"; }
    double yuzaHisobla() const override { return tomon * tomon; }
};

int main() {
    std::vector<std::unique_ptr<Shakl>> shakllar;
    shakllar.push_back(std::make_unique<Doira>(5.0));
    shakllar.push_back(std::make_unique<Kvadrat>(4.0));

    for (const auto& s : shakllar) {
        s->chiz();
        std::cout << "Yuza: " << s->yuzaHisobla() << "\n";
    }
    return 0;
}
```

**🖥 Natija:**
```
🟢 Doira chizildi
Yuza: 78.5
🔲 Kvadrat chizildi
Yuza: 16
```


\newpage

# 10-bob. Abstrakt classlar va Interfeyslar orqali dastur dizaynini qurish.

> **Abstrakt klasslar va Toza (Pure) virtual funksiyalar** — bu OYDning (Obyektga Yo‘naltirilgan Dasturlash) "arxitektura" qismi hisoblanadi. Agar avvalgi mavzular kod yozish haqida bo'lsa, bu mavzu **tizimni loyihalash** haqida.

---

## 1. Abstraksiya falsafasi va ehtiyoj

### 1.1. Abstraksiya nima? (Sodda tushuntirish)

Tasavvur qiling, siz universitet rektori sifatida buyruq beryapsiz: *"Barcha **foydalanuvchilar** tizimga kirishda o‘z parolini tasdiqlasin!"*.

Bu yerda "Foydalanuvchi" (User) tushunchasi — bu **abstraksiya**.

*   Haqiqiy hayotda siz ko‘chada shunchaki "Foydalanuvchi"ni uchratmaysiz.
*   Siz yoki **Talaba**ni, yoki **O‘qituvchi**ni uchratasiz.
*   "Foydalanuvchi" — bu umumiy g'oya, xolos. Uning vazifasi hamma uchun umumiy bo'lgan qoidalarni (masalan: ism, familiya, login) belgilab berishdir.

### 1.2. Nega bizga "noma'lum" klasslar kerak?

Sizda savol tug‘ilishi mumkin: *"Nega darrov Student klassini yozib qo‘ya qolmaymiz?"*.

**Sababi:** Agar bizda `User` degan umumiy tushuncha bo‘lmasa, biz har bir yangi turdagi odam (masalan, Admin, Mehmon, Kutubxonachi) uchun hamma narsani boshidan yozishimiz kerak bo‘ladi.

Abstrakt klass bizga **"Shartnoma"** vazifasini o‘taydi. U aytadi: *"Agar sen ushbu universitet tizimida foydalanuvchi bo'lmoqchi bo'lsang, isming bo'lishi shart va albatta profil ma'lumotlarini ko'rsata olishing (info) shart!"*. Lekin u ma'lumotlar qanday ko'rinishda chiqishini o'zi belgilamaydi, buni farzandlariga qoldiradi.

### 1.3. Real hayotiy misol: Geometrik shakllar

Bu mavzuni tushunish uchun eng klassik misol — **Shakl** (Shape).

*   Sizdan kimdir "Menga shakl chizib ber" deb so'rasa, siz to'xtab qolasiz. "Qanaqa shakl? Aylanami? Kvadratmi?".
*   "Shakl" klassi o'z-o'zidan mavjud bo'la olmaydi. Siz shaklning yuzasini hisoblay olmaysiz, chunki uning formulasi yo'q.
*   Lekin har qanday shaklning (aylana bo'ladimi, kvadratmi) **yuzasi bo'lishi kerakligi** aniq haqiqat.

### 1.4. Dasturlashdagi o‘rni

Abstrakt klasslar dastur arxitekturasini qurishda **poydevor** vazifasini bajaradi. Ular:
1.  **Standart o‘rnatadi:** Hamma farzand klasslar bir xil metodlarga ega bo‘lishini ta’minlaydi.
2.  **Xatolikdan asraydi:** Dasturchi adashib "umumiy foydalanuvchi" yaratib qo'ymasligini (chunki u hali kimligi aniq emas) ta'minlaydi.
3.  **Tizimni kengaytiradi:** Keyinchalik yangi turdagi foydalanuvchi qo'shilsa, tizimning boshqa qismlarini o'zgartirish shart bo'lmaydi.

> **💡 Maslahat:**
> Abstrakt klass — bu hali to‘liq bitmagan, lekin kelajakdagi barcha farzandlar amal qilishi kerak bo‘lgan **yo‘riqnoma**. U "Nima qilish kerak?" degan savolga javob beradi, lekin "Qanday qilishni?" farzandlarining o'ziga qo'yib beradi.

---

## 2. Toza virtual funksiyalar (Pure Virtual Functions)

Oddiy virtual funksiya va toza virtual funksiyaning farqi shundaki, toza virtual funksiyaning **tanasi (body)** bo‘lmaydi. U shunchaki: "Shunday funksiya bo‘lishi shart!" degan talabdir.

### 2.1. Sintaksis: Nega aynan `= 0`?

C++ yaratuvchisi Bjarne Stroustrup yangi kalit so‘z qo‘shib tilni murakkablashtirmaslik uchun, funksiyani nolga tenglab qo‘yish usulini tanlagan. Bu kompilyatorga: "Bu funksiyaning manzili hozircha yo‘q (nol)", deb aytishning bir yo‘li.

**Umumiy sintaksis:**
```cpp
virtual qaytarish_turi funksiya_nomi(parametrlar) = 0;
```

### 2.2. "Majburiyat" tushunchasi

Toza virtual funksiya — bu ota klassning o‘z farzandlariga qo‘ygan **qat'iy talabi**. Tasavvur qiling, `User` klassida `login()` degan funksiya bor.

*   **Talaba** login qilishi uchun ID-karta kerak.
*   **O‘qituvchi** login qilishi uchun esa Face-ID yoki maxsus token kerak.
*   `User` klassi hamma qanday login qilishini bilmaydi, shuning uchun u shunchaki: "Login funksiyasi bo‘lishi shart, uni har kim o‘zi uchun yozib olsin", deydi.

### 2.3. Amaliy kod: User klassi misolida

```cpp
#include <iostream>
#include <string>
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
```

### 2.4. Kompilyator nazorati

Toza virtual funksiyaning eng zo‘r tomoni — bu uning **majburiyligidir**. Agar siz `Student` klassini yaratib, lekin uning ichida `login()` funksiyasini yozishni (override qilishni) unutib qoldirsangiz, dastur **ishga tushmaydi**. Kompilyator sizga: *"Hoy, sen shartnomani buzyapsan! Student klassi login qila olmaydi!"* deb xato beradi.

### 2.5. Nega undan obyekt olib bo'lmaydi?

Agar siz `User u1;` deb yozmoqchi bo'lsangiz, C++ bunga ruxsat bermaydi.
**Mantiqan o'ylab ko'ring:** Agar `u1.login()` deb chaqirsangiz, u nima qilishi kerak? Axir `User`ning ichida `login` funksiyasining kodi yo'q-ku! Shu sababli, toza virtual funksiyasi bor klassdan hech qachon obyekt yaratib bo'lmaydi.

---

## 3. Abstrakt klasslar (Abstract Classes)

Agar klassning ichida kamida bitta **toza virtual funksiya** (`= 0`) bo‘lsa, u avtomatik ravishda **Abstrakt klass** ga aylanadi. Bu shunchaki "yarim tayyor" klass bo‘lib, u mustaqil yashay olmaydi.

### 3.1. Abstrakt klassning asosiy xususiyatlari

Abstrakt klasslarning o‘ziga xos "oltin qoidalari" mavjud:
*   **Obyekt olib bo‘lmaydi:** Siz `User u;` deb yozsangiz, kompilyator xato beradi. Chunki u "tugallanmagan" chizmadir.
*   **Ko‘rsatkich (Pointer) yaratish mumkin:** Garchi obyekt olib bo‘lmasa-da, `User* uPtr;` deb yozish mumkin. Bu polimorfizmning asosi hisoblanadi.
*   **Oddiy a'zolarga ega bo‘lishi mumkin:** Abstrakt klass faqat virtual funksiyalardan iborat bo‘lishi shart emas. Unda oddiy o‘zgaruvchilar (`string name`), konstruktorlar va oddiy metodlar bo‘lishi mumkin.

### 3.2. Abstrakt klass va Oddiy (Konkret) klass farqi

| Xususiyat | Abstrakt Klass | Oddiy (Konkret) Klass |
| :--- | :--- | :--- |
| **Obyekt yaratish** | Taqiqlangan | Ruxsat etilgan |
| **Toza virtual funksiya** | Kamida bitta bo'lishi shart | Bo'lmaydi |
| **Vorislik (Meros)** | Asosan meros berish uchun | Ham meros beradi, ham ishlatiladi |
| **Maqsad** | Umumiy qolip (shartnoma) yaratish | To'liq funksionallikni ta'minlash |

### 3.3. Nega abstrakt klassda o'zgaruvchilar bo'lishi mumkin?

Tasavvur qiling, bizda `Student` va `Teacher` bor. Ularning ikkalasida ham `ism` va `yosh` degan ma'lumotlar bor. Biz bu ma'lumotlarni har birida alohida yozib o'tirmaslik uchun abstrakt `User` klassiga joylashtiramiz.

> **⚠️ Muhim eslatma:**
> Abstrakt klass o'zining "farzandlari" uchun umumiy ma'lumotlarni saqlaydigan **omborxona** vazifasini ham bajaradi.

### 3.4. Abstrakt klass konstruktori

Savol tug‘iladi: *"Agar abstrakt klassdan obyekt olib bo‘lmasa, unga konstruktor nega kerak?"*
Javob oddiy: Farzand klass (`Student`) yaratilayotgan vaqtda, u o‘zining ota klassidagi o‘zgaruvchilarni (masalan, `name`) initsializatsiya qilishi uchun ota klass konstruktori baribir chaqiriladi.

```cpp
class User {
public:
    string name;
    User(string n) : name(n) {} // Konstruktor mavjud
    virtual void login() = 0;   // Toza virtual funksiya
};

class Student : public User {
public:
    Student(string n) : User(n) {} // Otaning konstruktorini chaqirish
    
    void login() override {
        cout << name << " talaba sifatida kirdi." << endl;
    }
};
```

---

## 4. Vorislik va majburiyatlar

Abstrakt klass bilan ishlashda vorislik (inheritance) shunchaki xususiyatlarni ko‘chirib olish emas, balki **mas’uliyatni bo‘yinga olish** hisoblanadi.

### 4.1. "Shartnomani imzolash" qoidasi

Dasturlash tilida aytganda: Agar biror klass abstrakt klassdan meros olsa, u ota klassdagi **barcha** toza virtual funksiyalarni qayta yozishi (implement/override qilishi) shart.

Buni real hayotdagi litsenziya shartnomasiga o'xshatish mumkin. Agar siz "Universitet Foydalanuvchisi" bo'lmoqchi bo'lsangiz, tizim qo'ygan "Login qilish" va "Profilni ko'rsatish" talablarini bajarishingiz shart.

### 4.2. Majburiyat bajarilmasa nima bo'ladi?

Agar farzand klass ota klassdagi toza virtual funksiyani qayta yozmasa, u ham **abstrakt klass** bo'lib qolaveradi. Bu degani, o'sha farzand klassdan ham obyekt olib bo'lmaydi.

```cpp
class User { // Abstrakt
public:
    virtual void login() = 0;
    virtual void showRole() = 0;
};

class Student : public User { 
public:
    void login() override { cout << "Talaba login qildi." << endl; }
    // DIQQAT: showRole() funksiyasi yozilmadi!
};

// ... main ichida ...
// Student s; // ❌ Xatolik! Student ham abstrakt klass hisoblanadi.
```

---

## 5. C++ da Interfeyslar (Interfaces)

C++ tilida boshqa tillardan (masalan, Java yoki C#) farqli o'laroq, `interface` degan maxsus kalit so'z mavjud emas. Biroq, biz **Abstrakt klasslar** yordamida interfeys tushunchasini mukammal darajada amalga oshira olamiz.

### 5.1. Interfeys nima? (Eng oliy darajadagi abstraksiya)

Interfeys — bu shunday klasski, unda:
1.  Barcha funksiyalar **toza virtual** (`= 0`) bo'ladi.
2.  Hech qanday o'zgaruvchi (field) bo'lmaydi (faqat metodlar).
3.  Hech qanday funksiyaning tanasi (body) bo'lmaydi.

Interfeys — bu shunchaki **"Xulq-atvor qolipi"**. U obyektning "kim" ekanligini emas, balki "nima qila olishini" belgilaydi.

### 5.2. Nega C++ da interfeys kalit so'zi yo'q?

C++ yaratuvchilari tilni ortiqcha murakkablashtirmaslikka qaror qilishgan. Abstrakt klasslar mexanizmi shunchalik kuchliki, u interfeys vazifasini ham bemalol bajara oladi. Shuning uchun C++ dasturchilari interfeys klasslarining nomini ko'pincha **"I"** harfi bilan boshlashadi (masalan, `IPayment`, `IDatabase`).

### 5.3. Amaliy misol: To'lov tizimi (IPayment)

```cpp
#include <iostream>
#include <string>
using namespace std;

// INTERFEYS
class IPayment {
public:
    virtual void pay(double amount) = 0; 
    virtual string getStatus() = 0;      
    virtual ~IPayment() {}               // Virtual destruktor shart!
};

class PaymeProvider : public IPayment {
public:
    void pay(double amount) override {
        cout << amount << " so'm Payme orqali to'landi." << endl;
    }
    string getStatus() override { return "Payme: To'lov muvaffaqiyatli."; }
};

class ClickProvider : public IPayment {
public:
    void pay(double amount) override {
        cout << amount << " so'm Click orqali o'tkazildi." << endl;
    }
    string getStatus() override { return "Click: SMS tasdiqlash kutilmoqda."; }
};
```

---

## 6. Amaliy loyiha — "Universitet xizmatlari”

Ushbu bobda biz o‘rgangan barcha nazariy bilimlarimizni bitta butun tizimga jamlaymiz.

### 6.1. Arxitektura: `BaseService` abstrakt klassi

```cpp
#include <iostream>
#include <vector>
#include <string>

using namespace std;

// ABSTRAKT KLASS
class BaseService {
protected:
    string serviceName;
public:
    BaseService(string name) : serviceName(name) {}

    virtual void executeAction() = 0; 
    virtual void showStatus() = 0;

    virtual ~BaseService() {
        cout << serviceName << " xizmati yopildi." << endl;
    }

    string getName() { return serviceName; }
};
```

### 6.2. Xizmatlarni amalga oshirish (Realizatsiya)

```cpp
class LibraryService : public BaseService {
public:
    LibraryService() : BaseService("Kutubxona") {}
    void executeAction() override { cout << "[Kutubxona]: Kitob ijaraga berildi." << endl; }
    void showStatus() override { cout << "[Status]: Kutubxonada 5000 ta kitob mavjud." << endl; }
};

class CafeteriaService : public BaseService {
public:
    CafeteriaService() : BaseService("Oshxona") {}
    void executeAction() override { cout << "[Oshxona]: Talaba tushlik sotib oldi." << endl; }
    void showStatus() override { cout << "[Status]: Oshxona ochiq. Menyu: Palov, Sho'rva." << endl; }
};
```

### 6.3. Polimorfizmning kuchi: Xizmatlarni boshqarish

```cpp
int main() {
    vector<BaseService*> universityServices;
    universityServices.push_back(new LibraryService());
    universityServices.push_back(new CafeteriaService());

    cout << "--- Universitet xizmatlari ishga tushdi ---" << endl;

    for (BaseService* service : universityServices) {
        cout << "\nXizmat nomi: " << service->getName() << endl;
        service->showStatus();   
        service->executeAction();
    }

    cout << "\n--- Xizmatlarni tozalash ---" << endl;
    for (BaseService* service : universityServices) {
        delete service;
    }
    return 0;
}
```

**🖥 Natija:**
```
--- Universitet xizmatlari ishga tushdi ---

Xizmat nomi: Kutubxona
[Status]: Kutubxonada 5000 ta kitob mavjud.
[Kutubxona]: Kitob ijaraga berildi.

Xizmat nomi: Oshxona
[Status]: Oshxona ochiq. Menyu: Palov, Sho'rva.
[Oshxona]: Talaba tushlik sotib oldi.

--- Xizmatlarni tozalash ---
Kutubxona xizmati yopildi.
Oshxona xizmati yopildi.
```

> **📝 Topshiriq:**
> Yuqoridagi kodga `ITSupportService` klassini qo'shing. U ham `BaseService`dan meros olsin va o'zining "Kompyuterlarni sozlash" funksiyasini bajarsin.


\newpage

# 11-bob. Funksiya va Class shablonlari (Templates)

C++ dasturlash tilida **shablonlar (templates)** — bu bir xil mantiqiy algoritmni turli ma'lumot turlari bilan ishlatish imkonini beradigan kuchli mexanizmdir. Shablonlar yordamida dasturchi bir marta umumiy kod yozadi va kompilyator kerakli tiplarga moslashtirilgan nusxalarni avtomatik ravishda yaratib beradi. Shablonlar zamonaviy C++ ning eng muhim xususiyatlaridan biri bo'lib, STL (Standard Template Library) to'liq shablonlar asosida qurilgan.

---

## 1. Shablonlarga kirish

### 1.1. Muammo: nima uchun shablonlar kerak?

Dasturlash jarayonida ko'pincha bir xil mantiqiy amalni turli ma'lumot turlari uchun bajarish zaruriyati tug'iladi. Masalan, ikkita sonning kattasini topish funksiyasi `int`, `double`, `float` turlari uchun bir xil ishlaydi - faqat tur nomi farq qiladi.

Shablonlar bo'lmagan holatda dasturchi har bir tur uchun alohida funksiya yozishga majbur bo'ladi (Kodni takrorlash):

```cpp
// int uchun
int maksimal(int a, int b) { return (a > b) ? a : b; }

// double uchun
double maksimal(double a, double b) { return (a > b) ? a : b; }
```

Bu yondashuv **DRY (Don't Repeat Yourself)** tamoyiliga zid bo'lib, xatolik ehtimolini oshiradi va kengaytirishni qiyinlashtiradi.

### 1.2. Shablon tushunchasi va `template <typename T>` sintaksisi

Shablon yordamida dasturchi algoritmni **ma'lumot turidan mustaqil (type-independent)** holda bir marta yozadi.

```cpp
template <typename T>
T maksimal(T a, T b) {
    return (a > b) ? a : b;
}
```

Bu yerda:
*   `template` — kompilyatorga "bu shablon" ekanligini bildiruvchi kalit so'z.
*   `<typename T>` — `T` bu **tip parametri** (type parameter). U har qanday ma'lumot turini ifodalash uchun xizmat qiladigan "joy egallash belgisi" (placeholder) dir.

> **💡 Maslahat:**
> `typename` va `class` kalit so'zlari shablon parametri e'lonida **mutlaqo bir xil** ma'noni anglatadi. Zamonaviy uslubda `typename` ishlatish ko'proq tavsiya etiladi.

---

## 2. Funksiya shablonlari (Function Templates)

### 2.1. Funksiya shablonining ishlash mexanizmi

Funksiya shabloni — bu kompilyatorga berilgan "retsept" dir. Kompilyator dastur kodida shu shablon qaysi turlar bilan chaqirilganini tekshiradi va har bir tur uchun alohida funksiya nusxasini generatsiya qiladi. Bu jarayon **shablon instantsiyalash (template instantiation)** deb ataladi.

### 2.2. Birinchi misol: `swap`, `max`, `min` funksiyalari

```cpp
#include <iostream>
using namespace std;

template <typename T>
void almashtiruv(T &a, T &b) {
    T vaqtinchalik = a;
    a = b;
    b = vaqtinchalik;
}

int main() {
    int x = 5, y = 10;
    almashtiruv(x, y);  // T = int
    cout << "Keyin: x=" << x << ", y=" << y << endl;

    double d1 = 3.14, d2 = 2.71;
    almashtiruv(d1, d2); // T = double
    cout << "Kattasi: " << (d1 > d2 ? d1 : d2) << endl;

    return 0;
}
```

**🖥 Natija:**
```
Keyin: x=10, y=5
Kattasi: 3.14
```

### 2.3. Argument deduction — kompilyator T tipini qanday aniqlaydi?

Kompilyator funksiyaga berilgan argumentlar turidan `T` ning haqiqiy turini **avtomatik ravishda aniqlash** (Template Argument Deduction) qobiliyatiga ega.

> **⚠️ Diqqat:** Agar bir funksiyada ikki parametr bo'lsa va ularning turlari har xil bo'lsa (masalan, `int` va `double`), kompilyator `T` ni aniqlay olmay xato beradi. Bunday holda **aniq tip ko'rsatish** kerak: `qoshish<double>(5, 2.5)`.

### 2.4. Bir nechta shablon parametrlari

```cpp
template <typename T, typename U>
void chiqar(T birinchi, U ikkinchi) {
    cout << birinchi << " va " << ikkinchi << endl;
}
```

---

## 3. Class shablonlari (Class Templates)

Class shabloni kompilyatorga butun boshli sinfni (o'zgaruvchilar va metodlari bilan) umumlashtirishga imkon beradi.

### 3.1. Birinchi misol: `Quti<T>` — universal saqlash sinfi

```cpp
#include <iostream>
#include <string>
using namespace std;

template <typename T>
class Quti {
    T qiymat;
public:
    Quti(T q) : qiymat(q) {}
    T ochish() const { return qiymat; }
    void yangilash(T yangi) { qiymat = yangi; }
};

int main() {
    Quti<int> butunSonQuti(42);
    Quti<string> matnQuti("Salom Dunyo");

    cout << "Son: " << butunSonQuti.ochish() << endl;
    cout << "Matn: " << matnQuti.ochish() << endl;

    return 0;
}
```

### 3.2. Non-type (qiymat) shablon parametrlari

Shablon parametri faqat tip emas, balki aniq **qiymat** (konstanta) ham bo'lishi mumkin.

```cpp
template <typename T, int Hajm>
class StatikMassiv {
    T elementlar[Hajm]; 
    int joriy = 0;
public:
    void qoshish(T el) { if (joriy < Hajm) elementlar[joriy++] = el; }
};

// Ishlatilishi:
// StatikMassiv<int, 5> sonlar;
```

---

## 4. Shablonlarni ixtisoslashtirish (Template Specialization)

Ba'zan ma'lum bir tur uchun (masalan, `const char*` satrlari uchun) umumiy mantiq to'g'ri kelmasligi mumkin. Bunda **ixtisoslashtirilgan versiya** yoziladi.

```cpp
// Umumiy shablon
template <typename T>
class Printer {
public:
    static void chop(T v) { cout << "[Umumiy] " << v << endl; }
};

// bool uchun to'liq ixtisoslashtirish
template <>
class Printer<bool> {
public:
    static void chop(bool v) { cout << "[Bool] " << (v ? "TRUE" : "FALSE") << endl; }
};
```

---

## 5. Shablonlar bilan ishlashda muhim qoidalar

### 5.1. Shablonlar va header fayllar (.h)

> **⚠️ Muhim qoida:**
> Oddiy sinflardan farqli o'laroq, **shablon kodi to'liq header (.h) faylda yozilishi kerak.** Chunki kompilyator shablonni instantsiyalash uchun uning to'liq ta'rifini ko'rishi shart. Agar realizatsiyani `.cpp` faylda qoldirsangiz, linker xatosi (undefined reference) yuz beradi.

### 5.2. `static` a'zolar shablon klasslarda

Shablon sinfda `static` a'zo e'lon qilinsa, **har bir instantsiya (masalan, int va double) o'zining alohida static nusxasiga** ega bo'ladi.

---

## 6. STL (Standard Template Library)

**STL** — C++ standart kutubxonasining asosiy qismi bo'lib, u **to'liq shablonlar asosida** qurilgan.
*   **Konteynerlar:** `vector<T>`, `list<T>`, `map<K,V>`
*   **Algoritmlar:** `sort()`, `find()`, `count()`

---

## 7. Amaliy loyiha: `Stack<T>` (Universal Stek)

```cpp
#include <iostream>
#include <string>
using namespace std;

template <typename T, int MaxHajm = 100>
class Stack {
    T elementlar[MaxHajm];
    int tepa = -1;
public:
    bool boshmi() const { return tepa == -1; }
    void push(const T& el) { if (tepa < MaxHajm-1) elementlar[++tepa] = el; }
    void pop() { if (!boshmi()) tepa--; }
    T top() const { return boshmi() ? T() : elementlar[tepa]; }
};

int main() {
    Stack<int, 5> sonStek;
    sonStek.push(10); sonStek.push(20);
    cout << "Tepa: " << sonStek.top() << endl; // 20
    return 0;
}
```

---

## 8. Xulosa va tavsiyalar

### 8.1. Funksiya vs Class shablonlari

| Xususiyat | Funksiya shabloni | Class shabloni |
| :--- | :--- | :--- |
| **Maqsad** | Bitta funksiyani umumlashtirish | Butun sinfni umumlashtirish |
| **Tip aniqlash** | Avtomatik (Argument deduction) | Aniq ko'rsatish kerak (C++17 gacha) |
| **Ixtisoslashtirish**| To'liq ixtisoslash | Ham to'liq, ham qisman |

### 8.2. Mustaqil mashqlar
1.  **📝 Mashq (Oson):** `minimum` va `maximum` shablonlarini yozing.
2.  **📝 Mashq (O'rta):** `Massiv<T, N>` shablon sinfini yarating. Unda `qoshish()`, `hajm()` va `chiqar()` metodlari bo'lsin.
3.  **📝 Mashq (Murakkab):** `Dictionary<K, V>` shablon sinfini yarating (kalit-qiymat to'plami).


\newpage

# 12-bob. Xatoliklar bilan ishlash. try, catch, throw.

C++ dasturlash tilida **xatoliklar bilan ishlash (exception handling)** — bu dastur ijrosi davomida kutilmagan holatlar yuzaga kelganida dasturning to'xtab qolishi yoki noto'g'ri natija berishining oldini olish uchun mo'ljallangan mexanizmdir. Bu mexanizm `try`, `catch` va `throw` kalit so'zlari orqali amalga oshiriladi.

---

## 1. Xatoliklar bilan ishlashga kirish

### 1.1. Muammo: dasturda xatoliklar nima uchun yuzaga keladi?

Xatoliklarning eng ko'p uchraydigan turlari:
*   **Foydalanuvchi xatoligi:** Noto'g'ri ma'lumot kiritish (masalan, yosh o'rniga harf kiritish).
*   **Mantiqiy xatolik:** Nolga bo'lish, massiv chegarasidan chiqish.
*   **Resurs xatoligi:** Fayl topilmasligi, xotira yetishmasligi.

### 1.2. Exception mexanizmi — zamonaviy yechim

C++ ning exception (istisno) mexanizmi uchta kalit so'zga asoslanadi:
*   **`throw`** — xatolik sodir bo'lganda istisno "otish" (tashlash).
*   **`try`** — xatolik yuzaga kelishi mumkin bo'lgan kodni "kuzatish".
*   **`catch`** — otilgan istisnoni "ushlash" va qayta ishlash.

> **💡 Eslatma:**
> Bu mexanizmning eng muhim afzalligi — **asosiy dastur mantiqini xatolarni qayta ishlash mantiqidan ajratib qo'yishi**dir.

---

## 2. `try`, `catch`, `throw` operatorlari

### 2.1. Asosiy sintaksis

```cpp
try {
    // Xato yuzaga kelishi mumkin bo'lgan kod
    if (xato_sharti) throw qiymat; 
}
catch (tur o'zgaruvchi) {
    // Istisnoni qayta ishlash
}
```

### 2.2. Birinchi to'liq amaliy misol

```cpp
#include <iostream>
#include <string>
using namespace std;

double xavfsizBolish(int a, int b) {
    if (b == 0) throw string("Xato: Nolga bo'lib bo'lmaydi!");
    return (double)a / b;
}

int main() {
    try {
        int x = 10, y = 0;
        cout << xavfsizBolish(x, y) << endl;
    }
    catch (const string &xabar) {
        cout << "[XATO] " << xabar << endl;
    }
    return 0;
}
```

**🖥 Natija:**
```
[XATO] Xato: Nolga bo'lib bo'lmaydi!
```

---

## 3. Exception mexanizmining chuqurroq jihatlari

### 3.1. Stack Unwinding (Stek bo'shatilishi)

Istisno otilganda, dastur `throw` nuqtasidan `catch` blokigacha bo'lgan barcha lokal o'zgaruvchilarning **destruktorlarini avtomatik chaqiradi**.

```cpp
class Resurs {
public:
    Resurs(string n) { cout << "Yaratildi: " << n << endl; }
    ~Resurs() { cout << "O'chirildi: " << n << endl; }
};
```

> **🏆 Oltin qoida:**
> Stack Unwinding resurslarning (xotira, fayllar) to'g'ri bo'shatilishini ta'minlaydi. Shu sababli, har doim **RAII** printsipiga amal qiling.

---

## 4. Standart xatolik turlari (`<stdexcept>`)

C++ standart kutubxonasi tayyor xatolik ierarxiyasini taqdim etadi:

*   **`std::logic_error`**: `invalid_argument`, `out_of_range`, `length_error`.
*   **`std::runtime_error`**: `overflow_error`, `underflow_error`.

### 4.1. Polimorf ushlash

Barcha standart istisnolar `std::exception` dan meros olgani uchun, ularni bitta `catch` bloki bilan ushlash mumkin:

```cpp
catch (const std::exception &e) {
    cout << "Xato: " << e.what() << endl;
}
```

---

## 5. Custom (maxsus) xatolik sinflari

O'z loyihangizga xos xatolik turlarini yaratish uchun `std::exception` dan meros olish tavsiya etiladi.

```cpp
#include <exception>

class BankXatosi : public std::exception {
    const char* what() const noexcept override {
        return "Bank amaliyotida xatolik: Balans yetarli emas!";
    }
};
```

---

## 6. Eng yaxshi amaliyotlar

1.  **`noexcept`**: Hech qanday istisno otmaydigan funksiyalarni `noexcept` bilan belgilang.
2.  **Referens bilan ushlash**: Istisnolarni doimo **const reference** (`const &`) bilan ushlang (**Object Slicing** muammosini oldini olish uchun).
3.  **Destruktorda throw**: Destruktor ichida hech qachon `throw` ishlatmang!

---

## 7. Xulosa va tavsiyalar

### 7.1. Qiyosiy jadval

| Xususiyat | Qaytarish kodlari (return) | Exception mexanizmi |
| :--- | :--- | :--- |
| **O'qilishi** | Past (har joyda if) | Yuqori (kod toza) |
| **Xavfsizlik** | Xatoni unutish oson | Ushlanmasa dastur to'xtaydi |
| **Konstruktor** | Ishlamaydi | Mukammal ishlaydi |

### 7.2. Mustaqil mashqlar
1.  **📝 Mashq (Oson):** Foydalanuvchi nolga bo'lishga urinsa `invalid_argument` otuvchi dastur yozing.
2.  **📝 Mashq (O'rta):** `Massiv` sinfida `operator[]` uchun `out_of_range` istisnosini qo'shing.
3.  **📝 Mashq (Qiyin):** Bank tizimi uchun `BalansYetarliEmas` maxsus xatolik sinfini yarating.


\newpage

# 13-bob. Ketma-ket konteynerlar: std::vector, std::list, std::deque

C++ standart kutubxonasining eng muhim qismlaridan biri — **STL (Standard Template Library)** konteynerlaridir. Konteynerlar ma'lumotlarni xotirada saqlash va boshqarish uchun mo'ljallangan shablon sinflaridir. 

Ushbu bobda biz uchta asosiy **ketma-ket konteyner** — `std::vector`, `std::list` va `std::deque` ning ichki tuzilishini, xotiradagi joylashuvini va ishlash tezligi farqlarini batafsil ko'rib chiqamiz.

---

## 1. Ketma-ket konteynerlarga kirish

### 1.1. Konteyner nima?

Dasturlashda **konteyner** — bu bir nechta ma'lumotlarni bitta obyekt ichida tartibli saqlash imkonini beradigan ma'lumotlar tuzilmasidir.

### 1.2. Uchta asosiy ketma-ket konteyner

| Konteyner | Ichki tuzilishi | Asosiy xususiyati |
| :--- | :--- | :--- |
| **`std::vector`** | Dinamik massiv | Tez murojaat, oxirga tez qo'shish |
| **`std::list`** | Ikki tomonlama bog'langan ro'yxat | Istalgan joyga tez qo'shish/o'chirish |
| **`std::deque`** | Blokli dinamik massiv | Ikkala uchdan tez qo'shish |

> **💡 Maslahat:**
> Odatdagi holatlarda `vector` (90% hollarda eng to'g'ri tanlov) dan boshlang. Agar boshiga tez-tez qo'shish kerak bo'lsa `deque`, o'rtaga tez-tez qo'shish kerak bo'lsa `list` ni tanlang.

---

## 2. `std::vector` — Dinamik massiv

`std::vector` — bu hajmini dastur ishlash vaqtida avtomatik o'zgartira oladigan dinamik massivdir.

### 2.1. Xotirada joylashuvi: uzluksiz xotira bloki

`vector` ning barcha elementlari xotirada **uzluksiz (contiguous)** joylashadi.

```text
Uzluksiz xotira bloki
┌────┬────┬────┬────┬────┬────┬────┐
│ 10 │ 20 │ 30 │ 40 │ 50 │    │    │
└────┴────┴────┴────┴────┴────┴────┘
↑                        ↑         ↑
begin()                  size=5   capacity=7
```

### 2.2. `size()` va `capacity()` farqi

*   **`size()`** — vektor ichida hozirda mavjud elementlar soni.
*   **`capacity()`** — qo'shimcha xotira ajratmasdan sig'adigan elementlar soni.

> **⚠️ Muhim qoida:**
> Qachonki `size == capacity` bo'lganda yangi element qo'shilsa, **Reallocation** (xotirani qayta ajratish) sodir bo'ladi. Bu jarayonda barcha elementlar yangi joyga ko'chiriladi, bu esa vaqt talab qiladi.

---

## 3. `std::list` — Bog'langan ro'yxat

`std::list` elementlari xotirada tarqoq joylashadi va bir-biri bilan ko'rsatkichlar orqali bog'lanadi.

### 3.1. Xotira modeli

```text
┌─────────┐    ┌─────────┐    ┌─────────┐
│ prev: ∅ │    │ prev: ──┼───→│ prev: ──┼───→
│ data: 10│←───┼─next    │←───┼─next    │
│ next: ──┼───→│ data: 20│    │ data: 30│
└─────────┘    └─────────┘    └─────────┘
 (0x1A00)       (0x2F40)       (0x8B20)
```

**Afzalligi:** O'rtaga yoki boshiga element qo'shish O(1) vaqt oladi.
**Kamchiligi:** Elementga indeks orqali murojaat qilib bo'lmaydi (`v[i]` ishlamaydi).

---

## 4. `std::deque` — Ikki tomonlama navbat

`std::deque` (Double-Ended Queue) ikkala uchidan O(1) vaqtda qo'shish/o'chirish imkonini beradi.

### 4.1. Blokli tuzilma

```text
Markaziy xarita (Map)
┌─────┬─────┬─────┐
│ ptr │ ptr │ ptr │
└──┼──┴──┼──┴──┼──┘
   ↓     ↓     ↓
┌────┐ ┌────┐ ┌────┐
│ 10 │ │ 30 │ │ 50 │
│ 20 │ │ 40 │ │    │
└────┘ └────┘ └────┘
```

---

## 5. Ishlash tezligi farqlari (Big-O)

| Operatsiya | vector | list | deque |
| :--- | :--- | :--- | :--- |
| **Tasodifiy murojaat `[i]`** | O(1) | O(n) | O(1) |
| **Boshiga qo'shish** | O(n) | O(1) | O(1) |
| **Oxirga qo'shish** | O(1)* | O(1) | O(1) |
| **Kesh samadorligi** | Eng yaxshi | Eng yomon | Yaxshi |

---

## 6. Amaliy loyiha — Talabalar ro'yxati

```cpp
#include <iostream>
#include <vector>
#include <list>
#include <string>
#include <algorithm>

struct Talaba {
    string ism;
    double gpa;
};

int main() {
    // VECTOR: GPA bo'yicha saralash uchun qulay
    vector<Talaba> v = {{"Ali", 3.8}, {"Vali", 3.5}, {"Sami", 4.0}};
    sort(v.begin(), v.end(), [](const Talaba &a, const Talaba &b) {
        return a.gpa > b.gpa;
    });

    // LIST: O'rtaga tez qo'shish uchun qulay
    list<Talaba> l = {{"Ali", 3.8}, {"Vali", 3.5}};
    l.push_front({"Nodira", 3.9});

    cout << "Vektor birinchi: " << v[0].ism << endl;
    cout << "List birinchi: " << l.front().ism << endl;
    return 0;
}
```

**🖥 Natija:**
```
Vektor birinchi: Sami
List birinchi: Nodira
```

---

## 7. Xulosa va topshiriqlar

1.  **📝 Mashq (Oson):** `vector<int>` yarating, 10 ta son qo'shing va saralang.
2.  **📝 Mashq (O'rta):** `list<string>` yordamida "Undo" tarixi tizimini yarating.
3.  **📝 Mashq (Qiyin):** `deque<int>` yordamida harakatlanuvchi oyna (sliding window) maksimalini toping.


\newpage

# 14-bob. Assotsiativ konteynerlar: std::map, std::set, std::pair.

C++ standart kutubxonasida **assotsiativ konteynerlar** — bu ma'lumotlarni **kalit (key)** asosida tartiblab saqlaydigan va juda tez qidirish imkonini beradigan ma'lumotlar tuzilmalaridir. Ketma-ket konteynerlardan (`vector`, `list`) farqli o'laroq, assotsiativ konteynerlarda elementlar qo'shilish tartibida emas, balki **kalit bo'yicha avtomatik tartiblangan** holda saqlanadi.

---

## 1. Assotsiativ konteynerlarga kirish

### 1.1. Ketma-ket va assotsiativ konteynerlar farqi

Ketma-ket konteynerlarda elementlar **dasturchi qo'shgan tartibda** saqlanadi. Assotsiativ konteynerlarda esa elementlar **kalit qiymati bo'yicha avtomatik tartiblanadi**.

Buni hayotiy misolga o'xshatish mumkin: ketma-ket konteyner — bu kitoblarni javonga qo'ygan tartibda saqlaydigan javon. Assotsiativ konteyner esa — kutubxona katalogi: kitoblar muallif ismi yoki mavzu bo'yicha avtomatik tartiblanadi.

### 1.2. Assotsiativ konteynerlar tasnifi

| Guruh | Konteynerlar | Ichki tuzilishi |
| :--- | :--- | :--- |
| **Tartiblangan (Ordered)** | `set`, `map`, `multiset`, `multimap` | **Red-Black Tree** (O(log n)) |
| **Tartiblanmagan (Unordered)** | `unordered_set`, `unordered_map` | **Hash Table** (O(1) o'rtacha) |

---

## 2. `std::pair` — Juftlik tuzilmasi

`std::pair` — bu ikki xil turdagi qiymatni bitta obyektda saqlash uchun mo'ljallangan qurilish blokidir.

```cpp
#include <iostream>
#include <utility>
#include <string>

int main() {
    std::pair<std::string, int> talaba("Ali", 20);
    std::cout << talaba.first << " yoshi: " << talaba.second << std::endl;
    return 0;
}
```

---

## 3. `std::set` — Noyob elementlar to'plami

`std::set` elementlarni **tartiblangan va takrorlanmas** holda saqlaydi.

```cpp
#include <iostream>
#include <set>
#include <string>

int main() {
    std::set<std::string> kurslar = {"Fizika", "Matematika", "Dasturlash", "Fizika"};
    
    // "Fizika" faqat bir marta saqlanadi va alifbo tartibida chiqadi
    for (const auto& k : kurslar) {
        std::cout << " - " << k << std::endl;
    }
    return 0;
}
```

**🖥 Natija:**
```
 - Dasturlash
 - Fizika
 - Matematika
```

---

## 4. `std::map` — Kalit-qiymat lug'ati

`std::map` ma'lumotlarni **kalit-qiymat juftliklari** sifatida saqlaydi. Kalitlar noyob bo'lishi shart.

```cpp
#include <iostream>
#include <map>
#include <string>

int main() {
    std::map<std::string, std::string> telefonlar;
    telefonlar["Ali"] = "+998901234567";
    telefonlar["Vali"] = "+998907654321";

    std::cout << "Ali ning raqami: " << telefonlar["Ali"] << std::endl;
    return 0;
}
```

> **⚠️ Muhim qoida:**
> `map`da `operator[]` kalit mavjud bo'lmasa, **yangi element yaratadi** va unga default qiymat beradi. Faqat tekshirish uchun `find()` yoki `count()` metodlaridan foydalaning.

---

## 5. Qidiruv va Saralash algoritmlari

### 5.1. `std::sort()`
Faqat **Random Access Iterator** ni qo'llab-quvvatlaydigan konteynerlar (`vector`, `deque`) uchun ishlaydi. Vaqt murakkabligi: **O(n log n)**.

### 5.2. `std::binary_search()`
Faqat **tartiblangan** konteynerlarda ishlaydi. Vaqt murakkabligi: **O(log n)**.

### 5.3. Konteynerning o'z `find()` metodi
`set` va `map` da qidirish uchun doimo ularning o'z `find()` metodidan foydalaning (O(log n)), chunki u umumiy `std::find()` (O(n)) dan ancha tezroq.

---

## 6. Amaliy loyiha — Telefon daftarchasi

```cpp
#include <iostream>
#include <map>
#include <string>

int main() {
    std::map<std::string, std::string> daftar;
    
    daftar["Politsiya"] = "102";
    daftar["Tez yordam"] = "103";
    daftar["Yong'in xavfsizligi"] = "101";

    std::cout << "=== Shoshilinch raqamlar ===" << std::endl;
    for (const auto& [nomi, raqam] : daftar) {
        std::cout << nomi << ": " << raqam << std::endl;
    }
    
    return 0;
}
```

**🖥 Natija:**
```
=== Shoshilinch raqamlar ===
Politsiya: 102
Tez yordam: 103
Yong'in xavfsizligi: 101
```

---

## 7. Xulosa va topshiriqlar

1.  **📝 Mashq (Oson):** `std::set<int>` yarating, unga takroriy sonlar qo'shing va noyob elementlar sonini chiqaring.
2.  **📝 Mashq (O'rta):** `std::map<string, int>` yordamida lug'at yarating va elementlarni kalit bo'yicha qidiring.
3.  **📝 Mashq (Qiyin):** Matndagi so'zlarning uchrash sonini hisoblovchi dastur yozing.


\newpage

# 15-bob. C++ da zamonaviy GUI yaratish. Qt va Windows Forms.

C++ dasturlash tilida **grafik foydalanuvchi interfeysi (GUI)** yaratish — bu dasturiy ta'minotni foydalanuvchilarga qulay va vizual tarzda taqdim etishning asosiy usullaridan biridir. Ushbu bobda biz C++ da GUI yaratishning ikki asosiy texnologiyasi — **Qt freymvorki** va **Windows Forms (C++/CLI)** ni ko'rib chiqamiz.

---

## 1. GUI dasturlashga kirish

### 1.1. GUI nima?

**GUI (Graphical User Interface)** — bu foydalanuvchi dastur bilan oynalar, tugmalar va menyular orqali muloqot qiladigan interfeys turi. 

### 1.2. C++ da GUI yaratish vositalari

| Vosita | Platforma | Xususiyati |
| :--- | :--- | :--- |
| **Qt** | Windows, Mac, Linux, Mobile | Eng mashhur, kross-platform |
| **wxWidgets** | Windows, Mac, Linux | Native ko'rinish |
| **Windows Forms** | Faqat Windows | .NET platformasi |

---

## 2. Qt freymvorkiga kirish

Qt — bu dunyodagi eng kuchli kross-platform freymvorklardan biri bo'lib, bitta kod bazasi bilan barcha operatsion tizimlar uchun ilova yaratish imkonini beradi.

### 2.1. Signal va Slot mexanizmi — Qt ning yuragi

Bu mexanizm ob'yektlar o'rtasidagi aloqani boshqaradi:
*   **Signal** — biror hodisa sodir bo'lganda (masalan, tugma bosilganda) chiqariladigan xabar.
*   **Slot** — signalga javoban chaqiriladigan funksiya.

```cpp
// Zamonaviy sintaksis (C++11)
connect(button, &QPushButton::clicked, this, &MainWindow::handleButtonClick);
```

### 2.2. Birinchi Qt dasturi

```cpp
#include <QApplication>
#include <QLabel>

int main(int argc, char *argv[]) {
    QApplication app(argc, argv);

    QLabel label("Salom, Qt!");
    label.resize(200, 100);
    label.show();

    return app.exec(); // Hodisalar davrini (Event Loop) boshlash
}
```

---

## 3. Qt Widgets — Asosiy elementlar

*   **`QPushButton`**: Oddiy tugma.
*   **`QLineEdit`**: Bir qatorli matn kiritish maydoni.
*   **`QLabel`**: Matn yoki rasm ko'rsatish yorlig'i.
*   **`QTableWidget`**: Ma'lumotlarni jadval ko'rinishida ko'rsatish.

---

## 4. Layout (Joylashtirish) tizimlari

Oyna o'lchami o'zgarganda elementlar buzilib ketmasligi uchun **Layout**lardan foydalaniladi:
*   **`QVBoxLayout`**: Vertikal joylashtirish.
*   **`QHBoxLayout`**: Gorizontal joylashtirish.
*   **`QGridLayout`**: To'r (setka) ko'rinishida joylashtirish.

---

## 5. Xotira boshqaruvi: Parent-Child ierarxiyasi

Qt da ob'yektga "ota" (parent) berilsa, ota o'chirilganda uning barcha "bolalari" ham avtomatik o'chiriladi. Bu xotira sizib chiqishini (memory leak) oldini oladi.

```cpp
QPushButton *btn = new QPushButton("Bos", parentWidget); // btn avtomatik boshqariladi
```

---

## 6. Windows Forms (C++/CLI)

Bu freymvork faqat Windows platformasida .NET texnologiyasi orqali ishlaydi.

```cpp
// C++/CLI orqali tugma yaratish
Button^ tugma = gcnew Button();
tugma->Text = L"Bosing";
```

---

## 7. Amaliy loyiha — Talabalar boshqaruv tizimi

Ushbu bobning amaliy qismida biz `QTableWidget` yordamida talabalar ro'yxatini qo'shish, o'chirish va qidirish imkonini beruvchi to'liq ilova yaratishni o'rganamiz. (To'liq kod master faylning texnik qismida keltirilgan).

---

## 8. Xulosa va tavsiyalar

### 8.1. Eng ko'p yo'l qo'yiladigan xatolar
1.  **`Q_OBJECT`**: Signal-slot ishlamayotgan bo'lsa, sinf ichida ushbu makros borligini tekshiring.
2.  **Bloklash**: Og'ir hisob-kitoblarni asosiy oqimda (UI thread) bajarmang, aks holda interfeys "muzlab" qoladi.

### 8.2. Mustaqil mashqlar
1.  **📝 Mashq (Oson):** Foydalanuvchi ismini so'rab, unga salom beruvchi oyna yarating.
2.  **📝 Mashq (O'rta):** Oddiy kalkulyator (qo'shish va ayirish) ilovasini yarating.
3.  **📝 Mashq (Qiyin):** Ma'lumotlarni JSON faylga saqlaydigan vazifalar ro'yxati (To-Do List) ilovasini yarating.


\newpage

# Xulosa

Ushbu kitob orqali biz C++ dasturlash tilining eng muhim va professional dasturchi bilishi shart bo‘lgan mavzularini ko‘rib chiqdik. Biz shunchaki kod yozishni emas, balki **tizimli fikrlashni**, obyektlar orqali muammolarni hal qilishni va zamonaviy kutubxonalar bilan ishlashni o‘rgandik.

Dasturlash — bu doimiy o‘rganish jarayoni. Ushbu kitobda berilgan bilimlar siz uchun poydevor vazifasini o‘taydi. Keyingi qadam sifatida sizga real loyihalar ustida ishlashni, ochiq manbali (open-source) dasturlarda ishtirok etishni va doimiy ravishda yangi standartlarni (C++20, C++23) kuzatib borishni tavsiya qilamiz.

Esingizda bo‘lsin, eng yaxshi dasturchi — bu ko‘p kod yozadigan emas, balki muammoni eng sodda va samarali yo‘l bilan hal qila oladigan insondir.

# Foydalanilgan adabiyotlar va manbalar

1.  **Stroustrup, B.** (2013). *The C++ Programming Language* (4th Edition). Addison-Wesley.
2.  **Lippman, S. B., Lajoie, J., & Moo, B. E.** (2012). *C++ Primer* (5th Edition). Addison-Wesley.
3.  **Meyers, S.** (2014). *Effective Modern C++*. O'Reilly Media.
4.  **C++ Reference Documentation** — [cppreference.com](https://cppreference.com)
5.  **Standard C++ Foundation** — [isocpp.org](https://isocpp.org)
6.  **Qt Documentation** — [doc.qt.io](https://doc.qt.io)
7.  **Notion** platformasidagi mualliflik dars materiallari.


\newpage

