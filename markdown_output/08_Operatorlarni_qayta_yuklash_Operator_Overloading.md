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
