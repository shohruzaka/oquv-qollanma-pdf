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
